---
name: fact-check
description: Verify material claims, sources, dates and uncertainty for a supplied subject.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Fact Check

## When to use
Use when a claim, statistic or source affects a recommendation.

## Inputs needed
Exact claims, location, date range and available sources.

## Steps
1. Split the statement into independently checkable claims.
2. Identify the authoritative source type.
3. Check publication date and geographic scope.
4. Compare primary and independent evidence.
5. Classify result and confidence separately.
6. State what remains unverified.

## Output format
- Claim-by-claim verdict.
- Source, date and evidence status.
- Contradictions or uncertainty.
- What would change the verdict.

## Quality checks
- Never invent sources or retrieval results.
- Label web-search or execution gaps as unverified.
- Do not confuse popularity with accuracy.
