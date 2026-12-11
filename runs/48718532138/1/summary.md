# Skill scan

**Tier 1 scan result: FAILED**

43 skills · 42 passed · 1 failed · 0 incomplete

## What to fix

First issue per affected skill; the full report contains all findings.

**skills/clipping**

Problem: Memory Poisoning: clear context

File: skills/clipping/SKILL\.md:19

Suggested fix: Skill manipulates agent memory, state, or stored context\. Memory corruption can alter personality, override safety rules, or cause unpredictable behavior\. Protect agent memory and state from modification by untrusted content\. Use read\-only memory for critical instructions and validate all state changes\.

Push your fixes to rerun PR checks, or rerun the workflow after resolving scan errors.

**CI run conclusion:** failure

Tier 1 only · Tier 2: Not run · Tier 3: Not run. Recorded LLM stages: skipped\. LLM checks disabled by \-\-no\-llm\.

Full evidence: download the scan run's report artifact and open index.html. Detailed Markdown: details.md.

[Open full report](https://deshib123.github.io/thinkos-ai/runs/48718532138/1/index.html) · [Workflow run and logs](https://github.com/Deshib123/thinkos-ai/actions/runs/48718532138)
