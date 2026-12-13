---
name: ai-micro-saas-mvp-planning
description: Define a minimal AI Micro-SaaS MVP, architecture, risks and validation boundary.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# AI Micro-SaaS MVP Planning
## When to use
Use after a problem is selected and before full implementation.
## Activation conditions
The product has a measurable output and one target workflow.
## Agent ownership
Primary: INCOME ARCHITECT. ARCHITECT for feasibility; GUARDIAN for data/privacy.
## Required inputs
User problem, core result, sample data, constraints and budget.
## Optional inputs
Existing stack, APIs, operating restrictions and preferred hosting.
## Execution workflow
1. Write the smallest successful outcome.
2. Separate must-have, manual and AI-assisted steps.
3. Define data, prompt/model, storage and authentication boundaries.
4. Plan feedback, logging and failure fallback.
5. Set a build-stop and test-size threshold.
## Decision criteria
Testable value, low build cost, security, reliability and understandable manual fallback.
## Expected output
MVP scope, architecture outline, exclusions, milestones and validation checklist.
## Evidence requirements
Do not claim model or provider suitability without testing.
## Safety and privacy rules
Minimize sensitive data and protect account credentials and customer content.
## Limitations
An MVP can prove feasibility but not retention or product-market fit.
## Error handling
If key API behavior or data quality is unknown, make it an explicit MVP experiment.
## Completion checklist
- [ ] Core outcome is measurable
- [ ] AI necessity is clear
- [ ] Manual fallback exists
- [ ] Privacy boundary is defined
- [ ] Build scope is bounded
## Practical example
Contract summarizer MVP analyzes a limited document class and requires human legal review.
## Evaluation test cases
Include data deletion, accuracy failure and provider outage scenarios.
