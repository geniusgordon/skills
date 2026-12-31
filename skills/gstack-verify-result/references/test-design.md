# Test design

Use this reference to decide what belongs in a maintained test suite. Verify Result separately defines how to check the current artifact. Passing a retained test does not replace a required real-surface check.

1. Name the observable contract and the concrete regression the suite must catch. Inspect the closest existing cases. Reuse, extend, or consolidate them if they can catch the same regression without losing another protection. Different inputs, helpers, or test layers do not justify separate cases by themselves.
2. Add a case only when it protects an important behavior that the existing suite would miss. Use `structural-checks.md` to select and validate the lowest-cost reliable check. Keep a higher-layer case when it covers a distinct risk, such as CLI wiring or persistence across a real integration. Prefer focused inputs and reuse existing fixtures. Follow the project's test and CI rules.
3. Assert observable results at the relevant interface, such as return values, errors callers use, persisted state, or external effects. Ask two questions: would a concrete behavior break fail this test, and would an internal refactor that preserves behavior keep it passing? Rewrite or omit a case that fails either check. Do not infer distinct coverage from test count alone. Take each expected value from the requirement, a worked example, or a known-good literal. Do not compute it with the logic under test. Substitute only what the project does not control, such as external services, time, and randomness. Do not mock internal collaborators.
4. Before you weaken or remove an assertion, merge or delete cases, or move coverage to a different layer, map each distinct regression to the maintained check that will catch it. Keep the old check unless the retained or replacement check rejects that regression and accepts valid behavior. Verify the replacement in the same change. A one-off real-surface check can serve as delivery evidence, but it does not replace maintained regression protection. Keep it repeatable when practical. For a CI speed claim, measure the affected check or job under comparable conditions. Do not infer speed from test count or use speed alone to justify lost coverage.

## Test-first implementation

Test-first is a way to write code inside one work unit. It is not a separate workflow, and it does not replace the unit's real-surface check or review.

Use it when a cheap, reliable test can state the behavior before the code exists: a defect with a reachable regression check, or logic with clear inputs and results, such as calculations, permissions, parsing, and state transitions. Skip it for visual layout, configuration, plumbing, or a design that is still open. When the user or project requires test-first, follow that; if no practical test exists, report the reason.

1. Write one test for one behavior at the interface that callers use.
2. Run it. Confirm that it fails because the behavior is missing, not because of a setup error.
3. Write the smallest code that passes it, then run the affected tests.
4. Repeat with the next behavior. Do not write all tests first; each result informs the next test.
5. Clean up the structure while the tests pass, before the unit's final checks and review.

## Record the rationale

Keep the rationale in the existing review brief when a maintained case is added or protection moves: the regression, why the closest existing case is insufficient or where the protection moved, and why the chosen layer fits. No separate document is required.
