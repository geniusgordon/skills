# Structural checks

Use this reference when a concrete defect can be prevented or detected by a repeatable check. It does not grant permission to change project rules or tools.

1. Name the invariant, one concrete violation, and a valid case the check must accept. Inspect existing constraints and their scope before you add another check.
2. Choose the lowest-cost reliable check that reaches the failure. Prefer a type or validation at the boundary for invalid states. Use an existing lint rule for a forbidden source pattern or dependency. Use a test for observable behavior. Use a supported metadata setting when the host can enforce the rule. Use a parser or script for file structure or cross-file consistency that existing tools cannot check. Match text only when the text itself is part of the contract. Do not pin implementation details that a valid refactor can change.
3. Run the check on a known violation and valid input. Use disposable fixtures or a safe local mutation. Confirm the violation fails for the intended reason and the valid input passes. When the contract permits a different valid form, check that form too if the check might reject it. Record the inputs, commands, and results. If either check is blocked, name the gap. Do not claim enforcement or remove the guidance or protection that the unverified check would replace.
4. Put the check and project-specific details with the project that owns the invariant. If the request does not authorize the change, propose it and state what it would catch. Keep human judgment in guidance when no reliable check can make the decision. For a maintained test or a transfer of test protection, apply `test-design.md`.

Example: a project forbids imports across a package boundary. Configure its existing linter to reject a known forbidden import and accept an import through the public package entry. A source-text search for one spelling does not enforce the boundary if another supported spelling can cross it.
