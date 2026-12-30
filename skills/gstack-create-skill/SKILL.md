---
name: gstack-create-skill
description: Create or edit a skill, AGENTS.md, CLAUDE.md, or other agent instructions. Do not use for documentation for people, such as a README.
license: MIT
---

# Create Skill

Create or update a skill or another agent instruction file, such as AGENTS.md or CLAUDE.md. Use the target repository's conventions and the host's tools.

## Choose a path

Choose by target first.

- For an agent instruction file that is not a skill, use the short path, even if you add or change a rule.
- For a new skill or a substantive change to a skill's behavior, use the full five steps. Examples include changes to decisions, failure handling, invocation, and workflow order.
- For a small wording edit to a skill, use the short path.

Both paths use the authorization, review, and commit gates below. Automatic selection does not grant permission to edit.

## Authorization, review, and commit

A request to create or modify agent instructions authorizes that scope. A reflection proposal alone does not authorize edits.

A modification request covers scoped local edits, safe checks, local evidence, and corrections to review findings. Define atomic units before review. Each unit includes one fresh nonauthor review and necessary affected-scope re-reviews without repeated approval or a default call cap. Honor explicit user, project, and host limits; record every attempt, including failures and replacements. This default provides no fixed cost cap. Supply the goal and acceptance conditions, non-goals and unsupported cases, decided tradeoffs, exact base/current diff and connected contracts, and actual checks with gaps. Read and apply `../gstack-review/references/contract.md` for blocker criteria, finding disposition, and convergence. Supply that ordinary reference to the fresh reviewer; no standalone Review activation is required. Actual host restrictions and explicit limits still apply. Stop repeated disputes or failed dispatches when no new evidence or changed prerequisite supports another attempt. Inspect the complete staged diff and commit only reviewed unit paths or hunks. Keep unrelated index content intact and outside the commit; pause if safe separation is unavailable. Before any commit attempt, inspect applicable hooks and establish that product-byte changes stop commit creation. Otherwise leave the commit pending. Run normal hooks without bypass or unauthorized changes. After a stopped attempt changes bytes, rerun affected checks and review before retrying. Compare committed bytes with the checked/reviewed artifact; drift reopens acceptance. Pause when ownership, hook behavior, review access, or an applicable explicit limit is unclear. Explicit user or project restrictions override these defaults. Extra experiment calls, installation, production access, destructive actions, push, PRs, merge, deployment, and publication need specific authorization.

## Short path

Skip full-path steps 1-5. Use these actions instead. If a skill edit changes behavior in a substantive way, use the full path.

For an agent instruction file that is not a skill, prepare an Eval only if the user asks for one. Apply the permissions and budget limits in full-path step 5.

1. Read `references/writing.md` for the rules for agent instructions.
2. Resolve installed symlinks to the canonical source. Stop if the destination is unclear, read-only, or a generated copy. Read the whole target. Read only the references that relate to the edit or whose read condition applies. Identify the observed problem from the request and evidence.
3. Prefer a structural check. Propose it if the request does not cover it. Make the smallest edit in the one place that owns the rule. Preserve unrelated edits, metadata, and licenses.
4. Verify each pointer that the edit adds or changes. Verify facts such as commands and paths against the repository. Run relevant local checks. For a skill, use the applicable format and invocation checks in `references/authoring-checks.md`. Inspect the diff for duplicate or lost rules.
5. Complete the fresh review and any necessary re-reviews. Commit only the checked and reviewed unit as permitted above. Report the canonical paths, checks, review coverage, commit SHA if available, and gaps.

## Full path

### 1. Establish the target

Extract the purpose, intended users and hosts, inputs, output, and success conditions from the request and current evidence. Ask only for decisions the evidence cannot settle.

Read `references/writing.md` before you design agent instructions. Inspect existing owners before you add a new file. Keep project-specific guidance in the target repository.

Resolve installed symlinks to the canonical source. Read the target, directly used resources, invocation metadata, and affected callers. Preserve unrelated user edits and license notices. If the destination is ambiguous or read-only, resolve it before writes; never edit a generated copy or plugin cache.

