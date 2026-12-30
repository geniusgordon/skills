# gstack

The `gstack-` skill prefix identifies this collection from `geniusgordon/skills`. It does not use a host-specific plugin namespace.

Portable engineering skills for Claude Code, Codex CLI, and pi agent.

Each skill uses the directory-based Agent Skills format. Instructions use host capabilities rather than fixed tool names, model IDs, or transcript paths.

## Available skills

| Skill | Purpose |
| --- | --- |
| [eval](skills/gstack-eval/SKILL.md) | Compare a skill or workflow change against the current baseline before adoption. |
| [verify-result](skills/gstack-verify-result/SKILL.md) | Manually verify observable results. Experimental; pilots show no correctness gain over the tested baseline. |
| [bug-fix](skills/gstack-bug-fix/SKILL.md) | Reproduce, diagnose, fix, and verify a defect. Automatic or manual. Draft; uses the shared verification contract. |
| [reflect](skills/gstack-reflect/SKILL.md) | Extract lessons from real work and propose targeted skill edits. Changes require approval. |
| [create-skill](skills/gstack-create-skill/SKILL.md) | Create or edit a skill, `AGENTS.md`, `CLAUDE.md`, or other agent instructions. Automatic or manual. Draft. |
| [plan](skills/gstack-plan/SKILL.md) | Ground a task, settle its design, and write a verifiable plan. Stops before production implementation. Draft. |
| [arena](skills/gstack-arena/SKILL.md) | Compare independent candidates, select and synthesize an artifact, then verify it within an approved budget. Draft. |
| [handoff](skills/gstack-handoff/SKILL.md) | Save a task checkpoint or reconcile its resume point without implicit execution permission. Draft. |
| [prototype](skills/gstack-prototype/SKILL.md) | Answer a design question with a feasibility probe, a clickable state model, or switchable UI variants. Automatic or manual. Draft. |
| [execute-plan](skills/gstack-execute-plan/SKILL.md) | Implement, verify, review, record, and commit each authorized unit before the next. Uses shared verification and review contracts. Draft. |
| [review](skills/gstack-review/SKILL.md) | Report actionable defects in a fixed change and connected code, with reproduced or source-supported evidence. Automatic or manual. No automatic fixes. Draft. |
| [research](skills/gstack-research/SKILL.md) | Answer a question from primary sources and save a cited note. Automatic or manual. No product changes. Draft. |

## Choose a starting skill

Choose the entry that matches the current task. This index is a lookup aid, not an automatic router. Hosts do not necessarily read this README.

| Task | Start here |
| --- | --- |
| Plan a new feature or a nontrivial change | [Plan](skills/gstack-plan/SKILL.md); use [Prototype](skills/gstack-prototype/SKILL.md) for an empirical question or [Arena](skills/gstack-arena/SKILL.md) for competing artifacts. |
| Answer a question that needs external sources | [Research](skills/gstack-research/SKILL.md) |
| Implement an authorized plan or fix a reported defect | [Execute Plan](skills/gstack-execute-plan/SKILL.md) for a plan; [Bug Fix](skills/gstack-bug-fix/SKILL.md) for a defect. Both use [Verify Result](skills/gstack-verify-result/SKILL.md). |
| Check completed work or transfer task state | [Verify Result](skills/gstack-verify-result/SKILL.md) for behavior; [Review](skills/gstack-review/SKILL.md) for defects; [Handoff](skills/gstack-handoff/SKILL.md) for checkpoint or resume. |
| Improve instructions after real work | [Reflect](skills/gstack-reflect/SKILL.md), then approve selected edits; use [Create Skill](skills/gstack-create-skill/SKILL.md) for substantive authoring. |
| Create or edit agent instructions, or compare a workflow change | [Create Skill](skills/gstack-create-skill/SKILL.md) for authoring; [Eval](skills/gstack-eval/SKILL.md) for a matched behavior comparison. |

```text
New requirement -> Plan -> execution approval -> Execute Plan -> Verify Result -> Review acceptance
                    | optional: Prototype / Arena
Reported defect -> Bug Fix -> Verify Result
Task transfer   -> Handoff checkpoint -> Handoff resume
Real-work lesson -> Reflect -> edit approval -> Create Skill -> optional Eval
```

