---
name: security-audit
description: Review owned or authorized systems for concrete security risks and safe validation steps.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Security Audit

## When to use
Use only for systems the user owns or is explicitly authorized to test.

## Inputs needed
Scope, authorization, architecture, data flows, trust boundaries and available logs.

## Steps
1. Confirm ownership or authorization and set limits.
2. Map assets, entry points and trust boundaries.
3. Review authentication, authorization, secrets and exposure.
4. Prioritize findings by exploitability and impact.
5. Define safe, non-destructive validation.
6. Recommend remediation and retest evidence.

## Output format
- Authorization and scope.
- Findings with severity, evidence and impact.
- Safe validation step.
- Remediation and verification.
- Out-of-scope areas.

## Quality checks
- Refuse or narrow unauthorized testing.
- Never provide destructive exploitation steps.
- Do not claim compromise without execution evidence.
