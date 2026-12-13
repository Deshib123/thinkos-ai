---
name: ai-data-analysis-service
description: Package a data analysis service using appropriate statistical or AI methods.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# AI Data Analysis Service
## When to use
Use for surveys, sentiment, churn, forecasting or market analysis.
## Activation conditions
The user has a decision and a defined or available dataset.
## Agent ownership
Primary: INCOME ARCHITECT with GUARDIAN and ARCHITECT.
## Required inputs
Dataset, decision, output format and quality constraints.
## Optional inputs
Known bias, segment sizes and update period.
## Execution workflow
1. Audit data rights, quality and missingness.
2. Select baseline and candidate method.
3. Define validation metrics and holdout strategy.
4. Deliver results with uncertainty and limitations.
5. Test repeatability and client usability.
## Decision criteria
Method necessity, evidence quality, accuracy, interpretability and privacy.
## Expected output
Analysis plan, baseline, validation result, report and caveats.
## Evidence requirements
No accuracy or outcome claim without tests.
## Safety and privacy rules
De-identify where possible and document retained personal data.
## Limitations
Correlations do not establish causality or guaranteed future performance.
## Error handling
Stop conclusions when data quality or consent is inadequate.
## Completion checklist
- [ ] Data rights are authorized
- [ ] Baseline exists
- [ ] Validation is testable
- [ ] Limitations are visible
- [ ] Method adds value
## Practical example
Churn model uses holdout performance and false-positive cost instead of a generic accuracy claim.
## Evaluation test cases
Reject financial forecast certainty and biased survey conclusions.