The arrows describe workflow relationships. Hosts can select Review, Bug Fix, Research, Prototype, and Create Skill automatically. All other standalone entrypoints remain explicit-only. Execute Plan and Bug Fix use ordinary verification and review references within the authorized task; they require no separate activation of those entrypoints. Actual host restrictions still apply. Prototype and Arena can run independently.

## Task authorization

A clear modification request covers scoped local edits, safe checks, local evidence, review corrections, and a scoped local commit. Define atomic units before review. Each unit includes one fresh nonauthor review and necessary affected-scope re-reviews without repeated approval or a default call cap. Record every attempt, including failures and replacements. Explicit user, project, and host limits override this default. Necessary review has no fixed cost cap; this is not authorization for unrelated model calls.

Plan-only, review-only, reflect-only, verification-only, and resume-only requests keep their original delivery boundaries. A current request selecting concrete Reflect edits permits those edits without another approval pause. Shared references provide methods, not additional authority. Standalone skill handoffs still follow host invocation controls. A plan or checkpoint cannot grant execution by itself.

Ask once for uncovered actions or limits. Extra Arena/Eval runs, judges, holdouts, and retries need a separate bounded budget. Unapproved package additions or upgrades, skill installation, production access, destructive operations, push, PRs, merge, deployment, and publication need specific authorization. Reuse an existing current-task grant when it covers the next action. Scope changes, exhausted explicit limits, ambiguous ownership, or host denial remain blockers.

Run normal hooks and preserve unrelated staged edits. Product-byte changes require affected checks and review before commit. Missing review or unsafe hooks leave the commit pending. These instruction defaults do not bypass host permissions or enforce a monetary cap.

## Install locally

1. Clone the repository into a directory you choose:

   ```sh
   git clone https://github.com/geniusgordon/skills.git geniusgordon-skills
   cd geniusgordon-skills
   ```

2. From the repository root, link all skills into each host's personal location:

   ```sh
   (
     set -eu
     for base in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
       for name in gstack-eval gstack-verify-result gstack-bug-fix gstack-reflect gstack-create-skill gstack-plan gstack-arena gstack-handoff gstack-prototype gstack-execute-plan gstack-review gstack-research; do
         destination="$base/$name"
         if [ -e "$destination" ] || [ -L "$destination" ]; then
           printf 'Already exists: %s\n' "$destination" >&2
           exit 1
         fi
       done
     done
     mkdir -p "$HOME/.claude/skills" "$HOME/.agents/skills"
     for base in "$HOME/.claude/skills" "$HOME/.agents/skills"; do
       for name in gstack-eval gstack-verify-result gstack-bug-fix gstack-reflect gstack-create-skill gstack-plan gstack-arena gstack-handoff gstack-prototype gstack-execute-plan gstack-review gstack-research; do
         ln -s "$(pwd)/skills/$name" "$base/$name"
       done
     done
   )
   ```

   The block checks all destinations before it creates links. Existing entries, including dangling symlinks, stop installation. Inspect the reported entry before you choose another name or replace it. Do not run concurrent installations. Keep the checkout in place while the links are installed.

Claude Code reads `~/.claude/skills/`. Codex CLI and pi read `~/.agents/skills/`. The checkout's `skills/` directory alone is not an automatic discovery location.

Start a new session after installation. In an existing pi session, use `/reload`.

After a rename, pi uses the frontmatter name, not an old symlink's basename. An old installed path is not a portable command alias. Use the `gstack-` commands below.

| Host | Eval | Verify Result |
| --- | --- | --- |
| Claude Code | `/gstack-eval <request>` | `/gstack-verify-result <request>` |
| Codex CLI | `$gstack-eval <request>` | `$gstack-verify-result <request>` |
| pi agent | `/skill:gstack-eval <request>` | `/skill:gstack-verify-result <request>` |

Hosts can select Review, Bug Fix, Research, Prototype, and Create Skill automatically from a matching request. All other skills require explicit invocation. Invoke Bug Fix with `/gstack-bug-fix <request>` in Claude Code, `$gstack-bug-fix <request>` in Codex, or `/skill:gstack-bug-fix <request>` in pi. It reads the shared Verify Result and Review references, so keep those sibling directories installed. No separate activation of their standalone entrypoints is required. Resolve relative references from the loaded skill's directory.

