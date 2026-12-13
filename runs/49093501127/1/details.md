# SkillEvaluator evaluation report

**Tier 1 scan result: INCOMPLETE**

54 skills · 52 passed · 0 failed · 2 incomplete

Errors: 2 · Warnings: 1119

## Evaluation scope

Tier 1: executed for 54/54 skills with validator evidence; result INCOMPLETE\. Tier 2: Not run\. Tier 3: Not run\.

Recorded LLM stages: skipped\. LLM checks disabled by \-\-no\-llm\.

Static scanner outcomes do not establish behavioral usefulness. Not run tiers are not passes.

[Open full report](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html) · [Workflow run and logs](https://github.com/Deshib123/thinkos-ai/actions/runs/49093501127)

**CI run conclusion:** failure

**Commit:** 7840befd9e246f6831d28a5aeeeee2e842ec4cea

**Runtime image:** ghcr\.io/nvidia/skillevaluator\-tier1@​sha256:8dc128ce8c6b1159115ad11ff6144253ab538227ce4f904c54a00c4bce15dc13

## Needs attention

**skills/video\-editing / Security Scan (INCOMPLETE):** SkillSpector reported a binary exclusion for "motion\-captions/engine/fonts/CaveatBrush\-Regular\.ttf"\. SkillEvaluator only accepts verified passive PNGs for this exclusion; security scan did not complete

**skills/video\-editing/motion\-captions / Security Scan (INCOMPLETE):** MCP Least Privilege: Skill declares no tool scope \('permissions' or 'allowed\-tools'\) but code capabilities were detected: file\_read, file\_write, shell\.

Location: SKILL\.md:1

Suggested fix: Without declared permissions the skill's intent is opaque and cannot be validated\. Clarify the skill's intended tool scope and review how the host runtime enforces it; runtime permissions are unknown unless separately verified\. For Claude Code / Agent Skills SKILL\.md, 'allowed\-tools' records preapproved tools, not a permission ceiling; add a tool only when it is independently approved as necessary, not to silence this finding\. For MCP server manifests, use a 'permissions' list naming the required capabilities\.

## Skills and scores

| Skill | Tier 1 | Quality / 100 | Grade | Errors | Warnings |
| --- | --- | --- | --- | --- | --- |
| skills/action\-earn | PASS | 86.5 | B | 0 | 21 |
| skills/brand\-builder | PASS | 86.5 | B | 0 | 21 |
| skills/business\-financial\-modeling | PASS | 86 | B | 0 | 21 |
| skills/business\-opportunity\-discovery | PASS | 89 | B | 0 | 20 |
| skills/clipping | PASS | 89 | B | 0 | 20 |
| skills/code\-review | PASS | 89 | B | 0 | 20 |
| skills/content\-studio | PASS | 89 | B | 0 | 20 |
| skills/customer\-acquisition\-and\-marketing | PASS | 88.2 | B | 0 | 20 |
| skills/database\-designer | PASS | 89 | B | 0 | 20 |
| skills/debugger | PASS | 89 | B | 0 | 20 |
| skills/deploy\-checklist | PASS | 86.5 | B | 0 | 21 |
| skills/devils\-advocate | PASS | 89 | B | 0 | 20 |
| skills/direct\-response\-and\-infomercial\-marketing | PASS | 88.2 | B | 0 | 20 |
| skills/evidence\-based\-disagreement | PASS | 89 | B | 0 | 20 |
| skills/facebook\-creator\-monetization | PASS | 86 | B | 0 | 21 |
| skills/fact\-check | PASS | 89 | B | 0 | 20 |
| skills/humanizer | PASS | 86.5 | B | 0 | 21 |
| skills/influencer\-and\-creator\-marketing | PASS | 86 | B | 0 | 21 |
| skills/launch\-planner | PASS | 86.5 | B | 0 | 21 |
| skills/local\-business\-location\-validation | PASS | 86 | B | 0 | 21 |
| skills/market\-research | PASS | 86.5 | B | 0 | 21 |
| skills/market\-research\-and\-competitor\-analysis | PASS | 88.2 | B | 0 | 20 |
| skills/money\-planner | PASS | 89 | B | 0 | 20 |
| skills/online\-income\-guidance | PASS | 86 | B | 0 | 21 |
| skills/photo\-to\-cartoon\-and\-illustration | PASS | 88.2 | B | 0 | 20 |
| skills/prd\-planner | PASS | 86.5 | B | 0 | 21 |
| skills/professional\-creator\-portrait | PASS | 90.8 | A | 0 | 19 |
| skills/project\-planning\-and\-execution | PASS | 88.2 | B | 0 | 20 |
| skills/prompt\-engineer | PASS | 91.5 | A | 0 | 19 |
| skills/research\-and\-source\-verification | PASS | 88.2 | B | 0 | 20 |
| skills/security\-and\-privacy\-review | PASS | 90.8 | A | 0 | 19 |
| skills/security\-audit | PASS | 91.5 | A | 0 | 19 |
| skills/software\-architecture\-and\-debugging | PASS | 86 | B | 0 | 21 |
| skills/startup\-validation | PASS | 86 | B | 0 | 21 |
| skills/task\-manager | PASS | 86.5 | B | 0 | 21 |
| skills/think\-os | PASS | 91.5 | A | 0 | 17 |
| skills/ui\-ux\-and\-design\-system | PASS | 88.2 | B | 0 | 20 |
| skills/ui\-ux\-design | PASS | 86.5 | B | 0 | 21 |
| skills/universal\-step\-by\-step\-guidance | PASS | 91.5 | A | 0 | 19 |
| skills/video\-editing | INCOMPLETE | 89 | B | 1 | 47 |
| skills/video\-editing/cinematic\-color | PASS | 86.5 | B | 0 | 19 |
| skills/video\-editing/kinetic\-typography | PASS | 86.5 | B | 0 | 19 |
| skills/video\-editing/motion\-captions | INCOMPLETE | 74 | C | 1 | 38 |
| skills/video\-editing/motion\-graphics | PASS | 87.8 | B | 0 | 18 |
| skills/video\-editing/platform\-export | PASS | 83.8 | B | 0 | 19 |
| skills/video\-editing/quality\-review | PASS | 91.5 | A | 0 | 17 |
| skills/video\-editing/render\-output | PASS | 86.5 | B | 0 | 19 |
| skills/video\-editing/scene\-analysis | PASS | 86.5 | B | 0 | 19 |
| skills/video\-editing/sound\-design | PASS | 87.8 | B | 0 | 18 |
| skills/video\-editing/transcript\-preparation | PASS | 86.5 | B | 0 | 19 |
| skills/video\-editing/video\-director | PASS | 86.5 | B | 0 | 19 |
| skills/youtube\-channel\-launch\-and\-shorts | PASS | 88.5 | B | 0 | 20 |
| skills/youtube\-monetization\-and\-adsense | PASS | 88.5 | B | 0 | 20 |
| skills/youtube\-thumbnail\-and\-visual\-storytelling | PASS | 88.2 | B | 0 | 20 |

## skills/action\-earn

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-001) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-001/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-001/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/action\-earn/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'action\-earn'

