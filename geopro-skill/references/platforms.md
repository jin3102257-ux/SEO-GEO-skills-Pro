# Repeatable platform observations

Create one record per surface and locale. Keep official documentation, direct observation and hypotheses separate. Check current vendor documentation when a product feature matters. Never hard-code weights or infer source preferences from one answer.

| Surface | Record separately | Common false positive |
|---|---|---|
| Search summary | Query, summary triggered, linked pages, ordinary search results | Counting an organic result as an AI citation |
| Web-enabled assistant | Question, model, retrieval setting, visible linked evidence | Counting the user's own pasted URL |
| Offline assistant | Question, model and observed answer | Treating model recall as current retrieval |
| Shopping assistant | Market, variant, feed date, seller and availability | Mixing sponsored placements into organic suggestions |
| Enterprise assistant | Workspace, approved corpus version and access scope | Reporting private retrieval as public discovery |

For each target platform create a dated profile using templates/platform.md. Use matched prompts in the target language. Log unsupported surfaces and failed requests. Do not upload private project data to a third-party assistant. Compare repeated observations within one surface. If answers quote another domain, check whether it is the original source, a syndication copy or unrelated. Report the evidence before proposing an update.
