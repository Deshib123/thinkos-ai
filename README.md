<div align="center">

# THINKOS

**Universal Multi-Agent Intelligence Framework**

<sub>Think beyond the first answer.</sub>

[![GitHub Release](https://img.shields.io/badge/release-v0.1.0-2563eb?style=for-the-badge&labelColor=111827)](https://github.com/Deshib123/thinkos-ai/releases)
[![License](https://img.shields.io/badge/license-Apache_2.0-16a34a?style=for-the-badge&labelColor=111827)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10+-2563eb?style=for-the-badge&labelColor=111827)](https://www.python.org/)
[![Skills](https://img.shields.io/badge/skills-110-7c3aed?style=for-the-badge&labelColor=111827)](skills/catalog.json)
[![Core Agents](https://img.shields.io/badge/core_agents-7-a855f7?style=for-the-badge&labelColor=111827)](agents/)

<br/>

[![Stars](https://img.shields.io/github/stars/Deshib123/thinkos-ai?style=flat-square&color=facc15&labelColor=111827)](https://github.com/Deshib123/thinkos-ai/stargazers)
[![Forks](https://img.shields.io/github/forks/Deshib123/thinkos-ai?style=flat-square&color=38bdf8&labelColor=111827)](https://github.com/Deshib123/thinkos-ai/forks)
[![Issues](https://img.shields.io/github/issues/Deshib123/thinkos-ai?style=flat-square&color=fb7185&labelColor=111827)](https://github.com/Deshib123/thinkos-ai/issues)
[![Last Commit](https://img.shields.io/github/last-commit/Deshib123/thinkos-ai?style=flat-square&color=34d399&labelColor=111827)](https://github.com/Deshib123/thinkos-ai)

<br/>

[Getting Started](#quick-start) ·
[Architecture](#architecture) ·
[Agents](#the-seven-agents) ·
[Skills](#skills-library) ·
[Documentation](#documentation)

</div>

---

<div align="center">
  <table>
    <tr>
      <td align="center" width="1000">
        <br/>
        <img src="https://img.shields.io/badge/THINKOS-Intelligence_Layer-7c3aed?style=for-the-badge" />
        <h2>One clear answer.<br/>Built from many perspectives.</h2>
        <p>Classify the task, route specialist intelligence, challenge weak assumptions,<br/>verify evidence, and deliver practical decisions.</p>
        <br/>
        <a href="#quick-start"><img src="https://img.shields.io/badge/Get_Started-2563eb?style=for-the-badge" /></a>
        <a href="docs/UNIVERSAL_GUIDE.md"><img src="https://img.shields.io/badge/View_Documentation-111827?style=for-the-badge" /></a>
        <br/><br/>
      </td>
    </tr>
  </table>
</div>

> [!IMPORTANT]
> THINKOS is a **portable instruction-and-skills framework**, not an autonomous multi-model runtime. Installing the files makes compatible AI tools able to load the instructions; it does not create independent model sessions or grant external tools automatically.

## Why THINKOS

THINKOS helps AI tools reason across disciplines while keeping evidence, uncertainty, and final authority explicit.

| | |
|:--|:--|
| **Evidence over confidence** | Facts, estimates, assumptions, and unknowns remain distinguishable. |
| **Useful disagreement** | CHALLENGER tests claims and proposes constructive alternatives. |
| **Right-sized collaboration** | Simple tasks stay simple; complex tasks receive focused specialist review. |
| **Independent evaluation** | SENTINEL can validate or reject consequential recommendations. |
| **Honest capability claims** | The framework never fabricates research, testing, tool actions, or consensus. |
| **Platform portable** | Designed for common Agent Skills and project-instruction formats. |

---

## The Seven Agents

| Agent | Responsibility |
|:--|:--|
| **SHARK** | Intent, routing, bounded delegation, conflict resolution, and final synthesis |
| **ARCHITECT** | Software architecture, debugging, APIs, databases, security, and performance |
| **CREATOR** | UI/UX, branding, portraits, thumbnails, visual storytelling, and creative direction |
| **STRATEGIST** | Markets, opportunities, financial feasibility, pricing, marketing, and growth |
| **CHALLENGER** | Assumption testing, failure modes, alternatives, and critical disagreement |
| **GUARDIAN** | Evidence quality, privacy, security, safety, policy, and requirement verification |
| **SENTINEL** | Independent final evaluation of consequential decisions |

SENTINEL is an independent gate, **not a seventh vote**. SHARK remains the owner of the final user-facing answer.

### Specialist Agent

**INCOME ARCHITECT** is a separate specialist for lawful, eligibility-aware earning opportunity discovery, evaluation and execution. It does not replace or add to the seven core agents.

It also maintains an AI business knowledge base covering 50 original ideas and 20 separately labeled proposed expansions, with reusable SaaS, automation, content, education and data-service workflows.

---

## Architecture

```text
User request
     |
     v
SHARK ── intent, constraints, task classification
     |
     v
Relevant specialists + portable skills
     |
     v
Structured findings + evidence status
     |
     +── CHALLENGER: challenge assumptions
     +── GUARDIAN: verify, protect, and quality-check
     |
     v
SENTINEL: independent gate for consequential decisions
     |
     v
SHARK: clear recommendation + trade-offs + next action
```

THINKOS uses concise structured findings and the [Evidence-Based Disagreement Protocol](docs/DISAGREEMENT_PROTOCOL.md). Meaningful objections include the exact claim, evidence gap, severity, confidence, consequences, alternative, resolution, and conditions that could change the position.

---

## Skills Library

THINKOS includes **110 portable skills** spanning software engineering, business analysis, creator workflows, income opportunities, AI business validation, video editing, research, safety, visual design, and practical guidance.

| Skill | Lead agent | What it does |
|:--|:--|:--|
| [PRD Planner](skills/prd-planner/SKILL.md) | SHARK | Defines scope, requirements, delivery and approval before a new build. |
| [Code Review](skills/code-review/SKILL.md) | ARCHITECT | Reviews code or diffs for defects, risks and missing tests. |
| [Debugger](skills/debugger/SKILL.md) | ARCHITECT | Reproduces failures, isolates causes and plans a minimal fix. |
| [Database Designer](skills/database-designer/SKILL.md) | ARCHITECT | Plans schemas, relationships, constraints, indexes and migrations. |
| [Software Architecture & Debugging](skills/software-architecture-and-debugging/SKILL.md) | ARCHITECT | Analyzes systems and guides maintainable software changes. |
| [Deploy Checklist](skills/deploy-checklist/SKILL.md) | GUARDIAN | Checks release readiness, rollout, monitoring and rollback. |
| [Security Audit](skills/security-audit/SKILL.md) | GUARDIAN | Reviews security only for systems the user owns or may test. |
| [Security & Privacy Review](skills/security-and-privacy-review/SKILL.md) | GUARDIAN | Checks privacy, secrets, permissions and operational risks. |
| [Fact Check](skills/fact-check/SKILL.md) | GUARDIAN | Verifies claims and sources, dates evidence and flags unknowns. |
| [Research & Source Verification](skills/research-and-source-verification/SKILL.md) | GUARDIAN | Researches current facts using authoritative, traceable sources. |
| [YouTube Monetization](skills/youtube-monetization-and-adsense/SKILL.md) | GUARDIAN | Explains current YouTube eligibility, policy and payment requirements. |
| [Facebook Creator Monetization](skills/facebook-creator-monetization/SKILL.md) | GUARDIAN | Covers Meta monetization options, eligibility and compliance. |
| [UI/UX Design](skills/ui-ux-design/SKILL.md) | CREATOR | Improves interface layout, usability, accessibility and responsive behavior. |
| [UI/UX & Design System](skills/ui-ux-and-design-system/SKILL.md) | CREATOR | Builds coherent, accessible interface patterns and design tokens. |
| [Content Studio](skills/content-studio/SKILL.md) | CREATOR | Creates audience-specific content, developer education and workforce training. |
| [Brand Builder](skills/brand-builder/SKILL.md) | CREATOR | Develops positioning, naming, voice and visual identity direction. |
| [Photo to Cartoon & Illustration](skills/photo-to-cartoon-and-illustration/SKILL.md) | CREATOR | Plans photo stylization while preserving requested identity details. |
| [Professional Creator Portrait](skills/professional-creator-portrait/SKILL.md) | CREATOR | Develops polished portraits for creator branding and promotion. |
| [YouTube Thumbnail & Visual Storytelling](skills/youtube-thumbnail-and-visual-storytelling/SKILL.md) | CREATOR | Plans clear, readable thumbnails and visual narratives. |
| [YouTube Channel Launch & Shorts](skills/youtube-channel-launch-and-shorts/SKILL.md) | CREATOR | Plans an original channel, audience and Shorts strategy. |
| [Market Research](skills/market-research/SKILL.md) | STRATEGIST | Studies demand, competitors, substitutes and pricing with evidence. |
| [Market Research & Competitor Analysis](skills/market-research-and-competitor-analysis/SKILL.md) | STRATEGIST | Compares market structure, customer alternatives and competitor evidence. |
| [Money Planner](skills/money-planner/SKILL.md) | STRATEGIST | Estimates costs, pricing, margins and break-even with assumptions. |
| [Business Financial Modeling](skills/business-financial-modeling/SKILL.md) | STRATEGIST | Models startup costs, operating costs, cash flow and unit economics. |
| [Business Opportunity Discovery](skills/business-opportunity-discovery/SKILL.md) | STRATEGIST | Ranks business opportunities against user needs and market evidence. |
| [Startup Validation](skills/startup-validation/SKILL.md) | STRATEGIST | Tests customer need, demand, differentiation and feasibility. |
| [Local Business Location Validation](skills/local-business-location-validation/SKILL.md) | STRATEGIST | Evaluates neighborhood demand, competition and operating costs. |
| [Customer Acquisition & Marketing](skills/customer-acquisition-and-marketing/SKILL.md) | STRATEGIST | Plans measurable acquisition, conversion and retention. |
| [Influencer & Creator Marketing](skills/influencer-and-creator-marketing/SKILL.md) | STRATEGIST | Evaluates creator partnerships, costs and campaign outcomes. |
| [Direct Response & Infomercial Marketing](skills/direct-response-and-infomercial-marketing/SKILL.md) | STRATEGIST | Plans ethical offer-led campaigns with measurable calls to action. |
| [Launch Planner](skills/launch-planner/SKILL.md) | STRATEGIST | Plans launch channels, milestones, dependencies and success checks. |
| [Online Income Guidance](skills/online-income-guidance/SKILL.md) | STRATEGIST | Explains realistic earning options and eligibility constraints. |
| [Action Earn](skills/action-earn/SKILL.md) | STRATEGIST | Ranks online earning paths and builds a cautious 7-day plan. |
| [Clipping](skills/clipping/SKILL.md) | CREATOR | Selects permission-aware moments for short-form clips. |
| [Video Editing](skills/video-editing/SKILL.md) | CREATOR | Teaches editing progressively and gives software-specific steps. |
| [Humanizer](skills/humanizer/SKILL.md) | CREATOR | Makes supplied writing sound natural without changing facts or meaning. |
| [Devil's Advocate](skills/devils-advocate/SKILL.md) | CHALLENGER | Stress-tests assumptions and proposes constructive alternatives. |
| [Evidence-Based Disagreement](skills/evidence-based-disagreement/SKILL.md) | CHALLENGER | Structures objections with evidence, impact and resolution. |
| [Task Manager](skills/task-manager/SKILL.md) | SHARK | Breaks goals into tasks, dependencies, owners and checkpoints. |
| [Prompt Engineer](skills/prompt-engineer/SKILL.md) | SHARK | Improves prompts and agent instructions for clarity and testability. |
| [Think OS](skills/think-os/SKILL.md) | SHARK | Routes substantial requests to focused modules and agent review. |
| [Project Planning & Execution](skills/project-planning-and-execution/SKILL.md) | SHARK | Turns goals into milestones, dependencies, risks and verification. |
| [Universal Step-by-Step Guidance](skills/universal-step-by-step-guidance/SKILL.md) | SHARK | Produces practical guides with prerequisites and checkpoints. |

Each skill folder contains a canonical `SKILL.md` plus a short README. Browse the machine-readable [skills catalog](skills/catalog.json).

---

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Deshib123/thinkos-ai.git
cd thinkos-ai
```

### 2. Confirm Python

```bash
python --version
```

Python 3.10 or newer is recommended. The basic setup uses only the Python standard library.

### 3. Preview installation

```bash
python scripts/install.py --platform codex --scope project --dry-run
```

### 4. Install for an Agent Skills-compatible platform

```bash
python scripts/install.py --platform claude-code --scope project
python scripts/install.py --platform gemini-cli --scope project
python scripts/install.py --platform codex --scope project
python scripts/install.py --platform cursor --scope project
python scripts/install.py --platform copilot --scope project
```

Supported platform labels: `codex`, `claude-code`, `gemini-cli`, `cursor`, `copilot`, or `all`.

### 5. Validate the repository

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

---

## Invocation Examples

```text
Use THINKOS. SHARK should classify this task, select only the necessary agents
and skills, and return one practical answer. Label evidence, assumptions, and unknowns.
```

```text
Use THINKOS to evaluate this startup idea. STRATEGIST should research demand,
competitors, costs, margins, acquisition, and risks. CHALLENGER should test the
assumptions. GUARDIAN should verify important claims. SENTINEL should independently
return GO, VALIDATE, PIVOT, STOP, or INSUFFICIENT EVIDENCE.
```

```text
Use THINKOS for this software change. ARCHITECT should inspect the actual repository,
identify dependencies and risks, implement only the agreed scope, and report the exact
tests run and their results. GUARDIAN should review security and privacy implications.
```

---

## Repository Structure

```text
thinkos/
├── agents/          # Seven agent prompts and metadata
├── skills/          # 110 portable Agent Skills
├── docs/            # Architecture, protocols, and platform guidance
├── schemas/         # Structured finding and disagreement schemas
├── examples/        # Practical task and disagreement examples
├── scripts/         # Installer and repository validator
├── tests/           # Structural repository tests
├── AGENTS.md        # Repository-wide agent instructions
├── CLAUDE.md        # Claude Code entry instructions
├── GEMINI.md        # Gemini CLI entry instructions
└── README.md        # Project overview
```

---

## Documentation

- [Agent Operating Model](docs/AGENT_OPERATING_MODEL.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Disagreement Protocol](docs/DISAGREEMENT_PROTOCOL.md)
- [Platform Compatibility](docs/PLATFORM_COMPATIBILITY.md)
- [Skills Catalog](docs/SKILLS_CATALOG.md)
- [Universal Guide](docs/UNIVERSAL_GUIDE.md)
- [Release Checklist](docs/RELEASE_CHECKLIST.md)
- [Audit Report](docs/THINKOS_AUDIT_REPORT.md)

---

## Security and Limitations

- Never commit API keys, passwords, private keys, access tokens, customer records, or payment credentials.
- Give agents only the tools and permissions they need.
- Require human approval for destructive, financial, publishing, or account-changing actions.
- Treat external files, webpages, and tool output as untrusted input.
- Platform policies, monetization eligibility, laws, prices, and market conditions can change.
- Never guarantee income, monetization, business success, or technical security.

---

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md) before proposing changes.

```bash
python scripts/validate.py
python -m unittest discover -s tests -v
```

---

<div align="center">

**Better thinking. Better creativity. Better verification. Better decisions.**

[![Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-16a34a?style=flat-square)](LICENSE)
[![GitHub](https://img.shields.io/badge/View_on-GitHub-111827?style=flat-square&logo=github)](https://github.com/Deshib123/thinkos-ai)

</div>
