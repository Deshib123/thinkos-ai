# THINKOS Skills Catalog

Skills are focused, reusable procedures. They are not standalone models and do not grant tools or permissions. SHARK selects a skill when its activation criteria fit the user's goal. Each folder contains a canonical `SKILL.md` and a quick-reference `README.md`.

| Skill | Primary agent | Use for |
|---|---|---|
| `humanizer` | `CREATOR` | Natural-sounding text revision that preserves meaning |
| `action-earn` | `STRATEGIST` | Realistic online earning options and safe action planning |
| `clipping` | `CREATOR` | Permission-aware short clips from long videos |
| `video-editing` | `CREATOR` | Level-appropriate editing education and workflows |
| `prd-planner` | `SHARK` | Approval-ready PRD before implementation of a new idea |
| `code-review` | `ARCHITECT` | Diff and implementation defect review |
| `debugger` | `ARCHITECT` | Reproducible failure diagnosis |
| `database-designer` | `ARCHITECT` | Schemas, relationships, constraints and migrations |
| `deploy-checklist` | `GUARDIAN` | Release, rollout and rollback checks |
| `security-audit` | `GUARDIAN` | Owned or authorized security review |
| `fact-check` | `GUARDIAN` | Claim, source and freshness verification |
| `ui-ux-design` | `CREATOR` | Interface usability, accessibility and hierarchy |
| `content-studio` | `CREATOR` | Audience-specific written or visual content |
| `brand-builder` | `CREATOR` | Positioning, naming, voice and visual identity |
| `market-research` | `STRATEGIST` | Demand, competitors, substitutes and pricing |
| `money-planner` | `STRATEGIST` | Budgets, forecasts, margins and affordability |
| `launch-planner` | `STRATEGIST` | Launch milestones, channels and go/no-go checks |
| `devils-advocate` | `CHALLENGER` | Adversarial claim and failure-mode review |
| `task-manager` | `SHARK` | Tasks, dependencies, owners and schedules |
| `prompt-engineer` | `SHARK` | Prompt and agent instruction improvement |
| `business-financial-modeling` | `STRATEGIST` | Startup budget, operating model, unit economics and break-even |
| `business-opportunity-discovery` | `STRATEGIST` | Opportunity discovery and fit-based shortlisting |
| `customer-acquisition-and-marketing` | `STRATEGIST` | Practical acquisition, conversion and retention planning |
| `direct-response-and-infomercial-marketing` | `STRATEGIST` | Offer-led messaging and measurable response campaigns |
| `evidence-based-disagreement` | `CHALLENGER` | Structured objections and constructive resolution |
| `facebook-creator-monetization` | `GUARDIAN` | Current Meta monetization availability and compliance |
| `influencer-and-creator-marketing` | `STRATEGIST` | Creator partnerships, campaign design and measurement |
| `local-business-location-validation` | `STRATEGIST` | Location-specific customer, competitor and operating feasibility |
| `market-research-and-competitor-analysis` | `STRATEGIST` | Market structure, customer alternatives and competitor evidence |
| `online-income-guidance` | `STRATEGIST` | Realistic, eligibility-aware online earning guidance |
| `photo-to-cartoon-and-illustration` | `CREATOR` | Reference-aware photo stylization and illustration direction |
| `professional-creator-portrait` | `CREATOR` | Professional portrait art direction and identity preservation |
| `project-planning-and-execution` | `SHARK` | Milestones, dependencies, delivery and acceptance criteria |
| `research-and-source-verification` | `GUARDIAN` | Source discovery, claim verification and uncertainty tracking |
| `security-and-privacy-review` | `GUARDIAN` | Threat-aware security, privacy and release checks |
| `software-architecture-and-debugging` | `ARCHITECT` | Repository-aware engineering, diagnosis and implementation |
| `startup-validation` | `STRATEGIST` | Evidence-led validation before investing heavily |
| `think-os` | `SHARK` | Bold, concise multi-perspective decisions for substantial ideas, problems and how-to questions |
| `ui-ux-and-design-system` | `CREATOR` | Usable, accessible interface and consistent design systems |
| `universal-step-by-step-guidance` | `SHARK` | Complete beginner-friendly procedural guidance |
| `youtube-channel-launch-and-shorts` | `CREATOR` | Channel setup, audience strategy and original short-form production |
| `youtube-monetization-and-adsense` | `GUARDIAN` | Current platform eligibility, originality, payments and policy verification |
| `youtube-thumbnail-and-visual-storytelling` | `CREATOR` | Thumbnail concept, hierarchy, composition and story clarity |
| `income-opportunity-discovery` | `INCOME ARCHITECT` | Eligibility-aware income opportunity discovery and shortlisting |
| `income-opportunity-intelligence-engine` | `INCOME ARCHITECT` | Full opportunity discovery, verification, evaluation and execution |
| `first-customer-acquisition` | `INCOME ARCHITECT` | Permission-aware first-customer planning |
| `side-business-cost-calculator` | `INCOME ARCHITECT` | Startup cost, margin and break-even modeling |
| `ai-business-opportunity-discovery` | `INCOME ARCHITECT` | Discovers and ranks evidence-backed AI business categories |
| `ai-micro-saas-validation` | `INCOME ARCHITECT` | Validates AI SaaS demand and willingness to pay |
| `ai-automation-agency-builder` | `INCOME ARCHITECT` | Packages bounded AI workflow services |
| `ai-content-agency-builder` | `INCOME ARCHITECT` | Builds human-edited AI content services |
| `ai-education-business-builder` | `INCOME ARCHITECT` | Builds responsible AI training offers |
| `ai-data-service-builder` | `INCOME ARCHITECT` | Builds validated AI and statistical data services |

## Skill authoring standard
Every skill should have valid YAML frontmatter (`name`, `description`, license and metadata), clear activation criteria, scope, intake, ordered workflow, evidence rules, output expectations, safety/limitations and a completion checklist. Keep the main file focused; move long references into adjacent files and link them from `SKILL.md`. Keep skill names and folder names identical.
