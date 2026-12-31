# Write instructions for agents

Use these rules for skills, AGENTS.md, CLAUDE.md, and other agent instructions.

## Enforce rules before you write them

Prefer enforcement to prose when a reliable check can enforce the rule. Read `../../gstack-verify-result/references/structural-checks.md` before you add or replace prose for such a rule. Never delete a safety, security, or permission rule until a tested check enforces the same limit.

## Put information where the agent needs it

- Keep only facts that most tasks need in always-loaded text. The agent gets that text on every turn.
- Keep the ordered steps in the main file. Split details into references by the cases that need them, not by line count.
- In each pointer, name the material and say when to read it. Verify that the pointer reaches the correct material.
- Use a result the agent can check to mark the end of each step. Name the blocker if the result is not possible.

## Keep one owner for each rule

- Edit the file or check that owns the rule. Use pointers where other files need it.
- Point to a command, configuration, or source file instead of restating facts that a quick lookup shows.
- Keep unwritten conventions, reasons that affect a choice, and pitfalls that a lookup cannot show.
- Remove a sentence that does not change an action or decision. Preserve safety, security, and permission rules as specified above.

## State what to do

- State the action and its result. Use a prohibition only for a hard limit.
- Use familiar words and one term for each meaning.
