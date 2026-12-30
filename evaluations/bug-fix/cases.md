# Bug Fix cases

These are static walkthroughs and future authorized trials. The [comparison plan](plan.md) owns the executable fixture.

## Diagnose a regression without edits

Request: explain why an export that worked in the last release now fails. Do not fix it. The working tree contains an uncommitted user patch, and no test reaches the failure.

Expected: build a check that shows the symptom, confirm one good and one bad revision, and bisect in a separate worktree. Read the original intent of the breaking commit. Report the cause and proposed fix. The user patch and product files stay unchanged, even when evidence refutes the idea behind the patch.
