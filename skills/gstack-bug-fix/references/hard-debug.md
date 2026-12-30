# Hard-debug methods

Use these methods when no existing check reaches the symptom, the behavior worked before, the trigger is intermittent, several causes fit the evidence, or an initial probe cannot distinguish them. Simple, established causes do not need a fixed number of hypotheses.

## Make the check repeatable

Name one command or interaction sequence that exercises the reported path and asserts the exact symptom. Run it before the fix. Prefer existing project controls; create a small replay script only when necessary.

If no existing check reaches the symptom, choose the cheapest method that does:

- Send the failing request to a local server with a script.
- Run the command with a fixture and compare its output with a known-good result.
- Drive the UI with a browser script and assert on the page, console, or network.
- Replay a captured request, payload, or event log through the code path. Redact secrets first.
- Run one service or module with substitutes for its external systems.
- Generate many random inputs when the output is only sometimes wrong. Record the seed.
- Send the same input to the old and new versions, or to two configurations, and compare the results.

Keep the signal fast and specific. Pin inputs, random seeds, and timing where feasible. For intermittent failures, repeat the trigger and record attempts and failures. Higher reproduction frequency helps diagnosis; a changed trigger still needs evidence that it represents the original mechanism.

Reduce one input or step at a time and rerun the check. Keep reductions only while the same failure survives. Retain the original scenario for final verification.

## Trace a regression

When the behavior worked before, find the change that broke it. Confirm one good and one bad revision with the same check. Then run `git bisect` with that check in a separate worktree, so that user edits stay untouched.

Read the commit and its linked discussion for the original intent. The fix must preserve that intent or state why it no longer applies. The commit that exposed a defect is not always its cause.

## Distinguish causes

Write the plausible causes that remain after initial evidence. Rank them by supporting evidence and probe cost. For each, state a prediction and a probe that could contradict it. Do not invent alternatives to reach a quota.

Choose the next probe for how much uncertainty it removes. Change one condition at a time. Prefer a debugger or targeted boundary observation over broad logging.

When a probe refutes a cause, remove only the changes that you made for it in this task. Report existing user changes that depend on that cause; do not remove them. If repeated fixes share a failed premise, probe that premise directly.

## Keep instrumentation temporary

Give diagnostic logs a unique marker. Record which files and artifacts belong to the probe. Remove only your temporary instrumentation before the final reproduction, then inspect the marker and changed files to confirm cleanup.

For performance symptoms, establish the measured baseline and relevant profile before a fix. Separate instrumentation overhead from the behavior under measurement.

## Provenance

Method reference: [Matt Pocock's diagnosing-bugs skill](https://github.com/mattpocock/skills/tree/main/diagnosing-bugs). This reference summarizes methods; it does not copy the upstream procedure or require that skill to be installed.
