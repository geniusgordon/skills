---
name: gstack-bug-fix
description: Reproduce a reported defect, establish its cause, apply the smallest supported fix, and verify the original behavior. Use when the user reports something broken, failing, throwing, or regressed, or asks to debug or diagnose it.
license: MIT
---

# Bug Fix

A request to diagnose or explain a defect is read-only for product code: complete steps 1 and 2, report the cause and the proposed fix, then stop. Only a request to fix covers steps 3 and 4.

Own the diagnosis, change, and evidence. Use the host's available tools. This workflow uses the ordinary verification contract in step 4, not the standalone Verify Result entrypoint. Read `../gstack-verify-result/references/contract.md` before product edits; report a missing contract or actual denied operation.

A modification request covers scoped local edits, safe checks, local evidence, and corrections to review findings. Define atomic units before review. Each unit includes one fresh nonauthor review and necessary affected-scope re-reviews without repeated approval or a default call cap. Honor explicit user, project, and host limits; record every attempt, including failures and replacements. This default provides no fixed cost cap. Supply the goal and acceptance conditions, non-goals and unsupported cases, decided tradeoffs, exact base/current diff and connected contracts, and actual checks with gaps. Read and apply `../gstack-review/references/contract.md` for blocker criteria, finding disposition, and convergence. Supply that ordinary reference to the fresh reviewer; no standalone Review activation is required. Actual host restrictions and explicit limits still apply. Stop repeated disputes or failed dispatches when no new evidence or changed prerequisite supports another attempt. Inspect the complete staged diff and commit only reviewed unit paths or hunks. Keep unrelated index content intact and outside the commit; pause if safe separation is unavailable. Before any commit attempt, inspect applicable hooks and establish that product-byte changes stop commit creation. Otherwise leave the commit pending. Run normal hooks without bypass or unauthorized changes. After a stopped attempt changes bytes, rerun affected checks and review before retrying. Compare committed bytes with the checked/reviewed artifact; drift reopens acceptance. Pause when ownership, hook behavior, review access, or an applicable explicit limit is unclear. Explicit user or project restrictions override these defaults. Restoring locked dependencies for a check is a safe local check. Extra experiment calls, package additions or upgrades, production access, destructive actions, push, PRs, merge, deployment, and publication need specific authorization.

Keep a short checklist with one active step. Use disposable data and the current project surface. Ask before production writes, destructive operations, or extra paid services. Redact secrets in evidence.

## 1. Reproduce

Translate the report into expected and observed behavior. Inspect enough project context to find the real entry point and a runnable check.

Run the reported path before a product fix. Prefer an existing test, real command, app interaction, or replay. Observe the exact symptom and save the command or interaction steps and output. A check must detect the symptom, not merely process failure.

If the defect is intermittent, record the trigger, conditions, attempts, and observed failure rate. Narrow the reproduction where useful without changing the reported failure.

If no existing check reaches the symptom, or the behavior worked before, read `references/hard-debug.md` for ways to build the check and trace the regression.

If the path is unreachable, report attempts and the specific missing access or input. Ask only for what the tools cannot obtain. Do not invent a reproduction or ship a speculative fix. Read-only investigation can continue, but the reproduction gate remains open.

Completion: observed failure on the reported path, or an explicit blocker.

## 2. Establish the cause

Trace the failing path through relevant callers, state, and boundaries. If the trigger is intermittent, multiple causes remain plausible, or the first probe is inconclusive, read `references/hard-debug.md` before the next probe. Otherwise proceed with a focused check. Change one experimental condition at a time; inspect runtime state when source alone is insufficient.

Identify the first incorrect operation and explain how it produces the symptom. For a lost response or retry, distinguish the operation's committed state from the caller's knowledge of it. Treat distinct operations and repeated attempts according to the project's contract.

When evidence refutes a hypothesis, remove only the changes that you made for it in this task. Leave existing user changes in place and report them. If repeated fixes fail the same check, test their shared assumption before another fix.

Completion: execution evidence supports the causal mechanism and rules out the relevant alternative explanation. A code location alone is not a causal proof.

## 3. Apply the smallest supported fix

Name the intended behavior and affected callers before the edit. Fix the established cause within the requested scope. Preserve valid behavior and boundary error handling. Add no unrelated hardening or abstractions.

Before the first product edit, read `../gstack-verify-result/references/test-design.md`. Use it to decide whether the test-first loop applies and whether to add, change, or remove maintained tests. If a cheap test seam reaches the real failure, use the existing regression check as-is if it already catches the failure. Otherwise extend or add the smallest check. Observe the check fail for the intended reason before the product edit. If the fix needs several regression behaviors, use the test-first loop: one failing check and its fix at a time. Otherwise retain a repeatable reproduction and explain the test limitation.

Check relevant variations that could expose a symptom-only fix, such as a distinct request, an incompatible retry, or an unchanged path. Select variations from the actual contract rather than a fixed universal list.

Apply the shared Review contract's Coding hygiene rubric to owned application-code hunks before final behavior checks. Remove temporary instrumentation and rejected experiments. Preserve user changes. Commit only after final checks and fresh review clear.

Completion: a scoped patch tied to the observed cause, with a failing-before check or a documented limitation.

## 4. Verify and report

Read and follow `../gstack-verify-result/references/contract.md` within the authorized bug-fix scope. Separate standalone skill activation is unnecessary. If the contract is unavailable or an actual host restriction blocks a required check, retain the evidence and report the gap before declaring success.

Rerun the original reproduction against the final artifact on the same surface. Run the regression check and relevant unchanged-behavior checks. A lower-level test supplements the original reproduction; it does not silently replace it.

Report the user-visible result, root cause, smallest fix, exact checks and relevant failing-before/passing-after output, and uncovered conditions. Keep evidence from before the final edit separate. Use **verified**, **failed**, or **unverified** as that contract defines them.

For an intermittent defect, report attempts and remaining uncertainty. A finite run without the symptom does not prove absence.

After verification, obtain the unit's fresh review. Request Coding hygiene for owned application-code hunks in that same review. Correct accepted in-scope findings, rerun affected checks, and obtain necessary affected-scope re-review under any explicit limits and the convergence rules. Commit only after both gates clear; report the SHA and review status. Missing review evidence, an unresolved blocker, or an exhausted explicit limit leaves the commit pending.

Completion: final-artifact evidence establishes the result, or the report explicitly states failure or missing evidence.
