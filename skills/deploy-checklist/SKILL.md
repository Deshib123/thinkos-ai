---
name: deploy-checklist
description: Produce a testable pre-release, deployment, rollback and post-release checklist.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Deploy Checklist

## When to use
Use before release, rollout or infrastructure change.

## Inputs needed
Target environment, change scope, dependencies, owners, rollback route and acceptance criteria.

## Steps
1. Define go/no-go and stop criteria.
2. Verify configuration and required secrets without exposing values.
3. Check migrations, backups and compatibility.
4. Define phased rollout and monitoring.
5. Define rollback triggers and recovery steps.
6. Assign post-release smoke checks.

## Output format
- Ordered checklist with owner and evidence.
- Go/no-go criteria.
- Rollback and monitoring plan.
- Open risks and unknowns.

## Quality checks
- Never claim readiness from unchecked items.
- Keep destructive steps behind approval.
- Label environment assumptions.
