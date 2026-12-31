"""Repository structure checks, not skill behavior or host-policy enforcement."""

import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
AUTOMATIC_SKILLS = {"gstack-bug-fix", "gstack-create-skill", "gstack-prototype", "gstack-research", "gstack-review"}


def parse_yaml(text):
    result = subprocess.run(
        ["ruby", "-r", "yaml", "-r", "json", "-e",
         "puts JSON.generate(YAML.safe_load(STDIN.read))"],
        input=text, capture_output=True, text=True, timeout=10,
    )
    if result.returncode:
        raise ValueError(result.stderr.strip())
    return json.loads(result.stdout)


def skill_errors(directory, *, collection=False):
    errors = []
    try:
        body = (directory / "SKILL.md").read_text()
        match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", body, re.S)
        if match is None:
            raise ValueError("missing YAML frontmatter delimiters")
        metadata = parse_yaml(match[1])
        if not isinstance(metadata, dict):
            raise ValueError("frontmatter must be a mapping")
    except (ValueError, OSError) as error:
        return [f"{directory}: {error}"]
    name = metadata.get("name")
    if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append("name must contain 1-64 lowercase letters, digits, or single hyphens")
    elif name != directory.name:
        errors.append("name must match its directory")
    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        errors.append("description must contain 1-1024 characters and not be blank")
    if collection:
        automatic = directory.name in AUTOMATIC_SKILLS
        declared = metadata.get("disable-model-invocation")
        if ("disable-model-invocation" in metadata) if automatic else (declared is not True):
            errors.append("Claude Code and pi invocation must match AUTOMATIC_SKILLS")
        try:
            policy = parse_yaml((directory / "agents/openai.yaml").read_text())
            if not isinstance(policy, dict) or not isinstance(policy.get("policy"), dict) or policy["policy"].get("allow_implicit_invocation") is not automatic:
                errors.append("Codex invocation policy must match AUTOMATIC_SKILLS")
        except (ValueError, OSError) as error:
            errors.append(f"invalid Codex policy: {error}")
    return errors


def local_reference_targets(path, *, code_spans=True):
    text = path.read_text()
    # shortcut: inline Markdown links and literal code-span .md or /LICENSE paths only; use a Markdown parser if the repo adopts richer link syntax.
    targets = re.findall(r"\]\(([^\s)]+)\)", text)
    if code_spans:
        targets += re.findall(r"`([^`\s<>]*(?:\.md|/LICENSE))`", text)
    for target in targets:
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        yield target, path.parent / unquote(parts.path)


def reference_errors(path, *, code_spans=True):
    errors = []
    for target, resolved in local_reference_targets(path, code_spans=code_spans):
        if not resolved.exists():
            errors.append(f"{path}: missing local target {target}")
    return errors


def installer_block(readme):
    blocks = re.findall(r"```sh\n(.*?)\n\s*```", readme, re.S)
    matches = [block for block in blocks if "ln -s" in block]
    if len(matches) != 1:
        raise ValueError("expected exactly one shell installer block")
    return matches[0]


class StructureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        for command in ("ruby", "sh"):
            if shutil.which(command) is None:
                raise RuntimeError(f"required test prerequisite missing: {command}")

    def test_collection_metadata(self):
        skills = sorted((ROOT / "skills").glob("gstack-*"))
        self.assertTrue(skills, "collection must not be empty")
        for directory in skills:
            with self.subTest(skill=directory.name):
                self.assertEqual([], skill_errors(directory, collection=True))

    def test_local_references_and_plain_dashes(self):
        paths = [ROOT / "README.md"] + sorted((ROOT / "skills").rglob("*.md"))
        paths += sorted((ROOT / "evaluations").glob("*/cases.md"))
        for path in paths:
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertEqual([], reference_errors(path, code_spans=path.is_relative_to(ROOT / "skills")))
                self.assertNotIn("\u2014", path.read_text())

    def test_shared_contract_composition(self):
        contracts = {
            "gstack-verify-result": "# Verify Result",
            "gstack-review": "# Review",
        }
        for name, heading in contracts.items():
            root = ROOT / "skills" / name
            wrapper = (root / "SKILL.md").read_text()
            contract = (root / "references/contract.md").read_text()
            with self.subTest(skill=name):
                self.assertIn("`references/contract.md`", wrapper)
                self.assertIn("standalone entrypoint", wrapper)
                self.assertTrue(contract.startswith(heading + "\n"))
                self.assertNotIn("\n---\nname:", contract)
        for name in ("gstack-execute-plan", "gstack-bug-fix", "gstack-create-skill"):
            body = (ROOT / "skills" / name / "SKILL.md").read_text()
            with self.subTest(caller=name):
                self.assertIn("../gstack-review/references/contract.md", body)
                self.assertNotIn("../gstack-review/SKILL.md", body)
                self.assertNotIn("../gstack-verify-result/SKILL.md", body)
                if name != "gstack-create-skill":
                    self.assertIn("../gstack-verify-result/references/contract.md", body)
        execute = (ROOT / "skills/gstack-execute-plan/SKILL.md").read_text()
        self.assertIn("without separate skill activation", execute)
        self.assertIn("one fresh nonauthor reviewer", execute)
        self.assertIn("actual host restrictions deny necessary operations", execute)
        review = (ROOT / "skills/gstack-review/references/contract.md").read_text()
        verify = (ROOT / "skills/gstack-verify-result/references/contract.md").read_text()
        self.assertIn("does not authorize merge or fix application", review)
        self.assertIn("verification alone grants no product edits or commits", verify)

    def test_shared_coding_standards(self):
        for name in ("gstack-plan", "gstack-execute-plan", "gstack-bug-fix"):
            path = ROOT / "skills" / name / "SKILL.md"
            with self.subTest(caller=name):
                self.assertIn("`../gstack-review/references/coding-standards.md`", path.read_text())
        path = ROOT / "skills/gstack-review/references/contract.md"
        self.assertIn("`coding-standards.md`", path.read_text())

    def test_structural_checks_reference_wiring(self):
        expected = ROOT / "skills/gstack-verify-result/references/structural-checks.md"
        for source in (
            "gstack-create-skill/references/writing.md",
            "gstack-plan/SKILL.md",
            "gstack-reflect/references/environment-review.md",
            "gstack-review/references/contract.md",
            "gstack-verify-result/references/contract.md",
            "gstack-verify-result/references/test-design.md",
        ):
            with self.subTest(source=source):
                links = local_reference_targets(ROOT / "skills" / source)
                self.assertIn(expected.resolve(), {path.resolve() for _, path in links})

    def test_metadata_negative_fixtures_and_automatic_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp) / "example"
            directory.mkdir()
            valid = "---\nname: example\ndescription: A useful capability.\n---\nBody\n"
            (directory / "SKILL.md").write_text(valid)
            self.assertEqual([], skill_errors(directory))
            policy = directory / "agents/openai.yaml"
            policy.parent.mkdir()
            policy.write_text("policy:\n  allow_implicit_invocation: false\n")
            invocation_error = ["Claude Code and pi invocation must match AUTOMATIC_SKILLS"]
            self.assertEqual(invocation_error, skill_errors(directory, collection=True))
            broken = [
                "No frontmatter\n",
                "---\n[unterminated\n---\n",
                "---\n- sequence\n---\n",
                valid.replace("name: example", "name: wrong"),
                valid.replace("name: example", "name: bad--name"),
                valid.replace("name: example", "name: " + "a" * 65),
                valid.replace("description: A useful capability.", "description: '  '"),
                valid.replace("description: A useful capability.", "description: 123"),
                valid.replace("description: A useful capability.", "description: " + "a" * 1025),
            ]
            for body in broken:
                with self.subTest(body=body[:100]):
                    (directory / "SKILL.md").write_text(body)
                    self.assertTrue(skill_errors(directory))
            (directory / "SKILL.md").write_text(valid.replace("description:", "disable-model-invocation: true\ndescription:"))
            for value in ("policy: [broken", "policy: {}", "policy:\n  allow_implicit_invocation: 'false'", "policy:\n  allow_implicit_invocation: true"):
                policy.write_text(value)
                self.assertTrue(skill_errors(directory, collection=True))
            policy.write_text("policy:\n  allow_implicit_invocation: false\n")
            self.assertEqual([], skill_errors(directory, collection=True))
            automatic = Path(tmp) / "gstack-review"
            (automatic / "agents").mkdir(parents=True)
            (automatic / "agents/openai.yaml").write_text("policy:\n  allow_implicit_invocation: true\n")
            body = valid.replace("name: example", "name: gstack-review")
            (automatic / "SKILL.md").write_text(body)
            self.assertEqual([], skill_errors(automatic, collection=True))
            for value in ("true", "false"):
                (automatic / "SKILL.md").write_text(body.replace("description:", f"disable-model-invocation: {value}\ndescription:"))
                self.assertEqual(invocation_error, skill_errors(automatic, collection=True))

    def test_reference_fixtures(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "notes.md"
            target.write_text("# Notes\n")
            skill = root / "SKILL.md"
            skill.write_text("Read `notes.md`. [Notes](notes.md#notes) [Web](https://example.invalid/x).")
            self.assertEqual([], reference_errors(skill))
            target.unlink()
            self.assertEqual(2, len(reference_errors(skill)))
            target.symlink_to(root / "absent")
            self.assertEqual(2, len(reference_errors(skill)))
            target.unlink()
            skill.write_text("Read `../LICENSE`.")
            self.assertEqual(1, len(reference_errors(skill)))
            (root / "space file.md").write_text("Content")
            skill.write_text("[Local](space%20file.md)")
            self.assertEqual([], reference_errors(skill))
            readme = root / "README.md"
            readme.write_text("Use `SKILL.md` with `.md` and `/LICENSE` paths.")
            self.assertEqual([], reference_errors(readme, code_spans=False))
            readme.write_text("[Missing](missing.md)")
            self.assertEqual(1, len(reference_errors(readme, code_spans=False)))

    def test_reference_document_code_spans(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reference = root / "skills/example/references/protocol.md"
            reference.parent.mkdir(parents=True)
            license_path = root / "LICENSE"
            notes = reference.parent / "notes.md"
            license_path.write_text("License")
            notes.write_text("# Notes\n")
            reference.write_text("Read `../../../LICENSE` and `notes.md`.")
            self.assertEqual([], reference_errors(reference))
            for target in (license_path, notes):
                with self.subTest(target=target.name):
                    content = target.read_text()
                    target.unlink()
                    self.assertEqual(1, len(reference_errors(reference)))
                    target.symlink_to(root / "absent")
                    self.assertEqual(1, len(reference_errors(reference)))
                    target.unlink()
                    target.write_text(content)
                    self.assertEqual([], reference_errors(reference))

    def test_installer_success_repeat_and_conflicts(self):
        block = installer_block((ROOT / "README.md").read_text())
        skills = sorted((ROOT / "skills").glob("gstack-*"))
        def run(home):
            return subprocess.run(["sh", "-c", block], cwd=ROOT,
                                  env=dict(os.environ, HOME=str(home)),
                                  text=True, capture_output=True, timeout=15)
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            result = run(home)
            self.assertEqual(0, result.returncode, result.stderr)
            for base in (".claude/skills", ".agents/skills"):
                self.assertEqual({p.name for p in skills}, {p.name for p in (home / base).iterdir()})
                for skill in skills:
                    link = home / base / skill.name
                    self.assertTrue(link.is_symlink())
                    self.assertEqual(skill.resolve(), link.resolve())
            self.assertNotEqual(0, run(home).returncode)
        for conflict in ("file", "directory", "dangling-link"):
            with self.subTest(conflict=conflict), tempfile.TemporaryDirectory() as tmp:
                home = Path(tmp)
                destination = home / ".agents/skills" / skills[-1].name
                destination.parent.mkdir(parents=True)
                if conflict == "file":
                    destination.write_text("keep")
                elif conflict == "directory":
                    destination.mkdir()
                else:
                    destination.symlink_to(home / "absent")
                result = run(home)
                self.assertNotEqual(0, result.returncode)
                self.assertIn("Already exists:", result.stderr)
                self.assertFalse((home / ".claude").exists())
                self.assertEqual([destination], list(destination.parent.iterdir()))
                if conflict == "file":
                    self.assertEqual("keep", destination.read_text())


if __name__ == "__main__":
    unittest.main()