**Evidence metadata:** \{"description\_length": 89\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/action\-earn/

**Evidence: naming\_convention:** Folder name 'action\-earn' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 11\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'action\-earn'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/action\-earn/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/action\-earn/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'action\-earn'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/action\-earn/

**Scanner message:** \[OK\] naming\_convention: Folder name 'action\-earn' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'action\-earn'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/action\-earn/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/action\-earn/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/action\-earn/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/action\-earn/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/brand\-builder

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-002) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-002/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-002/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/brand\-builder/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'brand\-builder'

**Evidence metadata:** \{"description\_length": 76\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/brand\-builder/

**Evidence: naming\_convention:** Folder name 'brand\-builder' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 13\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'brand\-builder'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'brand\-builder'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/brand\-builder/

**Scanner message:** \[OK\] naming\_convention: Folder name 'brand\-builder' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'brand\-builder'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/brand\-builder/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/brand\-builder/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/brand\-builder/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/brand\-builder/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/business\-financial\-modeling

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-003) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-003/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-003/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 80 | 0\.15 | 2 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 9 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/business\-financial\-modeling/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'business\-financial\-modeling'

**Evidence metadata:** \{"description\_length": 104\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/business\-financial\-modeling/

**Evidence: naming\_convention:** Folder name 'business\-financial\-modeling' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 27\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'business\-financial\-modeling'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'business\-financial\-modeling'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/business\-financial\-modeling/

**Scanner message:** \[OK\] naming\_convention: Folder name 'business\-financial\-modeling' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'business\-financial\-modeling'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(medium\):** Instructions lack clear action verbs

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Use imperative: 'Use run\_script with\.\.\.', 'Call activate\_skill\.\.\.'

**Finding metadata:** \{"deduction": 15, "dimension": "efficiency"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] Instructions lack clear action verbs in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/business\-financial\-modeling/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/business\-financial\-modeling/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/business\-opportunity\-discovery

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-004) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-004/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-004/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/business\-opportunity\-discovery/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'business\-opportunity\-discovery'

**Evidence metadata:** \{"description\_length": 138\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/business\-opportunity\-discovery/

**Evidence: naming\_convention:** Folder name 'business\-opportunity\-discovery' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 30\}

