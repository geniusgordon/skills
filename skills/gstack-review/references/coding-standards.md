# Coding standards

## 1. Use

Use these defaults for owned application-code hunks, not every comment in a touched file.
Follow the target repository's contracts, documented rules, and conventions first.
Use the applicable contract for documentation and fixtures.
Do not apply these defaults to throwaway prototypes.
In Plan, use these rules to design and schedule the change.
During implementation, apply them only within the authorized change.
No rule here expands authorization. Report observations outside that scope instead of editing.

## 2. Before you write

Read the current source and its callers before edits.
Reuse existing code, tools, the standard library, and installed dependencies.
Decide the data shape and the single owner of each state first.
Prefer a data structure that prevents invalid states to flags in several places.
Keep simple local code simple.

## 3. Change size

Make the smallest complete change that meets the goal and preserves nearby contracts.
Keep coupled changes to callers, tests, fixtures, configuration, and exports in the same unit.
Do not add unrequested options, layers, or hardening. Do not add unrelated abstractions.

## 4. Modules and interfaces

Give each module a clear responsibility and expose only what callers need.
Apply the deletion test to each module that the change adds or that the authorized scope covers. Imagine that it is gone.
Remove it if the complexity disappears. Keep it if the complexity returns in several callers.
Add a replaceable interface only when at least two real implementations need it.
Count a test substitute for an external system as one implementation.
Validate external data where it enters. Trust typed data inside.
Keep the error handling that callers use.

## 5. Refactors and interface changes

For a refactor, pin current behavior with a test, a snapshot, or an old-versus-new comparison.
A type check or lint is not a pin.
Then remove dead code. Change the structure in small steps. Keep the pin passing at each step.
Put behavior changes in separate units from refactors.

For an interface change, migrate all callers and delete the old interface in one unit by default.
Use expand-contract if external callers or change size prevent a single unit.
Add the new form first. Migrate callers in batches that each pass checks. Then delete the old form in its own unit.
Require evidence that no supported caller remains before deletion. Require authorization if external callers exist.
If the gate cannot clear yet, the plan can deliver the compatible stage. In that case, name the remaining deletion, its owner, and its condition.

## 6. Comments and cleanup

Preserve unrelated and user-owned work.
Remove comments that repeat code, obvious section banners, and commented-out code.
Remove proven-dead paths that the change introduced.
Prefer a clear name, type, or structure to a comment that explains surprising code the team controls.
Simplify only if the current change becomes clearer and preserves behavior.
Keep legal or license text, public interface contracts, and verified external constraints.
Keep issue or RFC references that explain constraints the code cannot express.
Keep required tool directives with a checked purpose.
Inspect the exact rule and the code it covers for correctness or safety suppressions. Do not remove or accept a suppression blindly.
Treat `do not remove` as a claim. Trace the relevant path.
Preserve potentially consequential constraints if intent or ownership is unresolved. Report the missing evidence.
Replace the explanation only if the replacement is warranted and authorized. Encode the replacement with a type, check, or test. Verify it before you remove the explanation.
