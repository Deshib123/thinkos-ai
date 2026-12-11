---
name: code-review
description: Review supplied code or a diff for defects, maintainability and test gaps.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Code Review

## When to use
Use for diffs, pull requests or implementation review.

## Inputs needed
Code or diff, intended behavior, language/runtime and relevant tests.

## Steps
1. Read acceptance criteria and existing behavior.
2. Trace changed data and control flow.
3. Rank defects by impact and likelihood.
4. Separate bugs, risks and style suggestions.
5. Cite exact files or line areas.
6. Recommend a minimal fix and regression test.

## Output format
- Verdict.
- Findings with severity, location, defect and fix.
- Residual or untested risks.
- Verification status.

## Quality checks
- Review only supplied or authorized code.
- Do not claim tests passed unless executed.
- Do not treat style preference as a defect.
