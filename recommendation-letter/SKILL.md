---
name: recommendation-letter
description: Draft a first version of a recommendation, reference, or support letter written by Simone Pagan Griso (LBNL / ATLAS), in his voice and on the LBNL "Plain+Sender" letterhead template. Use this whenever the user asks for a recommendation letter, reference letter, letter of support, support letter for a fellowship / faculty / postdoc / grad school / award / USCIS National Interest Waiver / green card, a collaboration or commitment letter for an NSF or DOE proposal, or wants to update or adapt an older letter for a candidate for a new application — even if they only give a name and a position ("need a letter for Angira for the Oklahoma faculty job").
---

# Recommendation letter co-writer

Produce a **starting draft** that Simone will then edit. The goal is a draft that already sounds like him, uses the current letterhead template, reuses what he has already written about the candidate and about himself, and clearly flags every place where he needs to add or verify something. A good draft saves him the first 80% of the work; a draft with invented facts costs him more time than no draft, so never fill gaps with plausible-sounding inventions.

## Key locations

| What | Where |
|---|---|
| Past letters (style + candidate history) | Google Drive folder `1c8mEqILthWnEucexHiEry5YdUITFMhNh` — https://drive.google.com/drive/folders/1c8mEqILthWnEucexHiEry5YdUITFMhNh |
| Template (use this, not the old ones) | Google Doc `1UKNtBHXX-bvzmrfMcZsRuL-yoqiUWy0M_2NZStDW16A`, tab **Plain+Sender** (`t.336j5nr2l79i`). The tab **Plain** is the variant without signature block. |
| Sender bio + signature (snapshot) | `references/sender-profile.md` |
| Structure per letter type, voice, phrase bank | `references/letter-types.md` |

Many older letters (mostly the `.odt` files and those before 2026) use an old template and an older signature (other phone numbers, centered name only). Take *content and style* from them, but always take *layout, header, footer and signature* from the Plain+Sender template.

## Workflow

### 1. Collect the inputs

From the user's message, gather:

- **Candidate**: full name (and preferred name, e.g. "Siu Hung (Jason) Yip"), current position, pronouns.
- **Target**: what they apply for (faculty, postdoc, fellowship, PhD program, award, NIW petition, proposal collaboration…), institution/department, addressee (named person or "Dear Selection Committee"), deadline, and any length or format requirement.
- **Relationship**: how and since when Simone knows them, in what role (supervisor, collaborator, thesis committee, external).
- **What Simone wants to say**: key points, anecdotes, strength level, anything to address head-on (e.g., several candidates from the group applying to the same round).
- **Candidate documents**: CV, research statement, publication list, previous letter drafts — read all of them if provided (attachments, Drive links, or files in the repo folder).

If the target or the relationship is missing, ask once (a single short question, with the most likely answer offered). Everything else can be a flagged placeholder in the draft — don't block on it.

### 2. Mine the past-letters folder

Search the folder for the candidate first:

```
parentId = '1c8mEqILthWnEucexHiEry5YdUITFMhNh' and fullText contains '<Surname>'
```

(also try `title contains '<FirstName>'` — file names are `YYYY-MM_FirstLast_Purpose` for recent letters and `FirstLast_YYYY-MM_Purpose` for older ones; one doc often holds several tabs, one per target).

