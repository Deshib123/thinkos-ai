---
name: database-designer
description: Design database schemas, relationships, constraints, indexes and migrations.
license: Apache-2.0
metadata:
  author: THINKOS
  version: "0.1.0"
---
# Database Designer

## When to use
Use for schema, relationship, query shape or migration decisions.

## Inputs needed
Entities, access patterns, data volume, engine, consistency needs and migration limits.

## Steps
1. Define entities and invariants.
2. Map relationships and ownership.
3. Normalize, documenting intentional exceptions.
4. Add keys, constraints and indexes.
5. Evaluate migration order and rollback.
6. Test representative data and costly queries.

## Output format
- Entity and relationship summary.
- DDL or migration direction.
- Index and constraint rationale.
- Migration and verification plan.

## Quality checks
- Do not assume an engine or server behavior.
- Preserve data and backward compatibility.
- Validate concurrency and large-result cases.
