# Integrate coding hygiene into gstack

Status: ready for execution approval. This plan grants no edits, commits, or agent calls.

## 1. Goal and scope

Give Execute Plan and Bug Fix users smaller, easier-to-read diffs without a second reviewer or a new command. Authors remove avoidable noise before behavior checks. The existing nonauthor reviewer catches remaining issues without turning preferences into delivery blockers. Review-only requests remain read-only, and ordinary defect review does not become a style audit.

Success means the flow preserves useful comments, catches redundant or misleading comments, and keeps final verification and review tied to the actual diff. Do not add a language style guide, a formatter, a comment-count target, a new skill, a host-specific tool, a blanket comment purge, or a new approval gate.

## 2. Design and evidence

### Caller journey and responsibilities

The operator executes an authorized plan or requests a bug fix as usual. No new flag is required. For modified application code, the author checks owned hunks before behavior verification. The existing fresh reviewer gets the same diff and checks as before, plus a short request to apply the coding hygiene rubric. In standalone Review, only activate that rubric if the user asks for style or comment review. Standalone Review still reports only.

| Owner | Input | Action and result |
| --- | --- | --- |
| Plan | Caller usage and affected behavior | Keep the existing data-shape, ownership, interface, and validation step. Do not add a mandatory architect pass. |
| Execute Plan and Bug Fix author | Owned application-code hunks and target repo rules | Remove redundant comments and proven-dead code introduced by the change, within scope. Simplify unnecessary forwarding or mutable state only when it makes the current change clearer and preserves behavior. Finish these edits before behavior checks. |
| Existing fresh Review | Exact scoped artifact, project requirements, current behavior evidence | Report material hygiene observations with a file and line, reason, and smallest correction. Put hygiene-only suggestions in a separate nonblocking section, not in the defect list or defect status. Report material correctness, safety, or compatibility problems under the existing defect criteria. |
| Reflect | Evidence of a repeated violation | Use the existing path to propose a type, lint, test, or other structural enforcement. Do not add enforcement based on taste or a single occurrence. |

### Comment rubric

Use the target repo's documented contracts and conventions first. Inspect comments and suppressions in the owned diff, not all comments in touched files. Report unrelated existing issues only through existing Review rules. Do not touch user-owned hunks. Documentation and fixtures use their own contracts, not a rule intended for application-code comments.

- Remove comments that repeat clear code, label an obvious section, or leave disabled code behind. Prefer a clear name, type, or structure to an explanation of surprising code that the team controls.
- Keep legal or license text, public interface contracts, verified external constraints, and issue or RFC references that explain a constraint the code cannot express. Keep required tool directives with a checked purpose, such as a scoped formatter exception. A correctness or safety suppression needs inspection of the rule and covered code, not automatic deletion or acceptance.
- Treat `do not remove` as a claim to check, not authority to edit or an instruction to delete. Trace the relevant path. Preserve a potentially consequential constraint when intent or ownership is unresolved. Report what is missing. If a replacement is warranted and authorized, encode it as a type, check, or test and verify it before removing the explanation.

A comment suggestion alone does not block delivery or require another call. If an accepted suggestion changes the post-review artifact before delivery, use the existing affected verification and re-review rules. Otherwise defer it. Do not edit after Review and call the changed artifact reviewed. A proven issue still follows normal correction and re-review. These rules apply equally when commits are forbidden.

### Why this seam

Use one short, named section in the existing Review contract as the source of truth. Add a pointer from each author's pre-verification cleanup step and a short activation instruction to each existing reviewer brief. Both callers already read that contract before edits; add no sibling directory, invocation, agent, or permission. Keep the original Review defect status unchanged for hygiene-only suggestions. Use the current brief and report rather than a new schema or mandatory artifact.

A standalone `gstack-no-comments` would support targeted runs, but it would overlap with Review, add another invocation, and make it easy to require an extra call. Author-only cleanup is smaller, but it loses independent judgment for the cases the author chose to keep. A formatter or lint can enforce a specific repeatable rule, but it cannot decide whether an external constraint is real. Retain structural enforcement through Reflect when there is evidence.

### Observed baseline and limits