Invoke Reflect with `/gstack-reflect`, `$gstack-reflect`, or `/skill:gstack-reflect` respectively. It reviews the current work and proposes changes. It waits for selection on reflect-only requests; it applies concrete edits already selected by the current request without another approval pause. It does not publish automatically.

Invoke Create Skill with `/gstack-create-skill <request>`, `$gstack-create-skill <request>`, or `/skill:gstack-create-skill <request>` respectively. Use it for agent instructions, not for documentation for people, such as a README. Name the target and the problem or purpose. For a skill, name the intended hosts. A target skill has its own invocation policy. New gstack skills default to explicit invocation.

Invoke Plan with `/gstack-plan <request>`, `$gstack-plan <request>`, or `/skill:gstack-plan <request>` respectively. It grounds the project, compares designs when needed, and writes the plan using the project's artifact convention. For a data model or shared interface change, it first presents a one-page design brief and stops for your choice. It does not implement the plan.

Invoke Arena with `/gstack-arena <request>`, `$gstack-arena <request>`, or `/skill:gstack-arena <request>` respectively. Define the artifact and scope. Candidate calls, an optional judge, and retries need an approved bounded budget. Arena selects an artifact; Eval compares workflow behavior.

Invoke Handoff with `/gstack-handoff checkpoint <task and note path>` or `/gstack-handoff resume <note path>` in Claude Code. Use `$gstack-handoff` in Codex or `/skill:gstack-handoff` in pi with the same arguments. Resume-only requests identify the next action without starting implementation. A live checkpoint is not a clean pause or a durable copy of dirty code.

Invoke Prototype with `/gstack-prototype <question and limits>`, `$gstack-prototype <question and limits>`, or `/skill:gstack-prototype <question and limits>` respectively. It operates a scoped scratch experiment and returns observations, limitations, and cleanup state, not production code. It needs no full plan. A feasibility probe normally uses one variant. A state or flow prototype is one clickable file. A visual prototype normally has three variants. The last two wait for your choice before the result is final.

Invoke Execute Plan with `/gstack-execute-plan <plan path and authorized scope>`, `$gstack-execute-plan <plan path and authorized scope>`, or `/skill:gstack-execute-plan <plan path and authorized scope>` respectively. Keep the Verify Result and Review sibling directories installed for their shared references. The execution request includes those methods without separate skill activation. Missing references or actual denied operations remain pre-edit blockers. It defaults to scoped local commits only after each unit passes behavior checks and fresh Review, unless commits are forbidden or the current user explicitly waives the review gate. Record any explicit user, project, or host limits and confirm host permission before product edits. Push, PR creation, deployment, and extra experiment calls still need authorization.

Invoke Review with `/gstack-review <scope and intent>`, `$gstack-review <scope and intent>`, or `/skill:gstack-review <scope and intent>` respectively. Supply the goal and acceptance conditions, non-goals and unsupported cases, decided tradeoffs, exact diff and connected contracts, and actual checks with gaps. Fresh means independent judgment, not missing feature context. Review separates blockers from nonblocking improvements and retains reproduced and source-supported evidence. The caller records accept/dismiss/defer/needs-decision; a finding is not a new instruction. Re-review covers original findings, correction-induced defects, and necessary interactions. Stop disputes or dispatch failures without new evidence or changed prerequisites. Additional panels and experiments need separate authorization.

Invoke Research with `/gstack-research <question>`, `$gstack-research <question>`, or `/skill:gstack-research <question>` respectively. It saves a cited note in the project's research location and does not implement the result.

Distinguish a standalone skill handoff from a shared reference. Execute Plan, Bug Fix, and Create Skill read the ordinary contracts at [verification](skills/gstack-verify-result/references/contract.md) and [review](skills/gstack-review/references/contract.md) where their workflow requires them. The explicit Verify Result and Review wrappers read the same files. This structure defines parent behavior rather than bypassing a denied invocation. Other standalone handoffs, including extra Eval experiments, still require host permission and applicable budgets. Honor explicit host denials; never reproduce a denied skill as a workaround.

