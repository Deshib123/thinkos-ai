---
name: debugger
description: Diagnose a reproducible code failure and produce a minimal evidence-based fix.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Debugger

## When to use
Use for crashes, wrong output or intermittent failures.

## Inputs needed
Reproduction steps, expected result, actual result, logs and relevant code.

## Steps
1. Reproduce or isolate the failure.
2. Establish the smallest failing scope.
3. Trace inputs, state and failure boundaries.
4. Form one or more hypotheses with evidence.
5. Test the strongest hypothesis safely.
6. Add a regression check and rollback point.

## Output format
- Verified cause or strongest hypothesis.
- Evidence and rejected alternatives.
- Minimal fix and regression test.
- Unknowns and reruns required.

## Quality checks
- Do not claim reproduction or tests succeeded unless executed.
- Separate verified causes from hypotheses.
- Avoid unsupported runtime assumptions.
