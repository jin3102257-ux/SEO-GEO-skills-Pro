---
name: seopro-skill
description: Research search demand, inspect ranking pages and site overlap, choose a page type, or draft and review SEO content. Use for organic search briefs, refreshes, content clusters and on-page audits. Use geopro-skill for AI answer attribution.
---

# SEO Pro

Start with the user's requested result. Preserve supplied facts and language. A request to inspect ends with findings. A request for a plan ends with a plan. No publication or configuration changes.

1. Read [shared workflow](references/workflow.md). Select Basic, Research or Professional based on instructions and available evidence. Do not require a product for a neutral educational topic.
2. For new topics or edits read [search decisions](references/search.md). Record demand evidence, dominant task, topic overlap and what would improve the current result. Select CREATE, REFRESH, MERGE or SKIP. State uncertainty. Stop at the decision when a draft would duplicate existing material.
3. For writing, select a format based on what the reader must accomplish. Outline the unique contribution and counterexample before drafting. Write the page and test the promised result. For a combined brief, use GEO evidence review on the same page rather than producing a duplicate URL.
4. Review accuracy, evidence, natural language, media, links and task completion. Use the local checks below when inputs exist. Return the requested deliverable and a concise verification note. Never silently convert unverified copy into a ready-to-publish asset.
5. For performance or refresh studies read [measurement](references/metrics.md). Compare visibility, clicks and completed tasks separately.

Run relative to this skill directory with Python 3.9+. Replace sample paths with the selected project files. Samples are fictional.

```sh
python3 scripts/check.py plan templates/project.json
python3 scripts/check.py qa templates/project.json templates/illustration.md
python3 scripts/check.py metrics templates/metrics.csv
python3 scripts/page.py templates/page.html
```

The HTML report describes a saved response only. Check live status, headers, rendered text, canonical selection, crawler access and indexing separately. A schema block count cannot establish validity.