**Evidence: line\_count:** SKILL\.md within line limit \(75/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 75\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'business\-opportunity\-discovery'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'business\-opportunity\-discovery'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/business\-opportunity\-discovery/

**Scanner message:** \[OK\] naming\_convention: Folder name 'business\-opportunity\-discovery' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(75/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'business\-opportunity\-discovery'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/business\-opportunity\-discovery/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/clipping

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-005) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-005/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-005/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 95 | 0\.25 | 1 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/clipping/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'clipping'

**Evidence metadata:** \{"description\_length": 81\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/clipping/

**Evidence: naming\_convention:** Folder name 'clipping' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 8\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'clipping'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/clipping/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/clipping/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/clipping/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/clipping/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/clipping/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'clipping'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/clipping/

**Scanner message:** \[OK\] naming\_convention: Folder name 'clipping' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'clipping'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/clipping/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/clipping/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/clipping/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/clipping/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/clipping/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/clipping/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/clipping/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/code\-review

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-006) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-006/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-006/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 95 | 0\.25 | 1 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/code\-review/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'code\-review'

**Evidence metadata:** \{"description\_length": 74\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/code\-review/

**Evidence: naming\_convention:** Folder name 'code\-review' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 11\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'code\-review'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/code\-review/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/code\-review/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'code\-review'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/code\-review/

**Scanner message:** \[OK\] naming\_convention: Folder name 'code\-review' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'code\-review'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/code\-review/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/code\-review/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/code\-review/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/code\-review/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/content\-studio

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-007) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-007/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-007/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 95 | 0\.25 | 1 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/content\-studio/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'content\-studio'

**Evidence metadata:** \{"description\_length": 79\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/content\-studio/

**Evidence: naming\_convention:** Folder name 'content\-studio' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 14\}

**Evidence: line\_count:** SKILL\.md within line limit \(49/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 49\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'content\-studio'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/content\-studio/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/content\-studio/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'content\-studio'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/content\-studio/

**Scanner message:** \[OK\] naming\_convention: Folder name 'content\-studio' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(49/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'content\-studio'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/content\-studio/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/content\-studio/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/content\-studio/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/content\-studio/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/customer\-acquisition\-and\-marketing

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-008) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-008/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-008/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'customer\-acquisition\-and\-marketing'

**Evidence metadata:** \{"description\_length": 104\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/customer\-acquisition\-and\-marketing/

**Evidence: naming\_convention:** Folder name 'customer\-acquisition\-and\-marketing' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 34\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'customer\-acquisition\-and\-marketing'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'customer\-acquisition\-and\-marketing'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/customer\-acquisition\-and\-marketing/

**Scanner message:** \[OK\] naming\_convention: Folder name 'customer\-acquisition\-and\-marketing' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'customer\-acquisition\-and\-marketing'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 88\.2/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 88\.2, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 88\.2/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/customer\-acquisition\-and\-marketing/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/database\-designer

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-009) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-009/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-009/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/database\-designer/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'database\-designer'

**Evidence metadata:** \{"description\_length": 76\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/database\-designer/

**Evidence: naming\_convention:** Folder name 'database\-designer' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 17\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'database\-designer'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/database\-designer/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/database\-designer/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'database\-designer'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/database\-designer/

**Scanner message:** \[OK\] naming\_convention: Folder name 'database\-designer' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'database\-designer'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/database\-designer/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/database\-designer/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/database\-designer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/database\-designer/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/debugger

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-010) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-010/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-010/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/debugger/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'debugger'

**Evidence metadata:** \{"description\_length": 78\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/debugger/

**Evidence: naming\_convention:** Folder name 'debugger' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 8\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'debugger'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/debugger/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/debugger/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/debugger/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/debugger/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/debugger/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'debugger'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/debugger/

**Scanner message:** \[OK\] naming\_convention: Folder name 'debugger' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'debugger'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/debugger/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/debugger/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/debugger/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/debugger/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/debugger/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/debugger/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/debugger/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/deploy\-checklist

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-011) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-011/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-011/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/deploy\-checklist/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'deploy\-checklist'

**Evidence metadata:** \{"description\_length": 80\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/deploy\-checklist/

**Evidence: naming\_convention:** Folder name 'deploy\-checklist' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 16\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'deploy\-checklist'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'deploy\-checklist'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/deploy\-checklist/

**Scanner message:** \[OK\] naming\_convention: Folder name 'deploy\-checklist' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'deploy\-checklist'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/deploy\-checklist/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/deploy\-checklist/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/deploy\-checklist/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/devils\-advocate

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-012) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-012/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-012/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/devils\-advocate/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'devils\-advocate'

**Evidence metadata:** \{"description\_length": 83\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/devils\-advocate/

**Evidence: naming\_convention:** Folder name 'devils\-advocate' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 15\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'devils\-advocate'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'devils\-advocate'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/devils\-advocate/

**Scanner message:** \[OK\] naming\_convention: Folder name 'devils\-advocate' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'devils\-advocate'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/devils\-advocate/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/devils\-advocate/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/devils\-advocate/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/devils\-advocate/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/direct\-response\-and\-infomercial\-marketing

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-013) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-013/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-013/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'direct\-response\-and\-infomercial\-marketing'

**Evidence metadata:** \{"description\_length": 128\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/direct\-response\-and\-infomercial\-marketing/

**Evidence: naming\_convention:** Folder name 'direct\-response\-and\-infomercial\-marketing' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 41\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'direct\-response\-and\-infomercial\-marketing'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'direct\-response\-and\-infomercial\-marketing'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/direct\-response\-and\-infomercial\-marketing/

**Scanner message:** \[OK\] naming\_convention: Folder name 'direct\-response\-and\-infomercial\-marketing' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'direct\-response\-and\-infomercial\-marketing'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 88\.2/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 88\.2, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 88\.2/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/direct\-response\-and\-infomercial\-marketing/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/evidence\-based\-disagreement

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-014) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-014/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-014/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/evidence\-based\-disagreement/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'evidence\-based\-disagreement'

**Evidence metadata:** \{"description\_length": 119\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/evidence\-based\-disagreement/

**Evidence: naming\_convention:** Folder name 'evidence\-based\-disagreement' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 27\}

**Evidence: line\_count:** SKILL\.md within line limit \(71/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 71\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'evidence\-based\-disagreement'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'evidence\-based\-disagreement'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/evidence\-based\-disagreement/

**Scanner message:** \[OK\] naming\_convention: Folder name 'evidence\-based\-disagreement' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(71/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'evidence\-based\-disagreement'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/evidence\-based\-disagreement/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/facebook\-creator\-monetization

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-015) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-015/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-015/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 80 | 0\.15 | 2 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 9 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/facebook\-creator\-monetization/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'facebook\-creator\-monetization'

**Evidence metadata:** \{"description\_length": 113\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/facebook\-creator\-monetization/

**Evidence: naming\_convention:** Folder name 'facebook\-creator\-monetization' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 29\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'facebook\-creator\-monetization'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'facebook\-creator\-monetization'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/facebook\-creator\-monetization/

**Scanner message:** \[OK\] naming\_convention: Folder name 'facebook\-creator\-monetization' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'facebook\-creator\-monetization'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(medium\):** Instructions lack clear action verbs

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Use imperative: 'Use run\_script with\.\.\.', 'Call activate\_skill\.\.\.'

**Finding metadata:** \{"deduction": 15, "dimension": "efficiency"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] Instructions lack clear action verbs in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/facebook\-creator\-monetization/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/fact\-check

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-016) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-016/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-016/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 95 | 0\.25 | 1 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/fact\-check/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'fact\-check'

**Evidence metadata:** \{"description\_length": 78\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/fact\-check/

**Evidence: naming\_convention:** Folder name 'fact\-check' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 10\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'fact\-check'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/fact\-check/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/fact\-check/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'fact\-check'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/fact\-check/

**Scanner message:** \[OK\] naming\_convention: Folder name 'fact\-check' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'fact\-check'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/fact\-check/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/fact\-check/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/fact\-check/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/fact\-check/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/humanizer

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-017) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-017/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-017/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/humanizer/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'humanizer'

**Evidence metadata:** \{"description\_length": 100\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/humanizer/

**Evidence: naming\_convention:** Folder name 'humanizer' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 9\}

**Evidence: line\_count:** SKILL\.md within line limit \(33/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 33\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'humanizer'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/humanizer/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/humanizer/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'humanizer'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/humanizer/

**Scanner message:** \[OK\] naming\_convention: Folder name 'humanizer' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(33/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'humanizer'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/humanizer/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/humanizer/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/humanizer/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/humanizer/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/influencer\-and\-creator\-marketing

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-018) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-018/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-018/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 80 | 0\.15 | 2 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 9 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'influencer\-and\-creator\-marketing'

**Evidence metadata:** \{"description\_length": 113\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/influencer\-and\-creator\-marketing/

**Evidence: naming\_convention:** Folder name 'influencer\-and\-creator\-marketing' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 32\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'influencer\-and\-creator\-marketing'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'influencer\-and\-creator\-marketing'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/influencer\-and\-creator\-marketing/

**Scanner message:** \[OK\] naming\_convention: Folder name 'influencer\-and\-creator\-marketing' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'influencer\-and\-creator\-marketing'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(medium\):** Instructions lack clear action verbs

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Use imperative: 'Use run\_script with\.\.\.', 'Call activate\_skill\.\.\.'

**Finding metadata:** \{"deduction": 15, "dimension": "efficiency"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] Instructions lack clear action verbs in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/influencer\-and\-creator\-marketing/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/launch\-planner

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-019) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-019/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-019/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/launch\-planner/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'launch\-planner'

**Evidence metadata:** \{"description\_length": 83\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/launch\-planner/

**Evidence: naming\_convention:** Folder name 'launch\-planner' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 14\}

**Evidence: line\_count:** SKILL\.md within line limit \(34/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 34\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'launch\-planner'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'launch\-planner'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/launch\-planner/

**Scanner message:** \[OK\] naming\_convention: Folder name 'launch\-planner' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(34/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'launch\-planner'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/launch\-planner/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/launch\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/launch\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/launch\-planner/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/local\-business\-location\-validation

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-020) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-020/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-020/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 80 | 0\.15 | 2 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 9 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/local\-business\-location\-validation/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'local\-business\-location\-validation'

**Evidence metadata:** \{"description\_length": 124\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/local\-business\-location\-validation/

**Evidence: naming\_convention:** Folder name 'local\-business\-location\-validation' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 34\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'local\-business\-location\-validation'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'local\-business\-location\-validation'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/local\-business\-location\-validation/

**Scanner message:** \[OK\] naming\_convention: Folder name 'local\-business\-location\-validation' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'local\-business\-location\-validation'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(medium\):** Instructions lack clear action verbs

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Use imperative: 'Use run\_script with\.\.\.', 'Call activate\_skill\.\.\.'

**Finding metadata:** \{"deduction": 15, "dimension": "efficiency"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] Instructions lack clear action verbs in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/local\-business\-location\-validation/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/market\-research

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-021) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-021/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-021/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/market\-research/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'market\-research'

**Evidence metadata:** \{"description\_length": 76\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/market\-research/

**Evidence: naming\_convention:** Folder name 'market\-research' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 15\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'market\-research'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/market\-research/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/market\-research/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'market\-research'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/market\-research/

**Scanner message:** \[OK\] naming\_convention: Folder name 'market\-research' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'market\-research'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/market\-research/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/market\-research/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/market\-research/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/market\-research/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/market\-research\-and\-competitor\-analysis

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-022) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-022/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-022/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'market\-research\-and\-competitor\-analysis'

**Evidence metadata:** \{"description\_length": 130\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/market\-research\-and\-competitor\-analysis/

**Evidence: naming\_convention:** Folder name 'market\-research\-and\-competitor\-analysis' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 39\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'market\-research\-and\-competitor\-analysis'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'market\-research\-and\-competitor\-analysis'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/market\-research\-and\-competitor\-analysis/

**Scanner message:** \[OK\] naming\_convention: Folder name 'market\-research\-and\-competitor\-analysis' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'market\-research\-and\-competitor\-analysis'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 88\.2/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 88\.2, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 88\.2/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/market\-research\-and\-competitor\-analysis/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/money\-planner

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-023) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-023/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-023/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/money\-planner/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'money\-planner'

**Evidence metadata:** \{"description\_length": 88\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/money\-planner/

**Evidence: naming\_convention:** Folder name 'money\-planner' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 13\}

**Evidence: line\_count:** SKILL\.md within line limit \(35/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 35\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'money\-planner'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/money\-planner/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/money\-planner/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'money\-planner'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/money\-planner/

**Scanner message:** \[OK\] naming\_convention: Folder name 'money\-planner' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(35/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'money\-planner'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 89\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 89\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/money\-planner/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 89\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/money\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/money\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/money\-planner/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/online\-income\-guidance

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-024) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-024/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-024/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 80 | 0\.15 | 2 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 9 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/online\-income\-guidance/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'online\-income\-guidance'

**Evidence metadata:** \{"description\_length": 119\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/online\-income\-guidance/

**Evidence: naming\_convention:** Folder name 'online\-income\-guidance' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 22\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'online\-income\-guidance'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'online\-income\-guidance'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/online\-income\-guidance/

**Scanner message:** \[OK\] naming\_convention: Folder name 'online\-income\-guidance' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'online\-income\-guidance'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.0/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.0, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(medium\):** Instructions lack clear action verbs

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Use imperative: 'Use run\_script with\.\.\.', 'Call activate\_skill\.\.\.'

**Finding metadata:** \{"deduction": 15, "dimension": "efficiency"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] Instructions lack clear action verbs in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/online\-income\-guidance/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.0/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/online\-income\-guidance/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/online\-income\-guidance/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/photo\-to\-cartoon\-and\-illustration

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-025) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-025/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-025/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'photo\-to\-cartoon\-and\-illustration'

**Evidence metadata:** \{"description\_length": 132\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/photo\-to\-cartoon\-and\-illustration/

**Evidence: naming\_convention:** Folder name 'photo\-to\-cartoon\-and\-illustration' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 33\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'photo\-to\-cartoon\-and\-illustration'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'photo\-to\-cartoon\-and\-illustration'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/photo\-to\-cartoon\-and\-illustration/

**Scanner message:** \[OK\] naming\_convention: Folder name 'photo\-to\-cartoon\-and\-illustration' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'photo\-to\-cartoon\-and\-illustration'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 88\.2/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 88\.2, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 88\.2/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/photo\-to\-cartoon\-and\-illustration/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/prd\-planner

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-026) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-026/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-026/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 75 | 0\.25 | 4 |
| efficiency | 100 | 0\.15 | 0 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 8 | 0 | 5 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/prd\-planner/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'prd\-planner'

**Evidence metadata:** \{"description\_length": 75\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/prd\-planner/

**Evidence: naming\_convention:** Folder name 'prd\-planner' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 11\}

**Evidence: line\_count:** SKILL\.md within line limit \(45/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 45\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'prd\-planner'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Instructions'

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Instructions' or '\#\# Usage' section\. Per agentskills\.io the body format is unrestricted, so this is a convention nudge — it also gives the quality scorer a stable anchor for instruction\-quality heuristics\.

**Finding metadata:** \{"missing\_section": "\#\# Instructions"\}

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Instructions' in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'prd\-planner'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/prd\-planner/

**Scanner message:** \[OK\] naming\_convention: Folder name 'prd\-planner' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(45/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'prd\-planner'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 86\.5/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 86\.5, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No mention of error handling or validation

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Document expected errors and how to handle them

**Finding metadata:** \{"deduction": 10, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Description doesn't mention WHEN to use this skill in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No mention of error handling or validation in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/prd\-planner/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 86\.5/100 \(Grade: B\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/prd\-planner/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/prd\-planner/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/prd\-planner/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/professional\-creator\-portrait

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-027) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-027/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-027/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 95 | 0\.25 | 1 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 7 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/professional\-creator\-portrait/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'professional\-creator\-portrait'

**Evidence metadata:** \{"description\_length": 106\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/professional\-creator\-portrait/

**Evidence: naming\_convention:** Folder name 'professional\-creator\-portrait' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 29\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'professional\-creator\-portrait'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'professional\-creator\-portrait'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/professional\-creator\-portrait/

**Scanner message:** \[OK\] naming\_convention: Folder name 'professional\-creator\-portrait' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'professional\-creator\-portrait'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 90\.8/100 \(Grade: A\)

**Evidence metadata:** \{"grade": "A", "overall\_score": 90\.8, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Document dependencies, API keys, or setup needed

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No limitations documented

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Add '\#\# Limitations' section with known issues/constraints

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_reliability \(low\):** No troubleshooting section documented

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Add '\#\# Troubleshooting' with Error/Cause/Solution patterns

**Finding metadata:** \{"deduction": 5, "dimension": "reliability"\}

**Finding: quality\_efficiency \(low\):** Instructions not in list format

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Use bullet points or numbered steps for clarity

**Finding metadata:** \{"deduction": 5, "dimension": "efficiency"\}

**Warning:** \[QUALITY\-LOW\] No examples provided in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-MEDIUM\] SKILL\_SPEC recommended field missing: 'metadata\.tags' in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No '\#\# Purpose' section in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No prerequisites/requirements documented in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No limitations documented in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-LOW\] No troubleshooting section documented in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[QUALITY\-LOW\] Instructions not in list format in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Scanner message:** \[OK\] quality\_score: Score: 90\.8/100 \(Grade: A\)

### SCRIPT\_LINT — evidence

**Evidence: lint:** No scripts/ or tools/ directory found

**Scanner message:** \[OK\] lint: No scripts/ or tools/ directory found

### Harness Compatibility — evidence

**Evidence: harness\_profile\_evaluation:** Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

**Evidence metadata:** \{"evaluations\_performed": 7, "harnesses": \["claude\-code", "codex", "copilot\-cli", "hermes", "openclaw", "opencode", "pi"\], "profiles\_evaluated": 7, "skills\_evaluated": 1\}

**Finding: CC\-LIST\-BUDGET \(low\):** claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "claude\-code", "verified\_date": "2026\-11\-01", "verified\_version": "2\.1\.316"\}

**Finding: CX\-LIST\-BUDGET \(low\):** codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Shorten descriptions \(trigger first\) or install fewer skills here\.

**Finding metadata:** \{"effect": "degraded", "harness": "codex", "verified\_date": "2026\-11\-01", "verified\_version": "0\.166\.0"\}

**Finding: CP\-LIST\-BUDGET \(info\):** copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Keep 32 or fewer skills in one place, or make names self\-explanatory\.

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: CP\-RELOAD \(info\):** copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "copilot\-cli", "verified\_date": "2026\-11\-01", "verified\_version": "1\.0\.105"\}

**Finding: HM\-DESC\-60 \(info\):** hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Put the trigger \("Use when …"\) in the first 57 characters\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: HM\-LINKED\-LAYOUT \(info\):** hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Suggested fix:** Move supporting files under references/, templates/, assets/ or scripts/\.

**Finding metadata:** \{"effect": "advisory", "harness": "hermes", "verified\_date": "2026\-11\-01", "verified\_version": "main @​ c419cf7c864a \(binary reports 2026\.9\.24\)"\}

**Finding: OC\-RELOAD \(info\):** opencode: Skill list and text are cached at startup; edits need a restart\.

**File:** /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Finding metadata:** \{"effect": "advisory", "harness": "opencode", "verified\_date": "2026\-11\-01", "verified\_version": "1\.19\.5"\}

**Warning:** \[HARNESS\-LOW\] claude\-code: The 99 skills in this folder have 8,960 description chars; Claude Code's skill list fits 8,000 \(1% of the context window at 4 chars per token; 8,000 if the window is unknown\), so descriptions get shortened\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-LOW\] codex: The 99 skills in this folder have 8,960 description chars; Codex's skill list fits about 8,000 \(2% of the context window at 4 bytes per token; 8,000 chars if unknown\), so descriptions get shortened, then removed, then skills left out\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: 99 skills here: Copilot gives full descriptions to the first 32 only; the rest are listed by name\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-INFO\] copilot\-cli: New skills appear only after \`/skills reload\` or a restart; edits to existing skills apply at once\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: The skill list shows only the first \~60 chars of the description \(57 \+ '\.\.\.' in 0\.16, a word boundary near 59 on main\), and the trigger isn't in them\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-INFO\] hermes: 1 files outside references/, templates/, assets/ and scripts/ \(README\.md\) are left out of the skill's file list; the model finds them only if SKILL\.md names their paths\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Warning:** \[HARNESS\-INFO\] opencode: Skill list and text are cached at startup; edits need a restart\. in /workspace/skills/professional\-creator\-portrait/SKILL\.md

**Scanner message:** \[OK\] harness\_profile\_evaluation: Completed 7 harness profile evaluation\(s\) across 1 skill\(s\)\.

## skills/project\-planning\-and\-execution

[Skill details](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html#skill-028) · [Native HTML](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-028/skillevaluator-tier1.html) · [JSON](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/skill-028/skillevaluator-tier1.json)

### Recorded quality dimensions

| Dimension | Score / 100 | Weight | Issues |
| --- | --- | --- | --- |
| correctness | 90 | 0\.35 | 2 |
| discoverability | 85 | 0\.25 | 2 |
| reliability | 85 | 0\.25 | 3 |
| efficiency | 95 | 0\.15 | 1 |

### Validator outcomes

| Validator | Outcome | Checks recorded | Errors | Warnings |
| --- | --- | --- | --- | --- |
| Schema &amp; Repository Governance | PASS | 9 | 0 | 4 |
| Semantic Version Validation | PASS | 1 | 0 | 0 |
| Security Scan | PASS | 1 | 0 | 0 |
| PII Scan | PASS | 2 | 0 | 0 |
| License Compliance | PASS | 1 | 0 | 0 |
| Code Risk Analysis | NOT APPLICABLE | 1 | 0 | 0 |
| Secrets Detection | PASS | 1 | 0 | 0 |
| Code Integrity &amp; Hygiene | PASS | 5 | 0 | 1 |
| Dependency Vulnerability Audit | NOT APPLICABLE | 1 | 0 | 0 |
| Unicode Smuggling Detection | PASS | 1 | 0 | 0 |
| QUALITY | PASS | 1 | 0 | 8 |
| SCRIPT\_LINT | NOT APPLICABLE | 1 | 0 | 0 |
| Harness Compatibility | PASS | 1 | 0 | 7 |

### Schema &amp; Repository Governance — evidence

**Evidence: manifest\_exists:** Found skill manifest: SKILL\.md

**Evidence metadata:** \{"file\_path": "/workspace/skills/project\-planning\-and\-execution/SKILL\.md"\}

**Evidence: frontmatter\_valid:** Valid frontmatter for skill 'project\-planning\-and\-execution'

**Evidence metadata:** \{"description\_length": 103\}

**Evidence: folder\_hierarchy:** Valid general skill structure: skills/project\-planning\-and\-execution/

**Evidence: naming\_convention:** Folder name 'project\-planning\-and\-execution' follows kebab\-case convention

**Evidence metadata:** \{"name\_length": 30\}

**Evidence: line\_count:** SKILL\.md within line limit \(69/500\)

**Evidence metadata:** \{"limit": 500, "line\_count": 69\}

**Evidence: body\_heading:** Body contains a top\-level heading

**Evidence: body\_recommended\_section:** Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Evidence: optional\_files:** Found optional supporting files: README\.md

**Evidence metadata:** \{"files\_found": \["README\.md"\]\}

**Evidence: name\_consistency:** Directory name matches frontmatter: 'project\-planning\-and\-execution'

**Finding: body\_recommended\_section \(medium\):** Missing recommended section: '\#\# Examples'

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** Consider adding a '\#\# Examples' section\. If examples are already inline under instructions, this can be skipped\.

**Finding metadata:** \{"missing\_section": "\#\# Examples"\}

**Finding: author\_without\_email \(info\):** Author has no email address: THINKOS

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Source line:** author: THINKOS

**Suggested fix:** A name is accepted as attribution unless the profile requires a contact address \(such as 'registry'\); then use 'Name &lt;email@​example\.com&gt;'

**Finding metadata:** \{"current\_author": "THINKOS", "domain\_ok": false, "profile": "default", "shape\_ok": false\}

**Finding: description\_trigger \(low\):** Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** State when to use the skill within the first 60 characters

**Warning:** \[SCHEMA\-MEDIUM\] Missing recommended section: '\#\# Examples' in /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Warning:** \[SCHEMA\-INFO\] Author has no email address: THINKOS in /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Warning:** \[SCHEMA\-LOW\] Description has no 'Use when \.\.\.' trigger; some harnesses show only the first \~60 characters in their skill list in /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Warning:** Workflow scope: llm skipped\. LLM checks disabled by \-\-no\-llm\.

**Scanner message:** \[OK\] manifest\_exists: Found skill manifest: SKILL\.md

**Scanner message:** \[OK\] frontmatter\_valid: Valid frontmatter for skill 'project\-planning\-and\-execution'

**Scanner message:** \[OK\] folder\_hierarchy: Valid general skill structure: skills/project\-planning\-and\-execution/

**Scanner message:** \[OK\] naming\_convention: Folder name 'project\-planning\-and\-execution' follows kebab\-case convention

**Scanner message:** \[OK\] line\_count: SKILL\.md within line limit \(69/500\)

**Scanner message:** \[OK\] body\_heading: Body contains a top\-level heading

**Scanner message:** \[OK\] body\_recommended\_section: Found recommended section: '\#\# Instructions' \(or '\#\# Usage'\)

**Scanner message:** \[OK\] optional\_files: Found optional supporting files: README\.md

**Scanner message:** \[OK\] name\_consistency: Directory name matches frontmatter: 'project\-planning\-and\-execution'

### Semantic Version Validation — evidence

**Evidence: version\_semver:** Valid semantic version: 0\.1\.0

**Evidence metadata:** \{"previous\_version": null, "version": "0\.1\.0"\}

**Scanner message:** \[OK\] version\_semver: Valid semantic version: 0\.1\.0

### Security Scan — evidence

**Evidence: skillspector:** No security vulnerabilities detected \(secrets, API keys, credentials\)

**Scanner message:** \[OK\] skillspector: No security vulnerabilities detected \(secrets, API keys, credentials\)

### PII Scan — evidence

**Evidence: pii\_scan\_start:** Scanning 2 files for PII

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: pii\_detection:** No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] pii\_scan\_start: Scanning 2 files for PII

**Scanner message:** \[OK\] pii\_detection: No PII detected in 2 files \(emails, SSNs, phone numbers, paths\)

### License Compliance — evidence

**Evidence: license\_compliance:** License compliance scan completed \(allowed\)

**Evidence metadata:** \{"license\_status": "allowed"\}

**Scanner message:** Tier 1: Found license declaration in frontmatter \(SKILL\.md\)

**Scanner message:** License: Apache\-2\.0 \(ALLOWED \- permissive\)

**Scanner message:** \[OK\] license\_compliance: License compliance scan completed \(allowed\)

### Code Risk Analysis — evidence

**Evidence: code\_file\_discovery:** No code files found \- code risk analysis is not applicable

**Evidence metadata:** \{"file\_counts": \{"js": 0, "py": 0, "sh": 0\}\}

**Scanner message:** \[OK\] code\_file\_discovery: No code files found \- code risk analysis is not applicable

### Secrets Detection — evidence

**Evidence: gitleaks:** No secrets detected by Gitleaks

**Scanner message:** \[OK\] gitleaks: No secrets detected by Gitleaks

### Code Integrity &amp; Hygiene — evidence

**Evidence: symlink\_boundaries:** No symlinks point outside the skill directory

**Evidence: dead\_links\_scan:** Checking 2 markdown files for dead links

**Evidence metadata:** \{"file\_count": 2\}

**Evidence: dead\_links:** All relative links valid in 2 markdown file\(s\)

**Evidence metadata:** \{"files\_checked": 2\}

**Evidence: dependencies:** No dependency files found \(requirements\.txt, pyproject\.toml\)

**Evidence: test\_discovery:** No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

**Evidence metadata:** \{"coverage\_measured": false, "execution\_performed": false, "patterns": \["test\_\*\.py", "\*\_test\.py"\], "test\_count": 0\}

**Warning:** No standard Python test\-file candidates found; consider adding tests

**Scanner message:** \[OK\] symlink\_boundaries: No symlinks point outside the skill directory

**Scanner message:** \[OK\] dead\_links\_scan: Checking 2 markdown files for dead links

**Scanner message:** \[OK\] dead\_links: All relative links valid in 2 markdown file\(s\)

**Scanner message:** \[OK\] dependencies: No dependency files found \(requirements\.txt, pyproject\.toml\)

**Scanner message:** \[OK\] test\_discovery: No standard Python test\-file candidates found; target tests were not executed and coverage was not measured\. Consider adding tests\.

### Dependency Vulnerability Audit — evidence

**Evidence: dependency\_file\_discovery:** No dependency files found \- vulnerability audit is not applicable

**Scanner message:** \[OK\] dependency\_file\_discovery: No dependency files found \- vulnerability audit is not applicable

### Unicode Smuggling Detection — evidence

**Evidence: unicode\_scan:** No invisible Unicode characters detected in 2 file\(s\)

**Evidence metadata:** \{"files\_scanned": 2\}

**Scanner message:** \[OK\] unicode\_scan: No invisible Unicode characters detected in 2 file\(s\)

### QUALITY — evidence

**Evidence: quality\_score:** Score: 88\.2/100 \(Grade: B\)

**Evidence metadata:** \{"grade": "B", "overall\_score": 88\.2, "skill\_type": "guide\-only"\}

**Finding: quality\_correctness \(low\):** No examples provided

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** Add example usage with code blocks

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_correctness \(medium\):** SKILL\_SPEC recommended field missing: 'metadata\.tags'

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** Add 'tags' under metadata: — Categorization tags \(under metadata:, list of 1\-5 items\)

**Finding metadata:** \{"deduction": 5, "dimension": "correctness"\}

**Finding: quality\_discoverability \(low\):** Description doesn't mention WHEN to use this skill

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** Add trigger context: 'Use for\.\.\.', 'When you need to\.\.\.'

**Finding metadata:** \{"deduction": 10, "dimension": "discoverability"\}

**Finding: quality\_discoverability \(low\):** No '\#\# Purpose' section

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Suggested fix:** Add purpose section to clarify use cases

**Finding metadata:** \{"deduction": 5, "dimension": "discoverability"\}

**Finding: quality\_reliability \(low\):** No prerequisites/requirements documented

**File:** /workspace/skills/project\-planning\-and\-execution/SKILL\.md

**Truncated for CI display limits. Full evidence remains in the HTML report and raw JSON/log artifacts.**

[Open full report](https://deshib123.github.io/thinkos-ai/runs/49093501127/1/index.html) · [Workflow run and logs](https://github.com/Deshib123/thinkos-ai/actions/runs/49093501127)
