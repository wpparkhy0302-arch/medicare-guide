# Writing playbook — medicarecoverinfo.com guides

Audience: Americans 60+ and family caregivers searching Google (US English). Topic is YMYL (health + money), so accuracy beats volume. A wrong number is worse than a missing article.

## Non-negotiables
1. **Verify every figure, date, rule and phone number** against a primary source found by web search *today*: CMS.gov, Federal Register, Medicare.gov, SSA.gov, KFF, a state .gov site. Do not write a number from memory. If two sources disagree, use the primary one and say so, or leave the number out.
2. **Current year:** use the newest official amounts. If next year's amounts are already published, use those and name the year.
3. **No invented data, quotes, people, testimonials, credentials or statistics.** No "experts say" without a named source.
4. **Paraphrase sources** in plain words — never copy sentences from other websites.
5. **Not advice:** explain trade-offs; don't tell readers which plan to buy. Point to SHIP (shiphelp.org) and 1-800-MEDICARE for personal help.
6. **One file per topic** — check `src/content/guides/` so you don't duplicate an existing guide; if overlapping, take a clearly different angle or skip and note it in the PR.

## File format
Path: `src/content/guides/<slug>.md` (slug from topics.md, no year in the slug).

```yaml
---
title: "<Main query phrased naturally> — <specific promise>"   # 50–70 chars ideal
description: "<150–160 chars, answers the question, includes main query>"
author: "Jinsoo Park"
datePublished: "YYYY-MM-DD"   # today (Asia/Seoul)
dateModified: "YYYY-MM-DD"
category: "Enrollment & Costs" | "Plan Choices" | "Coverage" | "Getting Help"
takeaways:            # 3–4 bullets, <strong> allowed, each answers part of the query directly
  - "..."
faq:                  # 4–6 real long-tail questions people search; answers 40–80 words, self-contained
  - q: "..."
    a: "..."
related:              # 1–3 existing guide slugs that genuinely relate
  - medicare-costs-2027
sources:              # every source actually used, as links
  - label: "Publisher — page title"
    url: "https://..."
---
```

Do **not** put an H1 in the body (the template renders the title).

## Body structure (1,500–2,500 words; don't pad)
- Opening 2–3 sentences: who this is for and the direct answer.
- 5–8 `##` sections, `###` where helpful. Headings phrased like real searches where natural.
- First `##` answers the main question outright.
- At least one **table** (comparison, costs, deadlines).
- At least one **worked example with real dollar math or a dated timeline** (e.g. "a 66-year-old retiring in March 2027…"). Do the arithmetic carefully and double-check it.
- A "who this does / doesn't apply to" or "common mistakes" section.
- 2+ internal links to other guides (`/guides/<slug>`) and, if relevant, a state page (`/states/<state>`; only Ohio is verified so far).
- Close with where to get free help.

## Per-article checklist (do all before opening the PR)
- [ ] Every number traced to a source listed in `sources`
- [ ] Arithmetic in examples re-checked
- [ ] `python3 scripts/make-og.py` run (creates `public/og/<slug>.png`)
- [ ] `npm ci && npx astro build` passes
- [ ] Word count 1,500–2,500 (excluding frontmatter)
- [ ] Topic checked off in `content-plan/topics.md`
