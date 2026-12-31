# Templates, layouts, folders

## The three templates

Same layouts and geometry, different theme colours. The bundled .pptx files are exports of the Google Slides originals.

| Key | File | Google Slides original | Use |
|---|---|---|---|
| `pc` | `assets/template-pc.pptx` | `2026_LBL-ATLAS_PC`, id `1T2Nssp3qPAZV_SGQsZ8R6pmLP5RQkrelUdyJdweDtS0` | Physics Coordination, reports |
| `research` | `assets/template-research.pptx` | `2026_LBL_Research`, id `1WDFz_gvQXJ8RhacFDExYbha5Wb6slBlXaXeQagCbaBE` | internal reports on other research |
| `conference` | `assets/template-conference.pptx` | `2026_LBL-ATLAS_Conference`, id `19r1cO2Mw5jLoUJ2_VLKpCRHZIiTFv5qlegv4phyAySA` | conferences and seminars not on Physics Coordination |

If Simone changes an original, export it again (Drive `download_file_content`, pptx mime type) over the bundled file and re-check the layout order below.

| Role (builder name) | Theme slot | `pc` | `research` | `conference` |
|---|---|---|---|---|
| `DARK`: titles | dk2 | `01313C` | `0A1F44` | `0B2E4A` |
| `MAIN`: rules, footer band, emphasis | lt2 | `007681` | `14387F` | `0A6FAA` |
| `PALE`: cards, title background | accent1 | `E2FDFF` | `E8F0FC` | `E7F3FA` |
| `GREY`: captions, credits | accent2 | `64666A` | `5B6475` | `63666A` |
| `ACC1` | accent4 | `73B865` green | `F2A516` amber | `D57800` orange |
| `ACC2` | accent5 | `4F3B81` purple | `2E9BD6` sky | `4298B5` light blue |
| `ACC3`: pointing at things, TODOs | accent6 | `6A0E41` burgundy | `D9482B` coral | `E04E39` red |

Use the builder names, never hex values: they follow the template. Do not use the `tx2`/`bg2` names, the templates' colour map swaps them. The `conference` accents are Berkeley Lab secondary colours; its main colour is the official ATLAS blue (`0B80C3`) darkened, so that white footer text stays readable.
Green, amber, orange, sky and light blue are too light for text on white: use them for fills, tags and borders. One accent per slide is normally enough.

## Layouts, in .pptx order

| Index | Name in Google Slides | Builder call |
|---|---|---|
| 0 | Title | `title_slide()` |
| 1 | Alt Title (left-aligned, right panel free for a picture) | `title_slide(alt=True)` |
| 2 | Subtitle | `section()`, `backup()` |
| 3 | Title, Content 1 | `content()`, `outline()` |
| 4 | Title, Bullets | – |
| 5 | Just content (footer, no title) | `parts()` without a title |

The page is 10 × 5.625 in. Title band down to 0.73, footer band from 5.38; keep content within x 0.2–9.8 and y 0.85–5.25.

**Logos** (Berkeley Lab left, ATLAS right) sit on the title layouts. Pass `atlas_logo=False` for work that is not ATLAS, e.g. muon collider.

**Footer**: every template has the same one: name, event, date, page number. The first three are text boxes on the *master and on each content layout*, not on the slides. The builder replaces all of them; `scripts/footer_requests.py` does it for a deck already in Google Slides. Never cover it with text boxes on the slides or change only one layout: the old text stays underneath and shows up in the PDF. Title and section slides carry only the coloured band.
With a co-presenter: `footer="S. Pagan Griso, A. Coauthor"`.

## Type sizes

Helvetica Neue throughout (embedded in the template; Google Slides has it).

| Element | Size |
|---|---|
| Talk title | 29 |
| Slide title | 26, shrinks to 20 for long ones |
| Main text | 16 (18 for sparse slides and conclusions; 14 minimum) |
| Cards | 13–15, title one point larger |
| Tables | 11–12 |
| Labels, credits, captions | 10–12 |

Title slides: name as "Simone PAGAN GRISO", date as "July 28th, 2026". Footer date as "28 July 2026".

## Layout recipes

- **Text + plot**: `text` at x 0.2, w 4.4; `picture` at x 4.8, w 5.0.
- **Statement + two plots**: `text` with one or two lines at the top (h ~0.8), two `picture` boxes of w 4.7 below.
- **Two or three topics**: `cards` across the full width, plots inside the cards if needed.
- **Process or structure**: `flow`, with the step under discussion in `active`.
- **Status**: `table` with groups as rows, `highlight` on the row being discussed.
- **Something missing**: `missing_figure`, never a stand-in plot.

Vary them: no more than two consecutive slides with the same recipe, build-ups excepted.

## Folders

Everything is under `11xcoeDjWUTSsWCbB1e59TZPieRsgi7mT` (his talks folder):

| Folder | Id | What goes there |
|---|---|---|
| Physics Coordination | `1jMpmQlwH8oexDyd9KTN6a02v860OMh4l` | PC talks |
| ATLAS-Internal | `1e3vyKzJHcox-KB24RoZseNF_zmnd8dFE` | ATLAS meetings (subfolders by topic) |
| Conf and Seminars | `1eM4KqATEOpQ3vFzNxOl7JRqSxasb3v05` | conferences, workshops, outside seminars |
| LBNL | `11FukB1UUzvhvMRyE5sefee59g6h23OjZ` | group meetings, RPM, division |

Names are `YYYY-MM-DD_Topic` (or `YYYY-MM_Topic`). A talk with supporting files gets a subfolder with the same name.
Drive `search_files` returns short pages: follow `nextPageToken` until it is empty.
