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

---

## Keyword priorities (added 2026-12-27 — overrides older rules where they conflict)
Source: Google Ads Keyword Planner, US / English, Dec 2025–Nov 2026, pulled 2026-12-27 (4,109 keywords).
Volumes are **ranges** (10K–100K / 1K–10K / 100–1K / 10–100 / 0–10). Never quote them as exact numbers, and never put them in articles.

**Main finding:** search demand sits in question/topic keywords, not "state × topic" ones.
- `does medicare cover dental` → 10K–100K (low competition)
- `medicare dental coverage in texas` → 0–10
- `medicare coverage by state` → 10–100

So: **do not mass-produce state pages.** Keep existing state pages; new work goes to national question-style guides.

### Topic priority
- **Tier 1 (10K–100K):** dental (`does medicare cover dental`, `medicare advantage dental plans`), hearing aids (`medicare hearing aids coverage`, `does medicare cover hearing aids`), enrollment periods (`medicare open enrollment`, `medicare annual enrollment`), OTC benefits.
- **Tier 2 (1K–10K):** `medicare dental coverage`, `medicare vision coverage`, `does medicare cover eye exams`, `medicare nursing home coverage`, `does medicare cover assisted living`, `dual eligible medicare medicaid`, `medicare enrollment periods`, `does medicare cover dental implants`.
- **Tier 3 (100–1K long tail):** answer these as H2 sub-sections and FAQs inside the Tier 1/2 guides, not as thin standalone posts.

### New guide vs. update an existing one
Before writing, grep `src/content/guides/` (titles, slugs, FAQs) for the same search intent.
- **Same intent already covered → update the existing guide instead of a new file.** Updating means: question-style title, refreshed numbers for the current year, added long-tail H2s/FAQs, more internal links, re-verified sources. Keep the slug and `datePublished`; set `dateModified` to today (KST).
- Different intent (e.g. general dental vs. dentures/implants) → new guide, and cross-link both ways.

### Article rules from the keyword research
- Title = the real search question, e.g. "Does Medicare Cover Dental? What Original Medicare and Advantage Plans Pay in 2027". (The template renders the title as the H1.)
- First paragraph answers the question directly: conclusion first, then conditions and exceptions.
- `##` headings are related long-tail questions (e.g. implants, dentures, Advantage plan differences, cost).
- FAQ answers are 2–3 self-contained sentences.
- `description` = a one-sentence answer to the question.
- Internal links go to related guides **and** to state pages where relevant. When a new Tier 1/2 guide is published, add its slug to `src/data/popular-guides.json` so every state page links to it.
- Schema: the guide template already outputs Article + BreadcrumbList + FAQPage JSON-LD from frontmatter. Don't add JSON-LD in the body.
- Never invent plan-specific benefit amounts (e.g. "plans give $2,000 for dental"). Use only figures from CMS/Medicare.gov/state sources, or KFF for averages, with the year named.
- Keep the "not advice" stance; never read like a sales pitch for a plan.

### Pre-publish check (every daily run)
1. Does each topic connect to a Tier 1/2 topic above (or a long-tail of one)?
2. Does it duplicate an existing guide's search intent? If so, switch to updating that guide.
3. Is the title phrased as a real search question?
4. Are sources, the year of every figure, and the not-advice framing in place?
5. Are internal links and (template-generated) schema in place?
