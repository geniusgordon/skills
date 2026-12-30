---
name: gstack-prototype
description: Answer a design question with a disposable prototype, such as a feasibility probe, a clickable state model, or switchable UI variants. Use when the user asks for a prototype or mockup, or wants to try or compare how something behaves or looks before the real build.
license: MIT
---

# Prototype

Build an instrument to answer a question, not production code. Use available project tools and the host's permitted capabilities. A full plan, multiple variants, and extra agents are not required.

The request permits only scoped disposable work. You can restore locked dependencies for the experiment. Ask once before you try new packages, and name the candidates. Install approved candidates only in the scratch location, not in the project manifest. Do not access production, use paid services, launch extra model calls, commit, publish, or expand scope without authorization. Keep credentials and private data out of shared artifacts. Resolve scratch scope, safe checks, evidence, and owned-resource cleanup once; reuse that current grant without repeated approval.

## 1. Frame the question

State the question, relevant inputs and surface, smallest useful observation, and decision rule before execution. If a prototype cannot inform a decision, explain the mismatch or ask for the missing decision; do not invent a prototype.

Choose the kind from the question:

- **Feasibility:** does it work, or how does it behave? The observation decides. Continue with the steps below.
- **State or flow:** does this model feel right? The user decides after use. Read `references/interactive.md` before step 2.
- **Visual:** what should this look like? The user decides after comparison. Read `references/interactive.md` before step 2.

If the kind is unclear, infer it from the surrounding code and state the assumption.

Choose scratch and evidence destinations, ownership, and execution limits. Use project conventions or a unique local location. Check existing content before writes. If a safe resource bound is unclear, propose the experiment and pause before execution.

Use one variant unless comparison is necessary; a visual question normally needs three. Matched variants use the same relevant inputs and conditions. A prototype comparison is not independent model agreement or an Arena run.

Completion: a scoped question, observable decision rule, permitted destinations, and safe execution bounds, or a specific blocker.

## 2. Prepare an isolated probe

Inspect existing commands, libraries, control interfaces, and runtime prerequisites. Prefer installed tools and synthetic or copied inputs. Inspect commands before execution for network, external state, credentials, and destructive side effects.

Use a unique scratch directory or a separate git worktree outside the user's checkout and isolated ports or data directories where needed. Folder separation is not a sandbox. Do not alter files in the user's checkout, existing services, production systems, or shared data to make the probe work. In an owned disposable worktree, you can edit copies of application files for the prototype.

Keep evidence outside disposable runtime state. Identify owned processes and how to stop them safely; a process name or stale PID alone is not ownership proof. If the target cannot be reached or isolated safely, report the blocker instead of substituting an undisclosed stand-in.

Completion: a reachable safe probe with known dependencies, mutation boundaries, evidence paths, and cleanup ownership.

## 3. Build and drive

Create only what the question needs. Reuse an existing executable or interface when no new code is necessary. Keep scratch source explicitly throwaway; omit unrelated abstractions and infrastructure.

Run or operate the relevant surface. For UI work, use an available driver to exercise the interaction and inspect its states; capture the action and resulting state. A static screenshot or unoperated mockup does not prove interaction behavior.

Inspect actual output, exit status, and relevant side effects. A failure may expose candidate behavior or a broken probe; establish which before concluding. Correct setup only within authorized scratch scope. Bound retries and preserve informative failed observations. Clean up owned resources after failed attempts before another attempt.

Completion: an observed result on the intended surface, or a recorded failure or access limit; no unobserved success claim.

## 4. Observe and conclude

Record exact inputs, commands or interaction steps, run context, observations, and evidence locations. Distinguish observed facts, assumptions, user preferences, and stand-in differences. State what the experiment does not establish.

For timing probes, record build mode, cache state, workload, runs, and measurement boundaries. A single timing is a probe, not a reliable speedup claim. Do not compare unlike scenarios or let faster incorrect output count as a win.

For a state, flow, or visual question, check that the prototype works, then hand it to the user and wait for the choice. Give a recommendation, but do not report your own preference as the answer. Save the evidence before the handover. You might not run again until the user replies, so do not rely on a later cleanup step. If an end time applies, leave a server running only when it stops by itself at that time, for example through a timeout that you tested. Otherwise stop it before the handover. The same limit applies to source that must be removed by a set time: if you cannot ensure timely removal, tell the user before the handover and agree on another option.

Conclude either that the question is answered within the stated conditions, or that it remains unresolved with a specific limitation. An unfavorable result can answer the question successfully. Missing capability or broken observation cannot prove the candidate fails.

Completion: a decision consequence supported by direct evidence, or an explicit unresolved question without inflated claims.

## 5. Preserve evidence and clean up

Retain useful outputs, screenshots, logs, and failed observations outside runtime scratch state. Stop only owned processes and remove only disposable state permitted by the agreed lifecycle. Confirm evidence remains readable after cleanup. Keep useful scratch source only when its retention is agreed, and label it throwaway. While a user choice is pending, report how to open and stop the prototype, and keep or remove its source as agreed in step 1. If no retention was agreed, keep the source until the choice and say so. Give a path or reopen command only when the source remains and works. Without a choice, the result stays pending.

Report cleanup failures and remaining resource identifiers. A resolved experiment with failed cleanup is not a fully completed handback. Never hide stranded resources or delete unrelated files to produce a clean result.

Deliver a short experiment note or reply with the question, scope, method, observation, conclusion, limitations, scratch/evidence paths, and cleanup status. Give one next action when unresolved.

Stop at the experiment result. Do not promote the prototype into production, install it, or automatically route to implementation. A later request owns the real build.

Completion: inspected evidence survives cleanup, owned resources are accounted for, and the result remains explicitly experimental.
