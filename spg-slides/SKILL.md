---
name: spg-slides
description: Build and edit Simone Pagan Griso's presentations in his own style on his LBL-ATLAS Google Slides templates (teal for Physics Coordination and reports, navy for internal research reports, ATLAS blue for conferences and seminars). Use whenever Simone asks for slides, a deck, a talk, a seminar, a conference presentation, a group-meeting or status report, or slides summarising a paper, note, conference or analysis, and also to add, restyle or fix slides in one of his existing decks, even if he only says "make me a few slides on X for Tuesday". Prefer it over generic slide skills for his talks.
---

# Simone's slides

Produce a **first version Simone can edit in Google Slides**: his structure, his level of text, his template. The physics content comes from the material he provides. A gap he can see (`TODO`) is cheap; an invented number, result or citation on a slide is not.

Read `references/style.md` before writing any slide text: it holds the structure for each type of talk and the way he writes. Read `references/templates.md` before building, and `references/google-slides.md` before touching a deck in Drive.

## 1. Settle four things

| | How to decide |
|---|---|
| **Type of talk** | *Informal* (group meeting, status, kick-off, summary; 10–20 min), *conference* (10–20 min), *seminar* (colloquium, RPM; ~45 min or more), or *PC / report*. Infer it from the meeting name and duration. |
| **Template** | `pc`: anything he presents as ATLAS Physics Coordinator, and organisational or status reports. `research`: internal reports on other research topics. `conference`: conferences and seminars, unless they are on Physics Coordination matters (then `pc`). |
| **Date and event** | Mandatory: they go in the footer of every slide and on the title slide. Take them from the request, the agenda or his calendar if available. If one cannot be found, ask; if he is not there to answer, use "TODO event" / "TODO date" and report it. |
| **Source material** | Paper, note, plots, previous deck, or notes in the message. |

Ask at most one short question, and only if the type or the source material cannot be inferred. Put a visible `TODO` for anything else that is missing.

## 2. Collect the material

1. Read the source itself and take numbers from it verbatim. Prefer its original figure files over screenshots.
2. **Look for a previous deck on the same topic** (folder map in `references/templates.md`). He reuses and updates slides heavily, in particular for seminars and backup. Say which deck you took what from.
3. If the figures or numbers may be older than the latest results available, say so instead of silently presenting the old story.
4. **Check what may be shown.** Plots marked "ATLAS Internal", and results still in approval, are for ATLAS-only meetings. For a conference, seminar or any non-ATLAS audience use only public results (papers, CONF/PUB notes, public pages) and list for Simone anything you left out or could not verify. Conference talks carry "on behalf of the ATLAS Collaboration" (or IMCC) under his name when he is representing it.

## 3. Outline first

Write the list of slide titles with one line of content each, following the talk type in `references/style.md`, and check the number of slides against the duration. For a seminar or anything above ~15 slides show him the outline before building, unless he asked you to go straight ahead. For short talks just build.

## 4. Build

**New deck**: build a .pptx with `scripts/deck_builder.py` (the module docstring is the API), then upload it with Drive `create_file`, which converts it to Google Slides. Figures are embedded directly this way.

**Existing deck, or any revision after the first upload**: edit in place with the Slides API, so that link and comments survive. Never rebuild a deck he already has open.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
from deck_builder import *
d = Deck("research",   # or "pc", "conference"
         footer="S. Pagan Griso", event="LBL-ATLAS Weekly Meeting", date="3 February 2027")
```

**Footer.** `Deck(...)` writes name, event and date on every slide and refuses to run without event and date. For a deck made any other way (copy of a template, or an old talk reused for a new event) run `scripts/footer_requests.py` and apply its output, and update the title slide too. Check footer *and* title slide in the render: the event and date of a previous talk must not survive.

Before saving, print `d.lint()` and fix what it reports. Needs `python-pptx`, `pillow`; the render check needs `pymupdf`.

File name and location: `YYYY-MM-DD_Topic`, in the folder given by the map in `references/templates.md`. If no Google connector is available, deliver the .pptx and tell him to open it from Drive with Google Slides.

## 5. Look at it

Export the uploaded deck as PDF, then:

```
python <skill>/scripts/render_check.py <export.pdf or .json> <outdir>
```

Read every contact sheet. Look for text running into the footer band, text touching a figure, unreadable axis labels, three similar bullet slides in a row, and slides that need more than a minute to read. Fix, re-render the changed pages, look again.

## 6. Report back

In a few lines: the link, the template and talk type used, which older decks were reused, the `TODO`s left (missing figures first), and anything about public/internal status he has to confirm.

## Never

- Invent results, numbers, references, names of contributors, or quotes.
- Redraw or recolour a published plot. Place it as is, with its reference.
- Deliver a deck whose footer still shows sample text or a previous event.
- Commit talks, internal plots or internal results to this repository.