Plan, Execute Plan, Bug Fix, and Review share the [coding standards](skills/gstack-review/references/coding-standards.md). Keep the Review directory available for this reference.

For explicit-only skills, Claude Code and pi use `disable-model-invocation: true` in `SKILL.md`, and Codex uses `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. Review, Bug Fix, Research, Prototype, and Create Skill omit the first setting and set the second to `true`. `AUTOMATIC_SKILLS` in `tests/test_structure.py` lists the automatic skills. These settings restrict automatic selection; they are not permission or sandbox controls. In Pi, `enableSkillCommands` controls command discovery, not parent composition; `allowed-tools` is ignored. No global bypass setting is required. Use `/skill:gstack-execute-plan` and reload after skill edits. Runtime model behavior and cross-host composition still need separate verification.

Official host references:

- [Claude Code skills](https://code.claude.com/docs/en/skills).
- [Codex skills](https://developers.openai.com/codex/skills).
- [pi skills](https://github.com/badlogic/pi-mono/blob/main/packages/coding-agent/docs/skills.md).

## Evaluate a change

Use your host's explicit eval command with this request:

```text
Compare my current bug-fix workflow with this proposed change.
Prepare the cases, rubric, and run budget first. Wait for approval before paid runs.
```

The skill requires independent sessions and matched project state. It uses available native agent facilities or installed CLIs. It reports blocked execution if neither supports the required isolation.

Executable checks take priority over judge scores. Missing execution records limit process claims. A same-family judge or non-blinded review must appear as a limitation.

## Conditional methods

Bug Fix reads [hard-debug methods](skills/gstack-bug-fix/references/hard-debug.md) when no existing check reaches the symptom, the behavior worked before, causes remain uncertain, or the trigger is intermittent. Reflect reads [environment-review methods](skills/gstack-reflect/references/environment-review.md) when session evidence points to tooling, navigation, or context friction.

Plan reads a [planning adapter](skills/gstack-plan/references/prototype.md) for small safe empirical probes that can change its design. Standalone Prototype owns the complete experiment method. Plan keeps its bounded local probe capability without a Prototype, Arena, or Handoff dependency; broader experiments require separate permitted invocation. Its [cases](evaluations/plan/cases.md) define the wider scope; the empirical-fork regression described below ran locally, but no comparative evaluation established Plan's benefit.

Prototype reads [interactive methods](skills/gstack-prototype/references/interactive.md) for state, flow, and visual questions. Its [cases](evaluations/prototype/cases.md) cover user-chosen variants, parser behavior, operated UI, timing limits, unavailable environments, and failed-attempt cleanup. One local Pi parser smoke executed ten synthetic inputs, retained evidence, and removed owned scratch state. A separate Plan regression executed seven inputs without a Prototype sibling and stopped at a plan. Source bytes remained unchanged. UI, failure cleanup, native commands, cross-host behavior, and comparative benefit remain unverified.

Arena uses a [run record](skills/gstack-arena/references/run-record.md) for scope, attempts, selection, and final evidence. Its [five cases](evaluations/arena/cases.md) cover design/code candidates, dropouts, missing grants/judges, and synthesis failures. One local design-only smoke completed two same-model candidates and a main-agent synthesis; no judge, native skill-command trial, dropout, code-worktree trial, or comparative benefit was established.

Handoff uses a [checkpoint contract](skills/gstack-handoff/references/checkpoint-template.md) for task state and evidence. Its [five cases](evaluations/handoff/cases.md) define the broader trial scope. Three local Pi sessions exercised checkpoint creation, unchanged-state resume, and changed-state resume in a synthetic dirty repository. They preserved user edits, identified stale evidence, and rejected historical destructive instructions. Native skill commands, active-worker recovery, process identity conflicts, and cross-host behavior remain untested. It does not automatically commit, terminate workers, restart sessions, or treat historical approvals as current permission. Plan, checkpoint, and raw evidence remain separate artifacts.

The Bug Fix and Reflect references summarize useful methods from Matt Pocock's diagnosing-bugs and retro skills. Small local comparisons confirmed reference access, but showed no correctness gain. They do not require the original skills to be installed.

## Execute an authorized plan

Execute Plan uses this default sequence for each complete work unit: implement, verify behavior, fresh nonauthor Review, resolve blockers and recheck, update progress, then scoped local commit. Only then does the next unit start. Coupled caller/test changes form one unit, not separate reviews for every checkbox. The final goal-level check still verifies the combined result. Only reviewed unit paths/hunks enter local commits; unrelated staged edits stay out, and normal hooks must pass. Hooks that change staged product bytes must stop the commit attempt, allowing affected verification and Review before a normal retry. If this behavior cannot be established, pause before commit; never bypass or silently rewrite hooks. No automatic amend or history rewrite occurs. Record the resulting SHA after the commit without an endless metadata-only commit cycle. Handoff remains optional for long work and session transfers.

The [execution cases](evaluations/execute-plan/cases.md) define the broader scope. Initial local Pi sessions exercised a JSON-output change and a failed prerequisite. Conflicting fixture wording prevented the first session's second unit; the original partial result remains recorded. One separately authorized rerun with clarified permissions completed A, verified it, executed dependent B, and checked the combined result. User notes and the plan remained unchanged. The blocked case preserved dependent artifacts and reported the environment gap. Delegation, native commands, comparative benefit, and cross-host behavior remain unverified.

An execution request includes one fresh nonauthor review and necessary affected-scope re-reviews per atomic unit, without a default call cap. Record explicit limits and call outcomes at preflight and during execution. Stop repeated review disputes without new evidence; do not reset the dispute by changing reviewers. The plan alone grants no execution or calls. Missing permission or capability pauses product edits unless the user explicitly waives the affected gate. An exhausted explicit limit leaves review pending: no commit and no next unit. Self-review under an explicit waiver is not independent approval. Later edits that invalidate earlier review require affected-scope checks and review. A final whole-plan review is additional only when required or when combined changes escape existing coverage, not an automatic extra call.

Short request using the default review workflow:

```text
/skill:gstack-execute-plan docs/plans/feature.md
Execute all units. Use the default review workflow. Do not push.
```

The per-unit review-before-commit order is a new instruction contract. Earlier smoke covered behavior checks, sequential units, and final-review pending states; it does not validate the new order or its hook/re-review branches.

Research's [cases](evaluations/research/cases.md) cover pinned versions, source conflicts, missing answers, and requests that need no note. They have not run.

Review's [cases](evaluations/review/cases.md) cover requirement coverage, actual repros, static security evidence, unrelated noise, incomplete ranges, and changed-head follow-up. Three local Pi sessions reproduced an injected retry defect without edits, kept Execute Plan acceptance incomplete without reviewer-call permission, and independently reviewed the resulting CLI artifact with no findings. The reviewer reran both CLI modes and preserved files. Executor-side acceptance closure after receiving that report, static-only findings, correction/re-review loops, native commands, and cross-host behavior remain untested. Earlier Execute Plan smoke predates this final-review gate.

Keep workflow policy separate from host capabilities. The main session writes by default. A host-local instruction can prefer a tool such as crew for authorized independent work. Its tool schema owns invocation syntax and lifecycle; gstack owns task scope, evidence, and completion. Do not copy tool API details or machine paths into the portable skill.

Example host-local policy, not a grant for extra calls:

```text
For authorized independent delegation, prefer the available crew tool.
Follow its schema and local instructions. Give code writers separate worktrees.
Wait for terminal notification, collect each result, and inspect artifacts before verification.
If delegation is unavailable, execute suitable work sequentially within the current scope.
```

A standing multi-project coordinator is a separate future need. Execute Plan does not create an orchestrator agent or require one merely because a plan has several units.

## Improve skills through real work

1. Use a workflow in your work project.
2. Invoke Reflect after a correction, failure, or useful result.
3. Review the evidence and exact proposed changes.
4. Approve selected changes in the canonical skill checkout.
5. Run local checks; use Eval when a behavior comparison merits extra model calls.

Reflect can use the visible conversation when the host does not expose its current transcript. It must disclose evidence gaps. Keep private project details in project-local guidance rather than global skills.

For approved substantive skill edits, Reflect hands the proposal to Create Skill when the host permits it. Create Skill handles authoring and local checks, then prepares an Eval comparison when warranted. Approved scope, host permission, and an existing run budget let the workflow continue without a duplicate approval request. Small wording corrections remain direct.

## Write instructions for agents

Use the [writing rules](skills/gstack-create-skill/references/writing.md) when you write agent instructions. They prefer a check to another sentence when a check can enforce the rule.

Use the short path for edits to agent instruction files that are not skills, such as rule changes in `AGENTS.md` or `CLAUDE.md`. Prepare an Eval for these edits only on request. For a skill, use the short path for small wording edits. Use the full five steps for a new skill or a substantive change to a skill's behavior. Prepare an Eval handoff for substantive changes to a skill's behavior. Both paths keep the same authorization, review, and commit gates.

The [original authoring survey](docs/skill-authoring-survey.md) compares Cursor, Matt Pocock, Anthropic, and OpenAI guidance. Cursor's installed built-in source was unavailable. The creator is an original synthesis, not a recovered vendor implementation. Its [cases](evaluations/create-skill/cases.md) define initial static walkthroughs. A later local ten-candidate screening plus one blind judge was inconclusive: no correctness improvement was established, and measurement defects limit the comparison. Private records remain under ignored `reports/`.

## Repository layout

```text
skills/
  gstack-eval/
    SKILL.md
    agents/openai.yaml
    references/
      protocol.md
      report-template.md
  gstack-verify-result/
    SKILL.md
    agents/openai.yaml
  gstack-bug-fix/
    SKILL.md
    agents/openai.yaml
  gstack-reflect/
    SKILL.md
    agents/openai.yaml
    references/proposal-template.md
  gstack-create-skill/
    SKILL.md
    agents/openai.yaml
    references/
      authoring-checks.md
      writing.md
  gstack-plan/
    SKILL.md
    agents/openai.yaml
    references/prototype.md
  gstack-arena/
    SKILL.md
    agents/openai.yaml
    references/run-record.md
  gstack-handoff/
    SKILL.md
    agents/openai.yaml
    references/checkpoint-template.md
  gstack-prototype/
    SKILL.md
    agents/openai.yaml
    references/interactive.md
  gstack-execute-plan/
    SKILL.md
    agents/openai.yaml
  gstack-review/
    SKILL.md
    agents/openai.yaml
  gstack-research/
    SKILL.md
    agents/openai.yaml
