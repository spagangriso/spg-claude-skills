# How Simone structures and writes a talk

Distilled from his decks of 2024–2026 (examples at the end). The older decks use older looks: take *structure and wording* from them, *layout and colours* only from the current templates.

## Common to all his talks

- **Label titles**, short, bold, one line: "Displaced Vertices", "Background Estimation", "Key Challenges". The finding goes in the body, not in the title.
- **Questions as titles** when a slide opens a topic: "What's SUEP?", "How to make muons collide at high energy", "Why a Tracking-CP Paper?".
- **Same title on consecutive slides** when a topic needs more than one, instead of forcing new titles. Two-step titles are common too: "Muon Cooling: in theory" / "Muon Cooling: experimentally".
- **Figure-driven.** Most slides are one or two plots, a diagram or a table, with a few short lines next to or above them. Bullet-only slides are for opening remarks and conclusions.
- **Statement, then bullets.** His most typical text pattern is a plain sentence without bullet, followed by one to three bullets supporting it, and a blank line before the next group:

      Won't lead to a reconstructed track
        ● wrong bending plane
      (blank)
      Identify signal events using anomalous activity on the Pixel detector

  In the builder: level 0 is the statement, 1 the bullet, 2 the (rare) sub-bullet.
- **Fragments, not prose.** Bullets of about 3–12 words, lower case at the start is fine under a statement, no full stop. Usual shorthand: "w/", "e.g.", "~", "→", "x-section", "BR".
- **Emphasis is sparse**: bold or colour on the two or three words that matter in a slide.
- **References and credits on the slide**: linked arXiv/paper ID near the title or the plot, and the name of the person whose slide, plot or work it is ("Courtesy of …", or just the name, top right).
- **Tags on figures**: small boxes such as "NEW", "e.g. muon collider", arrows, and red frames pointing at the part being discussed.
- **One-line message in a box** when a slide has a number to remember ("Roughly 50-100 TeV pp ⇔ 3-10 TeV μμ").
- **Conclusions**: 3–5 points, each a full statement with one bullet on what comes next, often closed by an upbeat line ("It's a new, very exciting prospect for young scientists…").
- **Backup** divider, then all the detail that was cut. Good backup is part of the deliverable.
- **Build-up**: he repeats a slide while adding one element at a time (diagram pieces, a highlighted table row). Use it for one key diagram or table per talk, not more. Duplicated slides do not count as extra slides for the timing.

## Voice

Direct, positive, slightly informal; first person plural for the group, singular for his own opinion ("my personal take", "bias alert!"). An occasional exclamation mark or ":-)" in internal talks, rarely at conferences. Honest about limits and problems: "no showstopper found, but a significant R&D program is required".

He is not a native speaker: write correct English, but keep it simple and spoken. Avoid polished corporate wording ("leverage", "unprecedented", "cutting-edge", "robust framework") and avoid three-item slogans.

## Amount of text

Median words per slide, everything on the slide included:

| Talk | Median | Comfortable range |
|---|---|---|
| Informal | ~30 | 10–100 |
| Conference | ~50 | 25–70 |
| Seminar | ~45 | 5–90 |
| PC / report | 35–130 | see below |

`lint()` warns above 130. If a slide goes over the range, split it or move detail to backup before reducing the font.

## Structure by type

### Informal, internal (10–20 min; 12–20 slides, or 1–2 for a kick-off)

Audience: colleagues who know the field. Low ceremony.

1. Title: topic, name, date, meeting. A nickname or a status line is welcome ("– Now in ATLAS Circulation –").
2. Context in one or two slides: why this, what is it. No outline.
3. The work itself in logical order. For an analysis: signal model → signature → selection → key observables → regions → background estimate → results → comparison with others.
4. What is open or worrying, said plainly.
5. Conclusions with status and next steps.
6. Short backup.

*Conference or workshop summary*: a couple of slides with general impressions, then one block per topic with a few favourites, crediting each speaker. Say that it is a selection.

*Kick-off or expression of interest*: a single dense slide. One statement of interest, then two columns (expertise and person-power; interests).

