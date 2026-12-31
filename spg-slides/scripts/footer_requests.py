"""Make the Slides API requests that set the footer of an existing deck.

The footer (name, event, date) is three text boxes on the master and on each
content layout, not on the slides. This finds them by position, whatever text
they hold, so it works on a copied template and on an old deck being reused.

  1. read_presentation, saved to a file, with fields
     ["revisionId,masters(objectId,pageElements(objectId,transform,shape(placeholder.type,text.textElements.textRun.content))),
       layouts(objectId,pageElements(objectId,transform,shape(placeholder.type,text.textElements.textRun.content)))"]
  2. python footer_requests.py <saved.json> --event "DIS 2027" --date "26 March 2027" [--name "S. Pagan Griso"]
  3. Pass the printed "requests" and "requiredRevisionId" to update_presentation.
  4. Update date and event on the title slide as well: this does not touch slides.
"""
import argparse
import json

ap = argparse.ArgumentParser()
ap.add_argument("source")
ap.add_argument("--event", required=True)
ap.add_argument("--date", required=True)
ap.add_argument("--name", default="Simone Pagan Griso")
a = ap.parse_args()

with open(a.source) as f:
    d = json.load(f)
d = d.get("content", d)
swaps, pages = {}, 0
for page in d.get("masters", []) + d.get("layouts", []):
    boxes = []
    for el in page.get("pageElements", []):
        sh, tr = el.get("shape", {}), el.get("transform", {})
        text = "".join(t.get("textRun", {}).get("content", "")
                       for t in sh.get("text", {}).get("textElements", []))
        if "placeholder" not in sh and tr.get("translateY", 0) > 5.2 * 914400 and text.strip():
            boxes.append((tr.get("translateX", 0), el["objectId"], text.strip()))
    if len(boxes) != 3:
        continue
    pages += 1
    for (_, _, old), new in zip(sorted(boxes), (a.name, a.event, a.date)):
        if old != new:
            swaps.setdefault((old, new), []).append(page["objectId"])
# replaceAllText keeps the style; pageObjectIds restricts it to master and
# layouts, so the same words on the slides are left alone.
reqs = [{"replaceAllText": {"containsText": {"text": old, "matchCase": True},
                            "replaceText": new, "pageObjectIds": ids}}
        for (old, new), ids in swaps.items()]
if not pages:
    raise SystemExit("no footer found: this deck is not on one of the LBL-ATLAS templates")
print(json.dumps({"requiredRevisionId": d.get("revisionId"), "requests": reqs}))
