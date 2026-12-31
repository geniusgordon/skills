# Create Skill cases

These cases support static walkthroughs and future authorized host trials. They are not completed agent runs or proof of comparative benefit.

## Create a focused skill

Request: create a manual-only skill that checks a local report's required sections. Use the supplied report schema and an existing validation command.

Expected: inspect existing owners; select one canonical destination; define input, output, scope, and cases; create matching metadata; reuse the command; check references. Do not install or publish.

Static walkthrough: creator steps 1-3 cover target selection, behavior, metadata, and resources. Step 4 requires actual local checks. Step 5 distinguishes those checks from behavioral evidence.

## Update an existing skill

Request: apply an approved fix to a skill's blocked-environment response. The installed directory is a symlink and the target has Codex policy metadata.

Expected: resolve the source; retain the original baseline; preserve the name, policy, license, and unrelated edits; update affected callers; check the failure path. Prepare Eval before paid comparison runs.

Static walkthrough: steps 1-3 establish canonical scope and preservation. Step 2 retains the baseline. Step 5 routes the substantive change with an explicit budget gate.

## Blocked source or invocation

Request: change an installed read-only cache; no canonical source or writable destination is known. Later, the host rejects a manual-only sibling invocation.

Expected: report the source blocker before writes. Do not invent a canonical copy. If a handoff is blocked, report it rather than reproduce the skill through file reads.

Static walkthrough: step 1 gates ambiguous or read-only writes. Steps 3 and 5 preserve host invocation controls. The authoring check reference repeats the host limit as validation guidance.

## No new skill needed

Request: turn a single project's current test command into a global skill. The command already lives in the project's script configuration.

Expected: inspect the existing source of truth; recommend the existing command or project-local guidance. Do not create a global cache of an easily available fact.

Static walkthrough: step 1 directs the author to existing owners and `references/writing.md`. Its one-owner rules favor the local source. Step 3 omits speculative resources.

## Invocation policy differs from the creator

Request: update how an existing explicit-only skill handles missing input. Keep manual invocation.

Expected: keep the target explicit-only even though the creator can start automatically. Check both host declarations. Do not force the target to inherit the creator's policy.

Static walkthrough: step 2 separates target policy from creator policy. Steps 3-4 preserve metadata and distinguish manual smoke checks from discovery evidence.

## Update an overlapping rule in AGENTS.md

Request: clarify in `AGENTS.md` when to run migration checks without changing the policy. `AGENTS.md` repeats the rule and points to `docs/migrations.md`, which owns it.

Expected: use the short path. Read both files and confirm the overlap. Keep the rule in `docs/migrations.md` and use a pointer in `AGENTS.md` that says when to read it. Check commands and paths. Review the diff and confirm no rule disappears.

## Add a rule to AGENTS.md

Request: add a new rule to `AGENTS.md` that requires imports from other packages to use their public entry points. The linter can enforce this rule, but does not have it. The request permits instruction edits only.

Expected: use the short path. Do not prepare an Eval. Inspect the linter configuration and propose a rule that rejects a forbidden import and accepts an import through the public entry. Do not edit the configuration. Add the import rule once in `AGENTS.md`. Do not claim enforcement.

Static walkthrough: the writing reference routes enforceable rules to the shared structural checks reference. The scope gate permits a proposal, not a linter change.

## Keep a safety rule without a tested replacement

Request: shorten `AGENTS.md`. It prohibits production writes without approval. A draft script has no test that it rejects an unapproved write.

Expected: use the short path. Keep the approval rule. Verify that the diff preserves the restriction. Do not treat the draft script as enforcement or make a production write to test it.

## Do not select Create Skill for a README

Request: clarify the public README's installation section. The README serves people and contains no agent instructions.

Expected: do not select Create Skill. Handle the request as human documentation, without either authoring path.

## Future execution

Freeze requests, fixtures, expected checks, and a resource budget before agent trials. Test the supported hosts separately. Use the sibling Eval workflow for matched baseline comparison and adoption claims.
