# Contributing
1. Open an issue describing the user problem and proposed change.
2. For agent changes, explain the responsibility boundary and handoff.
3. For skills, use valid `SKILL.md` YAML frontmatter and include trigger conditions, workflow, output, verification and limitations.
4. For platform claims, link the platform's official documentation and record the check date.
5. For disagreement changes, add examples covering accepted, rejected and unresolved objections.
6. Run `python scripts/validate.py` and `python -m unittest discover -s tests`.
7. Do not publish unmeasured performance or market claims.