For a new gstack skill, use a matching `gstack-<name>` directory and frontmatter name. Keep existing names unless a rename is authorized.

Completion: one canonical destination, authorized scope, intended hosts, and observable success conditions.

### 2. Define the behavior

Choose a workflow or a reference. State inputs, outputs, scope limits, failure paths, and permission gates where they change an action.

For skills, choose explicit or automatic invocation for the target separately from this creator's policy. New gstack skills default to explicit invocation. For automatic targets, describe concrete use conditions and near-misses.

Prepare representative requests and expected checks: an ordinary case, a meaningful edge or blocked case, and an adjacent out-of-scope case. Reuse existing cases when they cover the change. For updates, retain the original artifact or revision as a baseline before edits.

Completion: a bounded behavior contract and cases that distinguish success, failure, and out-of-scope work.

### 3. Write the instructions

Apply `references/writing.md` to the instructions. For a skill, put YAML frontmatter with a nonempty `name` and `description` before the Markdown body. Match the directory name and portable name rules. Prefer a `SKILL.md` body below 500 lines.

Add scripts only for repeated or fragile deterministic work. Add assets only when the output needs them. Reuse existing tools; omit empty directories, template TODOs, and speculative helpers.

Use skill-root-relative paths and tool-neutral instructions. Name runtime dependencies and alternatives honestly. Keep private examples and machine-specific paths out of shared skills.

In skill updates, preserve existing host metadata unless the request changes it. For an explicit-only gstack skill, set `disable-model-invocation: true` in `SKILL.md` and `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. For an automatic gstack skill, omit the frontmatter setting and set the Codex policy to `true`.

Separate standalone entrypoints from shared methods. Put a method needed by an authorized parent workflow in an ordinary reference; link it from both callers and explicit skill wrappers. Keep its scope limits and required acceptance gates with the method. A hidden entrypoint is not itself an action denial. Honor actual host restrictions; do not reproduce a denied skill as a workaround. Extra experiments still require their own authorized invocation and budget.

Completion: the requested artifact and affected callers express one consistent behavior without unrelated changes.

### 4. Check the artifact

Read and apply `references/authoring-checks.md`. Run available local checks against the final artifact. Execute added or changed scripts with disposable inputs, including a relevant failure case.

Walk each prepared case through the instructions and inspect its expected path. Label this as a static walkthrough unless an agent actually executes the case. A validator pass proves only the checks that validator implements.

When an authorized host smoke check is available, verify discovery, explicit loading, and reference access. Record the host version and actual evidence. Manual loading does not prove automatic discovery or improved behavior.

Completion: structural checks pass, executable resources have observed results, and missing runtime evidence remains explicit.

### 5. Evaluate when warranted and report

For a substantive change to a skill's behavior, prepare a handoff to `../gstack-eval/SKILL.md`. Include the baseline, proposed artifact, behavioral question, cases, checks, and available host capabilities.

Read and follow Eval only when the host permits this handoff. If Eval is missing or invocation is blocked, report the dependency or permission gap. Do not copy its experiment protocol here.

Obtain a run budget before extra paid model calls. If scope, host permission, and budget already cover the comparison, continue without a redundant approval request. Otherwise prepare the plan and pause before execution.

Revise only within authorized scope after observed failures. Keep structural correctness, smoke results, and comparative behavior evidence separate. Clearer wording alone proves no improvement.

After local checks, complete the fresh review, in-scope corrections, and necessary affected-scope re-reviews under any explicit limits and the convergence rules. Commit only the checked and reviewed unit, then report its SHA, canonical paths, actual checks, review coverage, and remaining uncertainty. A blocked review leaves the commit pending. Extra evaluation remains optional and separately budgeted.

Completion: a checked artifact with honest evidence, or a specific blocker; any comparative claim follows Eval's evidence rules.

## Sources

This original synthesis uses [the source survey](../../docs/skill-authoring-survey.md). It does not reproduce Cursor's unavailable built-in implementation or require vendor creator scripts.