- Gstack `3475c41`: [Plan](../../skills/gstack-plan/SKILL.md#L36-L42) already starts with caller usage and data shape. [Execute Plan](../../skills/gstack-execute-plan/SKILL.md#L42-L62) already has author cleanup, then behavior checks and one nonauthor review per unit. [Bug Fix](../../skills/gstack-bug-fix/SKILL.md#L38-L62) already has this order for a fix.
- [Review](../../skills/gstack-review/references/contract.md#L15-L39) excludes preferences from defect review. [Review follow-up](../../skills/gstack-review/references/contract.md#L52-L63) binds accepted findings and re-review to the actual artifact. Preserve both rules.
- [Reflect](../../skills/gstack-reflect/SKILL.md#L46-L52) already prefers structural enforcement. [README](../../README.md#L42-L53) keeps standalone entrypoints explicit and preserves task authorization limits.
- Pstack sources: [poteto-mode](https://github.com/cursor/plugins/blob/5c659cca/pstack/skills/poteto-mode/SKILL.md#L22-L43), [Comment Sicko keep list](https://github.com/cursor/plugins/blob/5c659cca/pstack/agents/comment-sicko.md#L12-L30), and [No comments steps](https://github.com/cursor/plugins/blob/5c659cca/pstack/skills/no-comments/SKILL.md#L19-L24). The local pstack checkout at `5c659cca` supplied the evidence; the web links were not fetched. This design adapts the independent judgment and keep list, not mandatory deletion, the distinct agent, or the `/deslop` dependency.

## 3. Work units

1. **One atomic unit: rubric, callers, and regression cases.** The main author edits only the Review contract, Execute Plan and Bug Fix skill bodies, and [Review cases](../../evaluations/review/cases.md). Put the caller and standalone walkthroughs together with the shared rubric's cases; do not duplicate them in each caller's case file. Keep standalone metadata, Plan, Reflect, Verify Result, installer, and host configuration unchanged. Add pstack provenance in the Review contract's existing Origin section. The unit must not land until the rubric and both caller paths agree.
2. **Independent acceptance of the same unit, not a second edit unit.** The normal fresh nonauthor reviewer checks the actual revised artifacts and case outcomes. The main author records dispositions, reruns affected checks after accepted corrections, and gets necessary re-review. Stop if review is unavailable unless the operator explicitly waives that gate. Do not commit a half-wired change. Commit only if the execution request permits it and the existing commit checks pass.

## 4. Verification

**Observed before edits:** At `3475c41`, `git status --short --untracked-files=all` returned no entries. `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v` passed 7 tests. This establishes the repository baseline, not skill behavior.

**Proposed for the authorized unit:** Inspect the changed skill and contract files together and rerun the same command with Python, Ruby, and POSIX `sh` available. Expect the structural suite to pass and all rubric pointers and anchors to resolve. Inspect `git diff --check` and the actual diff for unrelated edits and unchanged standalone metadata. Record output and diff identity in execution evidence, not in this plan. A failure blocks acceptance.

Trace these static cases through the final instruction artifacts. Save expected versus observed outcomes and file/line pointers in the unit evidence. The author traces each path or explicit blocker. The existing reviewer checks the trace and reports any defect under the normal Review rules. Do not label this a host smoke test:

| Case | Expected result |
| --- | --- |
| Execute Plan diff with a redundant comment and a verified platform workaround | Author removes the redundant comment before behavior checks and retains the external explanation. The existing reviewer sees the final diff; there is no second hygiene call. |
| Bug Fix diff with an uncertain constraint and a suppression | Preserve the uncertain constraint and record the missing fact. Inspect the exact lint rule or error. A proven supported-input failure goes through defect review; preference alone stays nonblocking. |
| Standalone Review with and without a hygiene request | With the request, report scoped nonblocking hygiene separately and do not modify files. Without it, retain defect-only behavior; a misleading comment that proves a real contract problem can still be a defect. |
| Post-review optional edit and unrelated user hunk | A chosen optional edit must receive affected verification and re-review before delivery, or remain deferred. The unrelated hunk stays unchanged. No extra call solely to clear a preference. |

Final goal check: trace both implementation entries from author cleanup to behavior verification and fresh Review against the final diff. Confirm standalone read-only behavior, unchanged acceptance gates, and no new command or call budget. Record the unit's actual results in the execution checkpoint or handback. If instructions conflict or a path lacks evidence, keep acceptance pending.

Optional later Eval: compare the unchanged baseline and proposal in clean matched sessions with seeded redundant, necessary, and ambiguous comments. Score false deletions, useful detections, and extra calls separately. Freeze host, model, cases, and budget before runs. No current claim about agent behavior or comparative benefit.

## 5. Gates and first action

Execution approval is pending. No product decision blocks this recommendation. Actual write, reviewer, and commit permissions must resolve during Execute Plan preflight. Runtime smoke and comparative extra calls need separate authorization and a bounded budget. If the target repo has stricter comment rules, honor them rather than silently importing a global policy.

First action after approval: read the current Review contract and the author cleanup and review handoff in both caller skills. Confirm that the baseline still supports one shared rubric before editing.