docs/
  skill-authoring-survey.md
evaluations/create-skill/
  cases.md
evaluations/plan/
  cases.md
evaluations/research/
  cases.md
evaluations/arena/
  cases.md
evaluations/handoff/
  cases.md
evaluations/prototype/
  cases.md
evaluations/execute-plan/
  cases.md
evaluations/review/
  cases.md
evaluations/verify-result/
  plan.md
  checks.py
  calibrate.py
  fixtures/
```

Keep private run records outside version control. The repository ignores `reports/` and `.pi/`.

The [verify-result comparison plan](evaluations/verify-result/plan.md) uses local cases rather than ongoing product work. The [pilot summary](evaluations/verify-result/pilot-summary.md) records the observed limits. Manual installation supports further trials, not a claim of proven benefit. Exclude the proposed skill from baseline runs, even after installation.

The [Bug Fix comparison plan](evaluations/bug-fix/plan.md) adds a calibrated lost-response/retry case. Run `python3 evaluations/bug-fix/calibrate.py` to check the fixture. A later local comparison on one model found no regression for Bug Fix, Execute Plan, Plan, Review, Prototype, Research, or Create Skill. Four runs per case on synthetic projects do not prove a general improvement.

## Repository checks

Run the tracked structural tests from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Prerequisites: Python 3.10 or later, Ruby with its standard-library YAML/JSON support, and a POSIX `sh`. No extra Python packages are required. Missing prerequisites fail the suite rather than silently skip checks.

The suite validates collection metadata, declared invocation policies, literal local references, plain dashes, and the README installer under temporary HOME directories. Negative fixtures cover malformed metadata, automatic targets outside the collection, missing references, and installation conflicts. No real personal skill directory is modified.

Reference checks support inline Markdown links in all checked files and literal code-span `.md` or `/LICENSE` paths in skill Markdown files, including references. Paths resolve relative to the containing file. They do not validate anchors, external URLs, reference-style Markdown, arbitrary command paths, or installed single-skill packaging. Policy checks validate declarations, not host runtime enforcement.

These tests do not establish workflow order, authorization, evidence truth, review independence, or behavioral benefit. No CI job runs them automatically yet. These checks do not justify removal of runtime or security guardrails.

## Scope

This repository contains instructions, not an execution harness. It does not configure authentication, bypass permissions, or provide an automatic model-routing layer.

Host support covers portable skill discovery and a capability-based execution protocol. It does not imply identical tool APIs or successful end-to-end runs on every host.

The first version passed structural checks and explicit skill-load smoke checks on Claude Code `2.1.251`, Codex CLI `0.161.0`, and pi `1.5.0`. Each host returned the five phases and a sentence from the bundled protocol. Codex and pi execution logs also recorded file reads. The Claude run returned only its final result, so its file-read trace remains unverified.

Those smoke checks preceded the manual-only settings. They do not establish the current command behavior on every host. Five controlled A/B pilots used Connexmatrix through pi; no cross-host behavior comparison, holdouts, or blinded judge ran. The official host documentation confirms the locations and commands above.

## Attribution

The Eval skill adapts [pstack's Eval playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/eval.md) and [Arena skill](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md) by Lauren Tan.

Verify Result adapts pstack's [Prove It Works principle](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md), [Test Behavior, Not Implementation](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md), and [TDD](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md).

Bug Fix adapts pstack's [Bug fix playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/bug-fix.md). Reflect adapts its [Reflect skill](https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md) and its reviewer references.

Plan adapts pstack's [design guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/04-design.md), [Architect skill](https://github.com/cursor/plugins/blob/main/pstack/skills/architect/SKILL.md), [Multi-phase plan](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md), and [Prototype playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md). It removes automatic implementation, mandatory multi-model design, and fixed verification lanes.

Arena adapts pstack's [Arena skill](https://github.com/cursor/plugins/blob/main/pstack/skills/arena/SKILL.md). Handoff adapts its [Pause safely](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/pause-safely.md) and [Session pickup](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/session-pickup.md) playbooks. They retain evidence-based selection and state recovery without fixed models or automatic lifecycle actions.

Standalone Prototype also adapts pstack's [Prototype playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/prototype.md). It owns the full experiment method, while Plan retains a small planning-specific adapter. Neither automatically promotes scratch code to production.

Execute Plan adapts pstack's [Feature playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/feature.md), [verifiable-unit principle](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-sequence-verifiable-units/SKILL.md), and [Figure it out](https://github.com/cursor/plugins/blob/main/pstack/skills/figure-it-out/SKILL.md). It removes mandatory delegation and automatic push/PR actions. Scoped local commits default to enabled unless prohibited. The earlier runtime smoke explicitly prohibited commits; the new default-commit branch remains untested.

Review adapts pstack's [Interrogate](https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md) and [Blast Radius](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md). Its comment rubric adapts [Comment Sicko](https://github.com/cursor/plugins/blob/main/pstack/agents/comment-sicko.md) and [No comments](https://github.com/cursor/plugins/blob/main/pstack/skills/no-comments/SKILL.md). Review keeps source-supported findings when runtime execution is unavailable and leaves corrections to the caller.

Create Skill's writing rules adapt Matt Pocock's [writing-for-agents](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/writing-for-agents/SKILL.md) and pstack's [no-prose](https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md), [Encode Lessons in Structure](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md), and [authoring playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md). These rules do not require the source skills.

The [MIT license](LICENSE) retains the upstream copyright and permission notice. Include it when you redistribute copies or substantial portions of the skills.

The refactor and interface-change rules in Plan adapt pstack's [Refactoring playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/refactoring.md) and Matt Pocock's [skills](https://github.com/mattpocock/skills) `codebase-design` and `to-tickets`. Review's requirement coverage adapts his `code-review`, Research adapts his `research`, the interactive Prototype methods adapt his `prototype`, and the test-first loop adapts his `tdd`. The original skills do not need to be installed.