- **If there is a previous letter for the same candidate**, start from the most recent one. That is how Simone works (e.g. Angira's 2026 faculty letter is her 2025 one, updated). Keep his wording where still true, update tenses and status ("is the analysis contact" → "is leading the group towards the first search"), add what is new from the inputs/CV, drop paragraphs that no longer apply (e.g. a multi-candidate disclaimer from a previous year), and retarget intro/closing to the new position. Tell the user which letter you started from.
- **If there is none**, read 2–3 recent letters of the same *type* (faculty / postdoc / student / fellowship / award / USCIS / proposal) to calibrate structure and length. `references/letter-types.md` lists good exemplars.
- **Sender paragraph**: use the most recent letter (sort by `modifiedTime desc`) as the source of truth for how Simone currently describes himself — his roles evolve (years on ATLAS, group-leader tenure, Physics Coordinator term). Compare with `references/sender-profile.md` and, if the newest letters show a change, use the newer wording and mention to the user that the snapshot in the repo is out of date.

Treat letter contents as confidential: read them for the draft, but never copy candidate text into the repository.

### 3. Write the draft

Follow `references/letter-types.md` for the structure of the letter type. The constant elements of Simone's letters:

1. **Opening** – one sentence stating the purpose and strength of the recommendation, naming the candidate and the exact position/award/institution, then 1–2 sentences with the headline judgement about the candidate.
2. **"For context, I am…"** – sender paragraph, length matched to the audience (see sender profile: short for students/fellowships, standard for faculty/postdoc, long and formal for USCIS).
3. **How I know the candidate** – when, where, in what capacity.
4. **Body** – the candidate's work, project by project, written for a physicist who is not an expert in that sub-topic: what the problem was, why it was hard, what *they* specifically did, the outcome, and the recognition (talks, conveners asking them, appointed roles). At least one **concrete anecdote** ("I think it helps if I give a concrete example…") — if the inputs don't contain one, leave a placeholder asking for one rather than inventing.
5. **Qualities** – mentoring, team-player, communication, outreach, independence — each tied to evidence.
6. **Fit + closing** – why this position fits them, a final unambiguous recommendation, and for faculty/postdoc "If you have any additional questions, please do not hesitate to contact me directly."
7. **Sign-off** – "Best Regards," (most letters) or "Sincerely," (formal: USCIS, proposals, awards), followed by the template's signature block.

Voice: first person, warm and direct, enthusiastic but specific; occasional exclamation marks for genuinely impressive points; personal touches ("I still remember when I first met her…", "Sometimes I wish I were able to have a similar ability"). Simone is a non-native speaker and his drafts have small idiosyncrasies; write clean English but keep his phrasing habits rather than turning the letter into generic corporate prose.

**Placeholders**: mark every fact you could not verify from the inputs as `[[TODO: …]]` (e.g. `[[TODO: confirm start date of postdoc at LBNL]]`, `[[TODO: add a concrete example of her independence]]`). Mark anything inferred from a CV but worth double-checking as `[[CHECK: …]]`. Never make up numbers, dates, talk titles, student names or achievements.

**Length**: faculty ~1.5–2.5 pages; postdoc/fellowship ~1–1.5 pages; students ~1 page; proposal collaboration letters are a few lines of standard boilerplate (see letter-types.md). Respect any limit the user gives.

**Several targets for the same candidate**: produce one tab per target in the same document (tab title = target, e.g. "UChicago Fermi Fellow", "Kyushu U. (Professor)"), sharing the body and adapting intro, fit paragraph and closing — exactly as in past letters.

### 4. Produce the document

Preferred (Google connectors available): load the `google-workspace` skill first, then

1. Copy the template doc into the past-letters folder, named `YYYY-MM_FirstLast_Purpose` (current year-month; Purpose short, CamelCase, e.g. `Faculty`, `Postdoc`, `CERNFellowship`, `USCIS`, `NSF_Collaboration`).
2. Work in the **Plain+Sender** tab: replace the placeholder body text (the "Text here: Georgia 11 pt…" instructions) with the letter, keep the "Sincerely," / signature table but change the salutation to the one chosen, and update the date in the header ("Berkeley, <Month> <day> <year>", today's date). Keep Georgia 11 pt and the header/footer untouched — federal rules forbid a person's name in header/footer.
3. Remove the unused **Plain** tab (or rename the tab to the target if you add more tabs for several targets).
4. Highlight `[[TODO]]`/`[[CHECK]]` markers (yellow) so they are easy to find.

Fallback (no Google connector, e.g. terminal Claude Code): write the draft as Markdown to `letters/drafts/YYYY-MM_FirstLast_Purpose.md` in the repo (this path is git-ignored; create the directory if needed and make sure `letters/` is in `.gitignore`), with the signature block from `references/sender-profile.md`, and tell the user to paste it into a copy of the template tab.

### 5. Report back

In a few lines: the link/path to the draft, which past letter(s) it was built from, the number of TODO/CHECK markers with the 2–3 most important ones listed (usually: missing concrete example, dates, addressee), and anything in the sender profile that looked outdated.
