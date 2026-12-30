# Interactive prototypes

Use these methods when the user must operate or compare the prototype before a decision. The scope, isolation, evidence, and cleanup rules in the main skill still apply.

## State or flow

Build one self-contained HTML file that opens without a server or install.

1. Put the question and a one-line explanation at the top.
2. Keep the state logic in one pure block with no page access. Use the simplest fit: a reducer, a state machine, or plain functions.
3. Show the full relevant state in readable labels, and mark what the last action changed.
4. Give each action a button in domain language, so that a person who does not read code can use it.
5. Add a few guided scenarios that start from a known state: the normal path, a difficult edge case, and an action that must be refused.

Keep data in memory. Run every scenario yourself before delivery. When a scenario shows a contradiction in the model, report it as a finding; do not hide it with a special case.

## Visual

Compare variants inside the real page when one exists, because an empty page hides density and layout problems.

1. Work in a separate git worktree. Keep the existing route, data loading, and access checks.
2. Build three variants by default, and no more than five. Make them differ in layout, information order, or main action. Color or copy changes alone do not count. Use the project's components and styles.
3. Select a variant with a `?variant=` URL parameter. Add a small switcher with previous, next, and the variant name. Enable both only in development.
4. Use synthetic or approved development data. Replace writes with stubs that show what they would do.
5. Operate each variant at the relevant screen sizes and capture a screenshot of each.

If no page can host the variants, use a clearly named throwaway route in the same worktree. If the project cannot run locally, use a standalone HTML file and state what it cannot show.

## Hand over the choice

Give the URL or file path, the variant names, how each one differs, and your recommendation. Then wait. The user can combine parts of several variants; build that combination only when it needs another look.

After the choice, record the selected direction, the reason, and the rejected variants in the experiment note. Keep any state logic worth reuse as a reference. Then remove the worktree and server that you own, unless the user wants to keep them. If the worktree holds work that the user has not agreed to discard, ask first.

The real build starts from the recorded decision under a later request. Do not merge prototype code.
