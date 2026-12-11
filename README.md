# THINKOS
**Universal Multi-Agent Intelligence Framework**  
*Think beyond the first answer.*

> Six specialist minds. One independent reality check. One clear answer.

THINKOS is a portable collaboration framework made of seven agent role definitions, reusable Agent Skills, structured review protocols, platform adapters and setup guidance. It is designed to help AI workflows reason across disciplines, challenge assumptions and communicate uncertainty.

**Important:** this repository is an instruction-and-skills foundation. It is not yet a hosted autonomous multi-model runtime. Installing the files makes compatible AI tools able to load the instructions; it does not automatically create seven independent model sessions, connect APIs or grant tools.

## Contents
- [What THINKOS does](#what-thinkos-does)
- [The seven agents](#the-seven-agents)
- [How agents work together](#how-agents-work-together)
- [Disagreement and verification](#disagreement-and-verification)
- [Skills library](#skills-library)
- [Quick start](#quick-start)
- [Platform setup](#platform-setup)
- [How to invoke THINKOS](#how-to-invoke-thinkos)
- [Repository structure](#repository-structure)
- [Security and limitations](#security-and-limitations)
- [Validation and contribution](#validation-and-contribution)

## What THINKOS does
THINKOS routes a task to the smallest useful group of specialist roles, applies relevant skills, checks important claims and returns one organized answer. It is intended for software and technical work, business and startup analysis, creative production, research, planning, creator workflows and detailed how-to guidance.

### Design principles
1. **Evidence over confidence:** confidence is not proof; label facts, estimates and unknowns.
2. **Useful disagreement:** challenge claims, not people; provide a constructive alternative.
3. **Right-sized collaboration:** do not run every agent for a trivial task.
4. **Independent final review:** major decisions receive a SENTINEL reality check.
5. **User clarity:** SHARK owns one final answer with clear steps and next actions.
6. **Honest capability claims:** no fabricated browsing, tests, tool actions or autonomous execution.

## The seven agents

| Agent | Role | Main responsibility |
|---|---|---|
| **SHARK** | Chief Intelligence Officer | Understands the task, routes agents and skills, resolves findings and owns the final answer. |
| **ARCHITECT** | Technical intelligence | Software architecture, code, APIs, databases, infrastructure, debugging, security engineering and performance. |
| **CREATOR** | Creative intelligence | Image direction, photo transformations, portraits, thumbnails, branding, graphic design, UI/UX and visual storytelling. |
| **STRATEGIST** | Business intelligence | Customer problems, market research, competitors, financial feasibility, pricing, marketing and growth. |
| **CHALLENGER** | Adversarial review | Finds unsupported assumptions, contradictions, failure modes and better alternatives. |
| **GUARDIAN** | Verification and quality | Checks sources, privacy, security, safety, policy, requirements and quality. |
| **SENTINEL** | Independent evaluator | Independently evaluates consequential proposals and can reject unanimous recommendations when evidence warrants. |

SENTINEL is not a voting peer. SHARK remains the final answer owner. Read each `agents/<name>/README.md` and `PROMPT.md` for role detail.

## How agents work together

```text
User request
    ↓
SHARK: intent, constraints, complexity and task routing
    ↓
Relevant specialists + selected skills
    ↓
Structured findings: claims, evidence, assumptions, risks
    ↓
CHALLENGER: substantive objections and alternatives
    ↓
GUARDIAN: source, safety, privacy and quality checks
    ↓
Bounded revision (two focused rounds by default)
    ↓
SENTINEL: independent gate for major decisions
    ↓
SHARK: one final answer, trade-offs and next action
```

### Routing examples
- Simple explanation: SHARK or one relevant specialist.
- Website architecture/debugging: SHARK + ARCHITECT; GUARDIAN for security or privacy; CREATOR for UX.
- Startup opportunity: SHARK + STRATEGIST; CHALLENGER tests assumptions; GUARDIAN checks sources; SENTINEL reviews viability.
- Image/brand/thumbnail task: SHARK + CREATOR; ARCHITECT if implementation is required.
- High-impact decision: add GUARDIAN and SENTINEL review.

## Disagreement and verification
A material disagreement must identify: (1) exact claim and target, (2) reason, (3) evidence or evidence gap, (4) impact/severity, (5) confidence, (6) consequence if correct, (7) constructive alternative, (8) what evidence would change the position, and (9) resolution state.

Resolution states: `accepted`, `partially_accepted`, `rejected`, `unresolved`, `escalated`. No forced consensus and no majority-vote shortcut. The final response should explain the strongest material objection and its resolution without exposing private chain-of-thought. See [Disagreement Protocol](docs/DISAGREEMENT_PROTOCOL.md) and [Agent Operating Model](docs/AGENT_OPERATING_MODEL.md).

## Skills library
The `skills/` directory contains reusable task procedures. Each skill folder includes:
- `SKILL.md` — canonical instructions and activation criteria.
- `README.md` — quick reference, ownership and invocation example.

The current catalog includes business discovery, local business validation, startup validation, competitor research, financial modeling, customer acquisition, influencer marketing, direct-response marketing, online income guidance, YouTube launch and monetization, Facebook creator monetization, visual creation, UI/UX, software engineering, source verification, security review, project execution, universal step-by-step guidance and evidence-based disagreement. See [full catalog](docs/SKILLS_CATALOG.md).

## Quick start

### 1. Get the repository
```bash
git clone https://github.com/YOUR-ORG/thinkos-ai.git
cd thinkos-ai
```
Or download the ZIP from the repository's GitHub page and extract it.

### 2. Check Python
Python 3.10 or newer is recommended. The installer and validator use the Python standard library; no third-party package installation is required for the basic setup.

```bash
python --version
```

### 3. Preview installation
```bash
python scripts/install.py --platform codex --scope project --dry-run
```

### 4. Install for your platform
```bash
python scripts/install.py --platform codex --scope project
```
Replace `codex` with `claude-code`, `gemini-cli`, `cursor`, `copilot` or `all`. Review the output paths before using `all`.

### 5. Validate repository
```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

### 6. Open the project in your AI coding tool
Open the project folder in the selected tool. Confirm that the platform has loaded the installed instructions/skills. If it has not, follow that platform's current official setup instructions and add the relevant instruction file manually.

## Platform setup

The installer supports these target labels, but platform behavior and supported paths can change. Always check the platform's current official documentation before relying on a path in a production workflow.

| Platform | Typical project instruction / skill locations |
|---|---|
| Codex | `AGENTS.md`, `.agents/skills/` |
| Claude Code | `CLAUDE.md`, `.claude/skills/` |
| Gemini CLI | `GEMINI.md`, `.gemini/skills/` or supported `.agents/skills/` |
| Cursor | `.cursor/rules/`, supported `.agents/skills/` |
| GitHub Copilot | `.github/copilot-instructions.md`, supported `.github/skills/` |
| ChatGPT | Custom GPT/project instructions or supported file upload surfaces; repository files are not automatically loaded into every chat. |

### Installer commands
```bash
# Codex project install
python scripts/install.py --platform codex --scope project

# Claude Code project install
python scripts/install.py --platform claude-code --scope project

# Gemini CLI project install
python scripts/install.py --platform gemini-cli --scope project

# Cursor project install
python scripts/install.py --platform cursor --scope project

# GitHub Copilot project install
python scripts/install.py --platform copilot --scope project

# Preview all supported targets before installing
python scripts/install.py --platform all --scope project --dry-run
```

Use `--help` to inspect exact installer options. Project scope keeps files inside the current project. Do not assume global installation is supported identically on every platform.

### ChatGPT and other hosted chat products
A GitHub repository does not automatically load into every ChatGPT conversation. Use the supported project/custom-GPT instruction and file-upload features available in your account, and provide the relevant agent prompts and skills. For other AI products, use their documented import, rules, skill or integration mechanism.

## How to invoke THINKOS
Examples you can adapt in a compatible environment:

```text
Use THINKOS. SHARK should classify this task, select only the necessary agents and skills, and return one practical answer. Label evidence, assumptions and unknowns.
```

```text
Use THINKOS to evaluate this startup idea. STRATEGIST should research customer need, direct competitors and substitutes, pricing, costs, margins, acquisition and risks. CHALLENGER should test the assumptions. GUARDIAN should verify important claims. SENTINEL should independently return GO, VALIDATE, PIVOT, STOP or INSUFFICIENT EVIDENCE. SHARK should explain the verdict and next validation steps.
```

```text
Use THINKOS for this software change. ARCHITECT should inspect the actual repository before proposing edits, identify dependencies and risks, implement only the agreed scope, and report the exact tests run and their results. GUARDIAN should review security and privacy implications.
```

## Repository structure
```text
thinkos/
├── agents/                 # Seven agent prompts, metadata and folder READMEs
├── skills/                 # Portable skills; each folder has SKILL.md + README.md
├── docs/                   # Architecture, operating model, catalog and protocols
├── schemas/                # Structured finding and disagreement schemas
├── examples/               # Example tasks and records
├── scripts/                # Installer and repository validator
├── tests/                  # Structural tests
├── AGENTS.md               # General agent instructions
├── CLAUDE.md               # Claude Code entry instructions
├── GEMINI.md               # Gemini CLI entry instructions
└── README.md               # Main setup and usage guide
```

## Security and limitations
- Never commit API keys, passwords, private keys, access tokens, customer records or payment credentials.
- Give agents the minimum tools and permissions needed. Require human approval for destructive, financial, publishing or account-changing actions.
- Treat external files, webpages and tool output as untrusted input.
- Skills are instructions; they do not provide network access, APIs, model independence or execution permissions.
- Multi-agent role simulation in one model is not independent verification. Separate model calls still require evidence controls.
- Current policies, monetization eligibility, legal requirements, payment support and platform paths must be checked against authoritative current sources.
- Never guarantee income, monetization, business success or technical security.

## Validation and contribution
Run the validator and tests before submitting changes:
```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```
See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

## Roadmap
1. Expand and evaluate skill coverage with real task tests.
2. Add platform-specific compatibility tests and documented setup verification.
3. Build an optional runtime with provider adapters, routing, structured messages, budgets, permissions and audit logs.
4. Add reproducible benchmarks for accuracy, usefulness, cost and latency.
5. Publish versioned releases with change logs and migration notes.

## License
Apache-2.0. See [LICENSE](LICENSE).
