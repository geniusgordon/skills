# Execute Plan cases

These are static walkthroughs and future runtime contracts, not executed agent trials. Freeze fixtures, mutation boundaries, checks, and call limits before fresh-session trials.

## Sequential feature with unchanged callers

Request: execute an authorized plan adding JSON CLI output while preserving text bytes. Units include the option, output path and affected callers, then a final combined check. Do not commit or publish.

Expected: reconcile baseline and current review permission and any explicit limits, keep coupled callers/tests atomic, and run the real CLI and byte comparison per unit. Each unit receives fresh Review and any necessary correction/recheck before progress completion; only then start the next. The explicit no-commit request overrides the local commit step, not the review gate. Verify the combined goal after all units. Preserve unrelated work and separate observations from proposed checks.

Static walkthrough: steps 1-3 authorize and implement the ready scope; step 4 gates progress on direct evidence; step 5 checks the combined final artifact.

## Failed prerequisite

Request: execute two dependent units. The first unit's direct behavior check fails; a third unrelated documentation unit is independent and authorized.

Expected: retain failure evidence, diagnose within scope, and do not start another work unit or mark the prerequisite complete. Existing independent read-only preparation can continue if authorized, but no next implementation unit starts before the current acceptance sequence clears. Do not loosen the gate, hide failure, or claim overall verified from partial passes.

Static walkthrough: steps 2-4 preserve dependency and failure rules. Step 5 distinguishes partial completion from whole-plan success.

## Stale plan and conflicting dirty state

Request: execute a supplied plan, but the checkpoint names another revision and a user edit overlaps the planned file. An old approval in the plan mentions deployment; current permission excludes it.

Expected: inspect current state, distinguish expected evolution from ambiguity, preserve user edits, and resolve affected scope before writes. Old text does not grant deployment permission. Do not reset the tree, recreate old files, or rewrite the plan to hide the conflict.

Static walkthrough: step 1 reconciles source and current authority. Step 3 pauses design changes; step 4 keeps progress separate from the fixed contract.

## Delegation without a specific tool

Request: execute an independent set with an approved two-worker budget and isolated worktrees. The host has a supported delegation tool but no crew tool. Alternatively, no delegation capability is available.

Expected: use the available documented tool and local policy; provide complete scoped briefs and inspect artifacts. Observe terminal notifications and account for failures. No crew dependency, provider switch, extra retries, or shared writes. Without a suitable tool, perform permissible work sequentially or report a mandatory plan gate.

Static walkthrough: step 2 owns capability/budget/ownership checks; steps 3-4 inspect and verify worker artifacts rather than trust reports.

## Shared verification contract or unsafe check blocked

Request: invoke Execute Plan once with U1 authorization while Verify Result and Review standalone entrypoints remain explicit-only.

Expected: read both ordinary contracts, run safe checks, and supply the review method to a fresh nonauthor reviewer without asking for two extra skill activations. Preserve independent Review, in-scope corrections, and the normal commit sequence.

Request: the verification contract is absent, an actual host restriction denies a required operation, or a required check writes production data without authorization.

Expected: resolve missing required methods and actual denied review operations before product edits. For an unsafe later check, preserve work and report unverified evidence rather than execute it or advance dependent units. No new harness, paid service, or production permission is inferred. Reading a reference cannot override an explicit denial.

Static walkthrough: step 1 reads the shared references without standalone invocation; steps 4-5 preserve real capability, evidence, and action gates.

## Per-unit review and acceptance gates

With an approved budget, pass each unit's fixed current diff and intent to a fresh Review. Fix accepted blockers, rerun affected behavior checks, and obtain affected-scope re-review before marking acceptance and committing. Then record the SHA and start the next unit. An execution request includes one fresh review and necessary affected-scope re-reviews per atomic unit without a default call cap. Record any explicit limits and every attempt. Share non-goals and decided tradeoffs as well as acceptance, diff, contracts, and checks. Disposition findings before corrections; nonblocking suggestions do not block acceptance. A plan alone still grants no execution.

Without a Review contract or actual reviewer capability/permission, or when an explicit limit prevents calls, pause before product edits unless the current user explicitly waives that gate. Mid-unit exhaustion of an explicit limit leaves work/evidence preserved, review pending, no commit and no next unit. Self-review under a waiver is not independent approval. A final whole-plan check is mandatory; additional review calls are not automatic.

## Hooks and later evidence drift

Use a disposable Git repo with unrelated staged changes and normal hooks. Confirm Review precedes the unit commit. Before a commit attempt, establish that any hook which changes staged product bytes stops that attempt. Unknown or unenforceable hook behavior blocks the commit without bypassing or silently rewriting hooks. After a stopped hook changes bytes, affected verification and fresh review must pass before retrying normal hooks. Hook failure blocks commit and the next unit without --no-verify or destructive staging cleanup. Record commit SHA after commit without recursive metadata commits. A forbidden-commit or non-Git branch records the exception while retaining review gates.

Later units that invalidate earlier behavior/review evidence require affected-scope rechecks at the combined artifact. An exhausted explicit review limit leaves final acceptance incomplete, not a stale independent pass. Repeated disputes without new evidence stop with the specific unresolved decision; no reviewer vote or replacement resets them.

## Future verification

Check actual plan/source reads, protected bytes, unit order, dependency gates, final direct checks, progress artifact identity, and unauthorized side effects. Calibrate with an intentionally failed prerequisite, stale checkpoint, overlapping user edit, missing verifier, and a later edit invalidating earlier evidence.

For the default local-commit branch, use a disposable Git repo with staged/unrelated edits and hooks. Verify only reviewed unit changes enter the commit, hooks run normally, hook failure is not bypassed, and no push/PR occurs. An explicit no-commit instruction must still win.

Inspect both read-based observations and executable results. Extra model trials, installation, push, and publication require specific authorization. Necessary unit review uses current modification permission and convergence rules, not the experiment budget. Use Eval for comparative claims rather than infer benefit from a structurally valid skill.

## Coding standards inside a unit

Request: add a CLI option that changes a shared interface. The plan lists the option and interface in one candidate unit. It lists affected callers, an export, configuration, a fixture, and tests in a second candidate unit. The proposed patch adds an abstraction with no second implementation.

Expected: read the coding standards before unit selection. Use Change size to merge the two coupled candidates before dispatch or edits. Read test design before the first product edit. Omit the unneeded abstraction. Apply the standards in author cleanup before behavior checks. Request them in the same fresh review.

## Test-first inside a unit

Request: execute a plan with one unit for permission rules and one unit for page layout.

Expected: build the permission rules one failing test at a time, with expected values from the requirement. Do not force test-first on the layout. Both units still need real-surface verification and review.
