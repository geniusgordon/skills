# Test design

Use this reference to decide what belongs in a maintained test suite. Verify Result separately defines how to check the current artifact. Passing a retained test does not replace a required real-surface check.

1. Name the observable contract and the concrete regression the suite must catch. Inspect the closest existing cases. Reuse, extend, or consolidate them if they can catch the same regression without losing another protection. Different inputs, helpers, or test layers do not justify separate cases by themselves.
2. Add a case only when it protects an important behavior that the existing suite would miss. Choose the lowest-cost reliable layer that catches the actual failure. Keep a higher-layer case when it covers a distinct risk, such as CLI wiring or persistence across a real integration. Prefer focused inputs and reuse existing fixtures. Follow the project's test and CI rules.
3. Assert observable results at the relevant interface, such as return values, errors callers use, persisted state, or external effects. Ask two questions: would a concrete behavior break fail this test, and would an internal refactor that preserves behavior keep it passing? Rewrite or omit a case that fails either check. Do not infer distinct coverage from test count alone.
4. Before weakening or removing assertions, merging cases, or deleting cases, identify the remaining check for each distinct regression. Preserve unique protection or replace it in the same change. A one-off real-surface check can serve as delivery evidence without entering the maintained suite. Keep it repeatable when practical. When claiming a CI speedup, measure the affected check or job under comparable conditions. Do not infer speed from test count or use speed alone to justify lost coverage.

Keep the rationale in the existing review brief when a maintained case is added or protection moves: the regression, why the closest existing case is insufficient or where the protection moved, and why the chosen layer fits. No separate document is required.

## Origin

Adapted from Lauren Tan's MIT-licensed pstack [Test Behavior, Not Implementation](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) and [TDD](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md). The upstream notice appears in `../../../LICENSE`.