*Group overview* (e.g. annual meeting): start from the global picture, then one build-up diagram of what the group does, then one slide per activity with the names of the people involved in the top right corner. Close with how to get involved and a timeline.

### Conference (10–20 min; 15–20 content slides, up to ~24 for 20+ min)

Audience: particle physicists, not experts of the sub-topic.

1. Title with "on behalf of …", place, conference.
2. Define the words of the title, or set the scope; point to related talks in the same session.
3. Motivation (1–2 slides), then experimental approach or key challenges.
4. One result or concept per 1–2 slides: what is targeted, what is special in the method, the result plot. Always give dataset/luminosity and reference. Repeat a small icon or cartoon on each slide if it helps the audience locate the topic.
5. Complementarity, gaps, or connection back to the physics case.
6. Conclusions.
7. Backup of comparable length.

No outline slide.

### Seminar (45 min or more; 40–45 slides, plus a large backup)

Audience: mixed, down to students. Tell a story, start much further back.

1. Title, often with a full-height picture on one side (`title_slide(alt=True)`).
2. A one-slide hook, or news that makes the topic timely.
3. **A navigation slide with 3–4 parts, repeated before each part** with the current one framed. His latest form is a row of large icons with one or two words each, "Why", "How", "When, Where" (`parts()`), shown once in full right after the title. For a more technical audience, a plain list (`outline()`) also works.
4. First part for everybody, and the longest (about 25 of 43 slides at UChicago): what particle physics is after, how we got here, what a collider does, what we do not know. Pictures and analogies, few words. Introduce the main character of the talk as such ("Let me introduce the Muon").
   - **Locator graphic**: one drawing that lists the big questions, shown full size once, then small in the top left corner of the following slides with the current item highlighted.
   - **Reach the topic by argument**: explain the standard way first, show where it hits a wall, then present the subject as the way out ("We've been doing pretty well so far without it").
5. Technical parts: one idea per slide, simple formula or cartoon first, real plot after. For a machine or a chain, show the whole scheme once, then "Step 1", "Step 2", "Step 3" with the same scheme faded and the current piece marked.
6. One selected example in depth (usually tracking) rather than all sub-systems.
7. Practical part: timeline, organisation, who is involved, how to join, with **one slide on the host institution's involvement**. Ask him for names and activities if they are not in the material.
8. Conclusions: one statement per part, next to the same icons used for navigation, then the boxed upbeat line (`conclusions(points, closing, icons)`).
9. Backup of 25–50 slides, mostly reused from earlier talks.

### PC / report (teal template)

Two sub-types:

- **Report or outlook** (collaboration week, workshop): figure-driven like a conference talk, with grouped cards, status tables per group (CP group / status / target date) and an explicit message to the audience at the end of a block ("Please engage and bring your point of view!"). ~35–60 words per slide, tables excepted.
- **Reference-style introduction** (e.g. induction day), also meant to be read afterwards: up to ~130 words, bold group headings with bullets, cards for structures and processes, links to internal pages, one coloured closing line per slide.

Neutral on people and groups: report status and requests, not judgements. Acronyms are fine for collaboration members, spell them out for newcomers.

## Where the examples are

Search these titles in his talks folder (ids in `templates.md`) and look at the one closest to the request before outlining:

| Type | Decks |
|---|---|
| Informal | `2026-02-03_SUEP`, `2026-01-13_TrackingPaper`, `2026-01-15_FutureColliders`, `2026-05-26_LHCP2026`, `2026-09-24_LBNL_DisappearingTrackKickoff` |
| Conference | `2025-03_spagan_LLP`, `spagan_DIS_MuonCollider_2025-03`, `spagan_MuColl_2024-11_CPAD` |
| Seminar | `2025-11-13_UChicago-MuonCollider v2`, `2025-03-03_UCB-Colloquim-MuonCollider v2`, `2024-10-03_RPM-MuonCollider` |
| PC / report | `spagangriso_physics-outlook`, `2026-11-16_PC-InductionDay (LBL-ATLAS template)` |

The two muon-collider seminars and the outlook talk are too large for Drive's export; use thumbnails or a masked `read_presentation` for those.
