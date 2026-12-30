# SEO & GEO Skills Pro

[中文使用说明](README.zh-CN.md) · [Worked examples](examples/walkthrough.md) · [Release notes](CHANGELOG.md)

Two independent Codex skills for evidence-based publishing. SEO Pro chooses the right page for a task. GEO Pro checks the answer, entity and cited evidence. Use both on the same document when the reader intent overlaps.

## Install

Copy either or both complete folders, seopro-skill and geopro-skill, into your personal Codex skills directory. Preserve an existing installation before replacement. Start a fresh session. No API keys, package installer or network are required for the included local checks. Python 3.9+ is required for scripts. Research relies on the host's authorized search tools. Professional analysis uses supplied exports or an available authorized connector.

## Try it

- Use $seopro-skill to decide whether the proposed search guide overlaps my existing pages. Return a brief only.
- Use $geopro-skill to check which statements in this answer are supported and what a reader might misunderstand.
- Use both skills to improve one page. Keep the same URL and report unsupported claims separately.

See each SKILL.md for commands. All example names, dates, numbers and URLs are synthetic. The demo files are independent fixtures, not a brand knowledge base.

## Privacy and boundaries

Work from a separate private project directory. Do not store client materials in the skill installation or repository. Provide only the minimal redacted inputs. Do not publish raw exports or logs. Review the host's permissions before enabling external research. These skills do not log into services, publish content, run recurring jobs, or guarantee search placement.

## Maintain

Edit shared/ for common resources. Run python3 bundle.py from this project to refresh bundled copies and build three ZIPs in its parent folder. Run python3 tests/test.py to exercise the offline checks. Build from a writable release directory. Packaging uses a file allowlist. Review any changes to allowed files before distribution.
