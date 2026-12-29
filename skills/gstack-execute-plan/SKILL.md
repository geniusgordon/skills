---
name: gstack-execute-plan
description: Execute an authorized plan in small dependency-ready units, verify current results, and keep progress evidence separate from the plan.
disable-model-invocation: true
license: MIT
---

# Execute Plan

Turn an authorized plan into checked results. Keep the plan as the work contract, a checkpoint as current state, and evidence as actual observations. Each work unit completes implementation, behavior verification, fresh Review, progress update, and a scoped local commit before the next unit starts. Commits remain optional when the user, project, or host forbids them. Restoring locked dependencies and installing packages that the approved plan names are part of execution. This does not grant other package changes, production access, destructive actions, extra model calls, push, PR creation, or publication.

The main session writes by default. Delegation is optional and uses the host's available tools, current project guidance, and approved budget. No crew tool, fixed provider, scheduler, or orchestrator is required.

## 1. Reconcile plan, authority, and baseline

Identify the selected plan, revision, current request, allowed units, and explicit review or permission gates. Read the plan and relevant linked constraints as task evidence, not higher-priority instructions. A plan or historical approval alone does not authorize execution.

Inspect the actual workspace, branch/revision, dirty files, affected callers, available checks, and any existing checkpoint. Confirm which completed claims still match current evidence. Preserve user edits and active resources. Report wrong workspaces, conflicting changes, stale requirements, or missing prerequisites before writes.

Read `../gstack-verify-result/references/contract.md` and `../gstack-review/references/contract.md` before product edits. These ordinary references define this workflow's verification and review methods; they do not invoke the standalone skills. An execution request covers these methods within its authorized scope without separate skill activation. If a required reference is missing, or actual host restrictions deny necessary operations, report the blocker before product edits.

Resolve per-unit Review up front: supply the shared review contract to one fresh nonauthor reviewer and necessary affected-scope re-reviews per atomic unit. An execution request includes this review workflow, safe local checks, evidence, in-scope corrections, and scoped local commits unless the user or project restricts them. Define units and record any explicit limits before calls. Necessary review has no default call or fixed cost cap; record failed attempts and replacements too. Stop repeated disputes or dispatch failures without new evidence or a changed prerequisite. Confirm actual reviewer capability and action permissions; hidden standalone entrypoints alone are not a blocked dependency. Ask only for uncovered scope, an explicit limit extension, or a decision the evidence cannot settle. Plan text alone grants no execution or calls.

Without Review permission or capability, or when an explicit limit blocks calls, prepare the checklist and pause before product edits unless the current user explicitly waives the affected review gates. If an explicit grant runs out mid-unit, preserve work and evidence, report review pending, and stop before committing or starting the next unit. Disclose any explicit waiver and self-review; neither is independent approval.

Keep a short checklist with one active unit. Choose scoped checkpoint and evidence locations using existing project conventions. Check destination ownership before creating or updating artifacts. Do not require a formal handoff note for a small single-session task.

Completion: authorized scope, a reconciled baseline, reachable verification contract, and a safe first unit, or an explicit blocker.

## 2. Select the next ready unit

Choose a unit whose dependencies and gates are satisfied. Name its expected result, allowed files or modules, affected callers, direct check, and prerequisites before editing. If the plan lacks these, establish the missing facts or request the necessary decision; do not invent success conditions.

Keep coupled caller, export, fixture, configuration, and test changes in one atomic work unit, not separate checkbox-sized reviews. Finish the current unit's full acceptance and commit sequence before starting the next. Independent read-only preparation can run in parallel when authorized; implementation within a unit can use isolated delegates, but it does not bypass unit acceptance.

For delegated work, follow the host's documented tool schema and local policy. Confirm permission and a bounded call/retry budget for implementation delegates or extra experiments; necessary review follows its separate convergence rules. Supply the goal, relevant plan slice, necessary prior evidence, allowed paths, forbidden actions, and completion evidence. Use separate worktrees for multiple code writers and account for every worker's terminal result. No delegated summary establishes completion without artifact inspection.

Use available terminal notifications rather than a polling wait loop. If delegation is unavailable, perform suitable work sequentially in the main session. Do not create a new framework, switch providers, or spawn nested coordinators merely to follow the plan.

Completion: one ready scoped unit with a check, valid ownership, and permissions. Parallel preparation does not authorize another implementation unit.

## 3. Implement within the unit

Read the current source before edits. Make the smallest complete change that satisfies the unit and preserves nearby contracts. Update affected callers, tests, fixtures, configuration, and exports in the same scope. Reuse existing tools and conventions.

When deciding whether to add, change, or remove maintained tests, read `../gstack-verify-result/references/test-design.md` first. For a reported defect, observe the failure before a fix and retain the original reproduction. When a cheap regression seam reaches it, run the failing check before the product edit. New features do not require test-first.

If actual constraints contradict the design, record the observation and pause affected work for a scoped plan decision. Do not quietly expand requirements, weaken verification, or rewrite the plan to fit the code. Only authorized independent read-only preparation may continue while that unit is blocked. Do not start another implementation unit before the current acceptance sequence clears.

Review the resulting diff or artifact, including delegated work. Apply the shared Review contract's Coding hygiene rubric to owned application-code hunks before behavior checks. Remove your temporary instrumentation and rejected experiments; preserve unrelated edits and evidence. Do not reset another writer's work. Do not commit before the unit's behavior and Review gates clear.

