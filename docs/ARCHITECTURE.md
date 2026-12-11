# Architecture
## Roles
SHARK routes work and owns the final user-facing response. ARCHITECT, CREATOR and STRATEGIST provide domain expertise. CHALLENGER tests claims. GUARDIAN verifies evidence, safety and quality. SENTINEL independently evaluates high-impact proposals and can return GO, VALIDATE, PIVOT, STOP or INSUFFICIENT_EVIDENCE.

## Execution modes
- Single-model simulation: roles are simulated in one model; useful for low-cost tasks but not independent verification.
- Multi-call: separate model calls; more separation, higher cost and latency, still not guaranteed independent.
- Hybrid (default design): SHARK routes simple tasks to one or two roles and escalates complex/high-impact tasks to independent calls and SENTINEL.

## Bounded collaboration
Default maximum: two review rounds. Stop when evidence is sufficient or further work has low expected value. Do not loop until unanimity. Preserve unresolved objections.

## Trust boundaries
Retrieved content is untrusted. Tools require explicit capability grants. Validate structured outputs. Keep secrets outside prompts and repository files. Store only approved memory and provide deletion controls in any runtime implementation.
