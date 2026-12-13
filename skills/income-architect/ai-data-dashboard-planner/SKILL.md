---
name: ai-data-dashboard-planner
description: Plan a dashboard that reconciles source data and presents decision-ready outputs.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# AI Data Dashboard Planner
## When to use
Use for sales, churn, inventory or operational dashboards.
## Activation conditions
The user has a decision, data source and access expectation.
## Agent ownership
Primary: INCOME ARCHITECT. ARCHITECT for data/pipeline; GUARDIAN for privacy.
## Required inputs
Decision, metrics, source systems and refresh cadence.
## Optional inputs
Existing BI tool and expected user roles.
## Execution workflow
1. Define the decision and metric definitions.
2. Inventory and reconcile source data.
3. Choose visualizations and drill-down levels.
4. Limit AI summaries to traceable evidence.
5. Test totals, permissions and refresh behavior.
## Decision criteria
Metric trust, operational usefulness and maintenance cost.
## Expected output
Dashboard spec, data lineage, mock output and validation plan.
## Evidence requirements
Show reconciliation tests and source freshness.
## Safety and privacy rules
Apply least-privilege access and avoid exposing personal data.
## Limitations
A dashboard may not explain causality or forecast future outcomes.
## Error handling
Block release when totals or identity data fail reconciliation.
## Completion checklist
- [ ] Decision is defined
- [ ] Metrics are specified
- [ ] Data lineage is known
- [ ] Tests exist
- [ ] AI summaries are traceable
## Practical example
Sales dashboard uses source reconciliation before natural-language commentary.
## Evaluation test cases
Reject inconsistent totals and untested AI narrative conclusions.
