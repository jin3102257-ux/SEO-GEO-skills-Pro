---
name: geopro-skill
description: Create or audit evidence-backed answers for generative search. Use for entity consistency, claim attribution, AI citation monitoring, answer comparisons and machine readability. Use seopro-skill for organic keyword and page planning.
---

# GEO Pro

Clarify whether the requested outcome is an answer, an audit or a measurement plan. Match the user's language. Do not turn an inspection into a rewrite or publish anything.

1. Read [shared workflow](references/workflow.md). Choose an evidence mode. Identify the actual question, audience, entity, likely ambiguity and project. A topic without a commercial entity can stand alone.
2. Read [answer design](references/answers.md). Match aliases to one canonical entity. Map every consequential statement to support. Preserve conflicts and uncertainty. If an existing page already serves this question, improve that page first.
3. Build the shortest independently understandable answer that preserves material qualifications. Expand with a worked example, a decision boundary or reproducible steps where helpful. For combined SEO work, keep one canonical page and one claim ledger.
4. For platform requests read [platform protocol](references/platforms.md). For reports also read [measurement](references/metrics.md). Separate accessibility, mention, recommendation, citation and referral traffic.
5. Review quoted passages in isolation, verify each source and recheck facts after editing. Deliver the requested copy or audit and disclose untested surfaces. Never guarantee inclusion in an answer.

Run relative to this skill directory with Python 3.9+. Replace sample paths with the selected project files. Samples are fictional.

```sh
python3 scripts/check.py plan templates/project.json
python3 scripts/check.py qa templates/project.json templates/illustration.md
python3 scripts/check.py metrics templates/metrics.csv
python3 scripts/page.py templates/page.html
```

The HTML report describes a saved response only. Check live status, headers, rendered text, canonical selection, crawler access and indexing separately. A schema block count cannot establish validity.
