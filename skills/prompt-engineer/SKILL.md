---
name: prompt-engineer
description: Improve prompts and agent briefs for clarity, control, evidence and testability.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Prompt Engineer

## When to use
Use for prompts, system instructions, skill briefs or agent contracts.

## Inputs needed
Current text, target model or platform, task, constraints and desired output.

## Steps
1. Identify objective and failure cases.
2. Remove conflicting or irrelevant instructions.
3. Define inputs, boundaries and required output.
4. Add evidence, uncertainty and safety rules.
5. Insert 2 to 5 minimal test cases.
6. Produce the revised prompt and test checklist.

## Output format
- Problem summary.
- Revised prompt.
- Added constraints.
- Test cases and success criteria.
- Remaining platform limitations.

## Quality checks
- Preserve the user's explicit voice and safety rules.
- Do not claim model-independent behavior.
- Test for contradictory or missing instructions.