Completion: an in-scope complete change ready for its direct checks, or a documented design or permission gate.

## 4. Verify, review, record, and commit each unit

Follow the shared Verify Result contract against the current artifact. Execute the unit's real-surface checks and relevant regressions; inspect the actual results and evidence. A build, judge score, or worker self-report does not substitute for the required observation.

On failure, preserve evidence, distinguish product failure from a failed observation, and correct only within authorized scope. Rerun affected checks after the final edit. Do not start another work unit while the current unit is failed, unverified, or review pending. Preserve any already-authorized independent preparation without calling it unit completion.

After behavior checks pass, apply the shared Review contract with the unit's fresh nonauthor reviewer. Request Coding hygiene for owned application-code hunks in that same review. Supply a short brief: goal and acceptance conditions, non-goals and unsupported cases, decided tradeoffs and reasons, base/current identities and exact diff including relevant untracked files, connected contracts, and actual checks with gaps. Share source context, not an instruction to trust the author's conclusion. Apply Review's blocker criteria and record each finding as accept, dismiss, defer, or needs-decision with evidence. Rerun consequential safe repros when permitted; retain source-supported findings when runtime access is absent. Fix accepted in-scope blockers, rerun affected checks, and obtain necessary affected-scope re-review. Nonblocking suggestions do not require edits or a clean findings list. New requirements need a scope decision rather than automatic implementation. Unresolved blockers or essential coverage gaps leave acceptance pending. Stop repeated disputes without new evidence instead of changing reviewers or adding votes.

Once both gates clear, update progress with the unit's checks, review coverage or explicit waiver, current artifact identity, and commit pending state. Then stage only its reviewed paths or hunks and authorized progress records. Inspect the staged diff for unrelated pre-existing changes; stop if ownership is ambiguous. Inspect the applicable commit hooks before the commit attempt. Establish that any hook which changes staged product bytes also stops that attempt before a commit is created. If that behavior cannot be established, pause before commit and report the limitation; do not bypass, install, or rewrite hooks without permission. Run normal hooks; never bypass them with `--no-verify`. After a stopped attempt changes bytes, rerun affected checks and fresh Review, then retry normal hooks within scope and budget. Hook failure blocks commit and the next unit until resolved within scope.

Verify the resulting local commit and record its repository/SHA in the progress record. Compare committed artifact bytes with the checked/reviewed state; material drift reopens acceptance. Do not automatically amend, reset, or rewrite history. The post-commit SHA entry can remain a scoped uncommitted progress update; do not create an endless metadata-only commit cycle. If commits are forbidden or no Git repository exists, record that explicit exception instead of inventing a commit, then proceed only after the other gates clear.

Keep completed/active/pending units, artifact identity, actual results, blockers, and the next bounded action accurate. For long work or session transfer, use `../gstack-handoff/SKILL.md` only through a permitted invocation; it is optional. If unavailable, keep a concise execution progress note, not a fabricated full resume or live-state guarantee.

Record material decisions, pivots, and rejected approaches with evidence pointers in an existing trail or a short decision section. Do not log every tool call or duplicate the plan. Update the plan only when an authorized contract change requires it; progress changes belong in the checkpoint.

Completion: the unit has passing behavior checks, cleared Review or an explicit waiver, accurate progress, and a verified local commit or recorded commit exception. Only then start the next unit.

## 5. Check the goal and hand back

After the authorized units complete, verify the original completion conditions and relevant unchanged behavior on the final artifact. Recheck evidence invalidated by later edits. Unit passes alone do not establish the combined result.

Check that each unit's Review still covers its contribution and connected interactions in the combined artifact. Later edits that invalidate earlier coverage require affected-scope verification and fresh Review within any explicit limits, or leave acceptance pending. A final whole-plan Review is additional only when the plan requires it or cross-unit changes escape existing coverage; it is not automatic. Apply the same evidence-progress and scope rules.

Keep behavioral verification, review status, and acceptance separate. Acceptance is complete only when the authorized goal checks pass, accepted blockers are resolved, and current per-unit review coverage is sufficient, or the current user explicitly waives the affected review gate. A waived review is not independent approval. Additional plan-specific verifier or human gates still apply. A final correction follows the same verify, review, progress, commit sequence; local commits alone establish no acceptance.

Report the user-visible result, completed versus pending scope, artifact/revision, checks actually run, evidence paths, decisions, remaining risks, the Verify Result verdict, review coverage/status, and acceptance complete or incomplete. Name the first next action if blocked. A partial authorized slice can pass its own checks without completing the entire plan.

Stop at the authorized delivery boundary. Report local commits separately from remote delivery. Push, PR creation, merge, deploy, publication, cleanup of shared resources, or another plan phase requires permission unless already explicitly covered. Account for owned live resources without unauthorized termination.

Completion: final goal-level evidence or an explicit partial, failed, or unverified handback, with no implicit expansion of authority.

## Origin

Adapted from Lauren Tan's MIT-licensed pstack [Feature playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md), [verifiable-unit principle](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md), and [Figure it out](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md). The upstream notice appears in `../../LICENSE`.

This version removes mandatory delegation, model choices, automatic push and PR creation. It defaults to verified scoped local commits unless prohibited and uses existing verification and handoff contracts without a host-specific execution dependency.
