"""Builds the bug bash page: one HTML file that shows one screen at a time.

    python3 -I build_page.py <page-data.json> <page.html>

The build-board skill writes the page data file, then runs this script. The
data file's fields are described in README.md in this folder. The look comes
from base.css in this folder. The script reads nothing else.

Screens, in order: Start, Setup (step 1 of 3), Recording what you find
(step 2 of 3), Feature flags and permissions (step 3 of 3), one screen per
feature, and Risks. Each screen has its own address, such as #setup, so a
link can open one screen.
"""
import html
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
THEME_KEY = "bug-bash-page-theme"

EXTRA_CSS = """
  /* ---------- Bug bash screens ---------- */
  .built { color: var(--muted); margin: 0 0 1rem; }
  .cards.features .card { display: block; text-decoration: none; color: var(--ink); border-top: 7px solid var(--accent); }
  .cards.features .card:hover, .cards.features .card:focus-visible { border-color: var(--accent); outline: none; background: var(--pic-hot); }
  .cards.features .card h3 { margin: 0 0 0.3rem; color: var(--strong); font-size: 1.1rem; }
  .card h3 { margin: 0 0 0.4rem; color: var(--strong); font-size: 1.02rem; line-height: 1.35; }
  .card ul { margin: 0.3rem 0 0; padding-left: 1.2rem; }
  .card a, .side a { overflow-wrap: anywhere; }
  .card li { margin: 0.25rem 0; }
  .card.note { border-top: 7px solid var(--accent); }
  .story h3 a { color: var(--strong); }
  .kind { color: var(--muted); font-weight: 400; }
  .boardlink { display: inline-block; background: var(--accent); color: var(--on-accent); font-weight: 700; text-decoration: none; padding: 0.45rem 1rem; margin-top: 0.3rem; }
  .boardlink:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  .side ul { margin: 0.3rem 0 0; padding-left: 1.2rem; }
  .side li { margin: 0.35rem 0; }
  .stories { display: grid; gap: 1rem; }
  ol.gates li, ul.plain li { margin: 0.45rem 0; }
  .prose ul, .prose ol { padding-left: 1.3rem; }
  .risklist { list-style: none; padding: 0; margin: 1rem 0; max-width: 56rem; }
  .risklist li { background: var(--card); border-left: 4px solid var(--accent); padding: 0.6rem 0.9rem; margin: 0 0 0.5rem; }
  .risklist .chips { margin-top: 0.35rem; }
  h2 .g, h3 .g, .sections .g { margin-right: 0.4em; font-size: 1.15em; vertical-align: -0.08em; }
  .chip .g { margin-right: 0.25em; }
  .risklist .chip { padding-left: 0.3rem; padding-right: 0.3rem; }
  .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
  .group-label { font-weight: 700; color: var(--muted); margin: 1.4rem 0 0.4rem; }
  .featbar { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0.8rem 1.5rem; background: var(--card); border: 2px solid var(--line); padding: 0.8rem 1.1rem; margin: 0.4rem 0 1.4rem; }
  .featbar .bugs { flex: 1 1 24rem; }
  .featbar .bugs b { color: var(--strong); margin-right: 0.4rem; }
  .featbar ul { margin: 0.2rem 0 0; padding-left: 1.3rem; }
  .featbar li { margin: 0.2rem 0; }
  .risklist .chips { display: grid; grid-template-columns: repeat(var(--feature-count, 6), minmax(0, 1fr)); gap: 0.4rem; }
  .risklist .chip { text-align: center; overflow-wrap: anywhere; }
  .chip.off { text-decoration: line-through; color: var(--muted); opacity: 0.6; }
  .fp li { margin: 0.45rem 0; }
  /* Setup: short groups flattened into labeled lines, long groups in wide boxes */
  .flatbar { background: var(--card); border: 2px solid var(--line); padding: 0.7rem 1.1rem; margin: 1rem 0; }
  .flatbar p { margin: 0.3rem 0; }
  .flatbar b.lbl { color: var(--strong); margin-right: 0.3rem; }
  .balcols { display: grid; grid-template-columns: repeat(var(--cols, 2), minmax(0, 1fr)); gap: 1rem; align-items: start; margin: 1rem 0; }
  .balcols .col { display: flex; flex-direction: column; gap: 1rem; min-width: 0; }
  .balcols.storyboxes .card { border-top: 7px solid var(--accent); }
  /* Story boxes close in size: every box the same size, and a last box left
     over from the rows goes across the full width */
  .evenboxes { display: grid; grid-template-columns: repeat(var(--cols, 2), minmax(0, 1fr)); grid-auto-rows: 1fr; gap: 1rem; margin: 1rem 0; }
  .evenboxes .card, .lastbox .card { border-top: 7px solid var(--accent); }
  .evenboxes + .lastbox { margin-top: 0; }
  .lastbox { margin: 1rem 0; }
  @media (max-width: 1200px) { .balcols, .evenboxes { --cols: 2 !important; } }
  @media (max-width: 900px) { .balcols, .evenboxes { grid-template-columns: 1fr; } .evenboxes { grid-auto-rows: auto; } }
  /* Feature screens: the buttons, and the yellow bar when there are open bugs */
  :root { --bugs-bg: #fff6b6; --bugs-line: #b89b00; }
  :root[data-theme="dark"] { --bugs-bg: #453b00; --bugs-line: #d9bf3f; }
  @media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --bugs-bg: #453b00; --bugs-line: #d9bf3f; } }
  /* The top row of every screen: its label on the left, and the board button
     in the upper right corner, in the same spot on every screen */
  .toprow { display: flex; flex-wrap: wrap; align-items: flex-start; justify-content: space-between; gap: 0.6rem 1.5rem; }
  .topbtns { display: flex; flex-wrap: wrap; gap: 0.8rem; margin: 0 0 1rem auto; }
  .topbtns .boardlink { margin-top: 0; }
  .risksbtn { font: inherit; font-weight: 700; background: var(--card); color: var(--accent); border: 2px solid var(--accent); padding: calc(0.45rem - 2px) 1rem; cursor: pointer; }
  .risksbtn:focus-visible, .risklist button.chip:focus-visible, .riskpanel button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
  .featbar.hasbugs { background: var(--bugs-bg); border-color: var(--bugs-line); }
  .risklist button.chip { font: inherit; font-size: 0.92rem; color: var(--accent); text-decoration: underline; cursor: pointer; }
  .risklist button.chip[aria-expanded="true"] { background: var(--accent-soft); border-color: var(--accent); font-weight: 700; }
  /* The risks panel, on top of the right side of the screen, between the
     buttons and the bottom tabs. Nothing under it moves. */
  .riskpanel { position: fixed; top: var(--panel-top, 0px); right: 0; bottom: var(--nav-h, 4rem); width: min(27rem, 100vw); overflow-y: auto; background: var(--card); border-left: 4px solid var(--accent); padding: 1.2rem 1.3rem 1.6rem; z-index: 6; box-shadow: -6px 0 18px rgba(0, 0, 0, 0.18); }
  .riskpanel[hidden] { display: none; }
  .riskpanel .panelhead { display: flex; align-items: flex-start; justify-content: space-between; gap: 1rem; }
  .riskpanel h2 { font-size: 1.3rem; margin: 0; }
  .riskpanel .closebtn { font: inherit; font-size: 0.95rem; background: var(--card); color: var(--strong); border: 1px solid var(--line-strong); padding: 0.2rem 0.8rem; cursor: pointer; flex: none; }
  .riskpanel h3 { color: var(--strong); margin: 1rem 0 0.2rem; }
  .riskpanel ul { margin: 0.2rem 0 0; padding-left: 1.2rem; }
  .riskpanel li { margin: 0.35rem 0; }
  @keyframes slide-in { from { transform: translateX(100%); } to { transform: none; } }
  .riskpanel { animation: slide-in 0.18s ease-out; }
  @media (prefers-reduced-motion: reduce) { .riskpanel { animation: none; } }
  @media print { .riskpanel { display: none; } }
"""

THEME_SCRIPT = """<script>
  /* Theme: Light, Dark or System. A saved Light or Dark pick is applied before the page draws. */
  try { const t = localStorage.getItem("%s"); document.documentElement.dataset.theme = (t === "light" || t === "dark") ? t : "system"; } catch (e) { document.documentElement.dataset.theme = "system"; }
</script>""" % THEME_KEY

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&family=Roboto+Mono:wght@400;500&family=Merriweather:wght@400;700&display=swap" rel="stylesheet">'


def esc(s):
    return html.escape(s or "", quote=True)


def need(d, key, where):
    if key not in d:
        sys.exit(f"Page data is missing '{key}' in {where}.")
    return d[key]


def icon_span(f):
    return f'<span class="g" aria-hidden="true">{f["icon"]}</span> ' if f.get("icon") else ""


def screen(sid, tab, title, body="", icon=""):
    return {"id": sid, "tab": tab, "title": title, "html": body, "icon": icon}


def bullets(items):
    return "<ul>" + "".join(f"<li>{t}</li>" for t in items) + "</ul>" if items else ""


SHORT_TEXT = 160  # about 2 lines in a box: a group this short is flattened


def is_short(group):
    """A setup group of 1 or 2 items whose text, without tags, is 2 lines or less."""
    items = group.get("items", [])
    text = " ".join(re.sub(r"<[^>]+>", "", i) for i in items)
    return 0 < len(items) <= 2 and len(text) <= SHORT_TEXT


def flat_line(group):
    """One labeled line. A single item that opens with its own bold label keeps
    that label in place of the group's heading, so the line isn't labeled twice."""
    items = group["items"]
    if len(items) == 1 and re.match(r"\s*<b>[^<]*:</b>", items[0]):
        labeled = items[0].replace("<b>", '<b class="lbl">', 1)
        return f"<p>{labeled}</p>"
    return f'<p><b class="lbl">{esc(group["heading"])}:</b> {" ".join(items)}</p>'


def text_size(fragment):
    """A box's rough height in lines of text, in a column half the page wide:
    each paragraph, list item and heading wraps at about 62 characters, and a
    small amount for the space around each one."""
    parts = re.split(r"</?(?:li|p|h3|ul|div)[^>]*>", fragment)
    lines = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in parts]
    return 2 + sum(-(-len(x) // 62) + 0.25 for x in lines if x)


def balanced_columns(boxes, ncols, extra_class=""):
    """Boxes whose order doesn't matter, packed into ncols columns so the
    columns end near the same height. With 10 boxes or fewer, every way to
    share them out is tried and the most even one is used. With more, the
    largest box goes first, each into the column that is shortest so far.
    Inside a column, and from column to column, the boxes keep their order in
    the data as far as the packing allows, so the first box still shows first."""
    ncols = max(1, min(ncols, len(boxes)))
    sizes = [text_size(b) for b in boxes]
    if len(boxes) <= 10:
        def unevenness(pick):
            heights = [sum(s for s, c in zip(sizes, pick) if c == n) for n in range(ncols)]
            return max(heights) - min(heights)
        pick = min(itertools.product(range(ncols), repeat=len(boxes)), key=unevenness)
    else:
        pick, heights = [0] * len(boxes), [0] * ncols
        for i in sorted(range(len(boxes)), key=lambda i: -sizes[i]):
            pick[i] = heights.index(min(heights))
            heights[pick[i]] += sizes[i]
    cols = [[i for i, c in enumerate(pick) if c == n] for n in range(ncols)]
    cols = sorted((c for c in cols if c), key=lambda c: c[0])
    inner = "".join('<div class="col">' + "".join(boxes[i] for i in c) + "</div>" for c in cols)
    return f'<div class="balcols {extra_class}" style="--cols: {len(cols)}">{inner}</div>'


def close_in_size(boxes):
    """True when the smallest box is at least 65% as tall as the largest."""
    sizes = [text_size(b) for b in boxes]
    return min(sizes) >= 0.65 * max(sizes)


def story_boxes(boxes):
    """The story boxes on a feature screen. 3 across only when the stories come
    in threes (3, 6, 9); otherwise 2 wider columns. Boxes close in size are easier
    to read when they're the same size, so they get even rows, in the order of
    the data, and a last box left over goes across the full width instead of
    leaving a blank space beside it. When the sizes differ a lot, the boxes are
    packed by size, because even rows would leave blank space in the small ones."""
    k = len(boxes)
    ncols = 3 if k % 3 == 0 else 2
    if k == 1:
        return f'<div class="lastbox">{boxes[0]}</div>'
    if not close_in_size(boxes):
        return balanced_columns(boxes, ncols, "storyboxes")
    left = k % ncols
    even, last = (boxes[:-1], boxes[-1]) if left == 1 else (boxes, None)
    out = f'<div class="evenboxes" style="--cols: {ncols}">{"".join(even)}</div>'
    return out + (f'<div class="lastbox">{last}</div>' if last else "")


def risk_list(f):
    """A feature's risks, each as a dict. A plain category name is allowed too."""
    return [r if isinstance(r, dict) else {"category": r} for r in f.get("risks", [])]


def risk_panel(f, risks):
    """What the side panel shows for one feature: each matched category, in the
    Risks screen's order, with the risks written for this feature."""
    by_cat = {r["category"]: r for r in risk_list(f)}
    out = ""
    for label, key in (("Primary focus", "primary"), ("Secondary focus", "secondary")):
        cats = [c for c in risks.get(key, []) if c in by_cat]
        if not cats:
            continue
        out += f'<p class="group-label">{label}</p>'
        for c in cats:
            r = by_cat[c]
            out += f"<h3>{esc(c)}</h3>{bullets(r.get('items', []))}"
            if r.get("more"):
                out += f'<p class="muted">More to check</p>{bullets(r["more"])}'
    return out or "<p>No risk categories matched this feature.</p>"


def full_risk_list(cats):
    """The whole risk list, each category folded until it's clicked."""
    if not cats:
        return ""
    out = '<p class="group-label">Full risk list</p>'
    for c in cats:
        applies = f'<p><b>Applies when:</b> {esc(c["applies"])}</p>' if c.get("applies") else ""
        more = f'<p class="muted">More to check</p>{bullets(c["more"])}' if c.get("more") else ""
        out += f'<details class="ref"><summary>{esc(c["category"])}</summary>{applies}{bullets(c.get("items", []))}{more}</details>'
    return out


def and_list(items):
    """Join items as "A", "A and B" or "A, B and C"."""
    items = [esc(i) for i in items]
    if len(items) < 2:
        return "".join(items)
    return ", ".join(items[:-1]) + " and " + items[-1]


def top_row(label, board_link, risks_button=""):
    """The first row of a screen: its label, then the buttons in the upper right
    corner. The board button is always last, so it stays in the same spot."""
    board = f'<a class="boardlink" href="{esc(board_link)}">Test it on the board</a>' if board_link else ""
    return (f'<div class="toprow"><p class="eyebrow">{label}</p>'
            f'<div class="topbtns">{risks_button}{board}</div></div>')


def spec_line(story):
    """The last line of a story box: the story's spec and the criteria it must pass.
    No line when the story has no spec field; "Spec: not found." when the field has no name."""
    spec = story.get("spec")
    if spec is None:
        return ""
    if not spec.get("name"):
        return '<p class="spec muted">Spec: not found.</p>'
    name = esc(spec["name"])
    if spec.get("link"):
        name = f'<a href="{esc(spec["link"])}">{name}</a>'
    criteria = spec.get("criteria") or []
    tail = f", criteria {and_list(criteria)}" if criteria else ""
    return f'<p class="spec muted">Spec: {name}{tail}.</p>'


def external_links(fragment):
    return re.sub(r'<a (class="[^"]*" )?href="(https?://[^"]+)"',
                  lambda m: f'<a {m.group(1) or ""}href="{m.group(2)}" target="_blank" rel="noopener"',
                  fragment)


def build(data):
    title = need(data, "title", "the page")
    features = need(data, "features", "the page")
    for f in features:
        for key in ("id", "short", "name", "stories"):
            need(f, key, f"feature {f.get('short') or f.get('name') or '?'}")
    screens = []
    board_url = data.get("board_url")

    # Start
    cards = "".join(
        f'<a class="card" href="#{esc(f["id"])}" data-go="{esc(f["id"])}"><h3>{icon_span(f)}{esc(f["short"])}</h3>'
        f'<p>{esc(f["name"])}' + (f' ({esc(f["number"])})' if f.get("number") else "") + "</p>"
        f'<p class="muted">Stories: {", ".join(esc(s["number"]) for s in f["stories"])}</p></a>'
        for f in features)
    screens.append(screen("start", "Start", title, f"""
      {top_row("Bug bash", board_url)}
      <h1 tabindex="-1">{esc(title)}</h1>
      <p class="built">Built {esc(need(data, "built", "the page"))}</p>
      <p class="lede">{need(data, "lede", "the page")}</p>
      <h3>Features in this bug bash</h3>
      <div class="cards features">{cards}</div>"""))

    # Setup (step 1 of 3)
    # The order of the setup groups doesn't matter, so a short group is
    # flattened into one labeled line at the top and the long groups get the
    # width: 2 wide columns, packed by size so the columns end near the same
    # height.
    setup = need(data, "setup", "the page")
    flat = [g for g in setup if is_short(g)]
    wide = [g for g in setup if not is_short(g)]
    lines = "".join(flat_line(g) for g in flat)
    boxes = [f'<div class="card"><h3>{esc(g["heading"])}</h3>{bullets(g["items"])}</div>' for g in wide]
    screens.append(screen("setup", "Setup", "Setup", f"""
      {top_row("Before you test: step 1 of 3", board_url)}
      <h2 tabindex="-1">Setup</h2>
      {f'<div class="flatbar">{lines}</div>' if flat else ""}
      {balanced_columns(boxes, 2) if wide else ""}"""))

    # Recording what you find (step 2 of 3)
    notes = "".join(
        f'<div class="card note"><h3>{esc(n["heading"])}</h3><p>{esc(n["text"])}</p></div>'
        for n in need(data, "recording", "the page"))
    screens.append(screen("recording", "Recording", "Recording what you find", f"""
      {top_row("Before you test: step 2 of 3", board_url)}
      <h2 tabindex="-1">Recording what you find</h2>
      <div class="cards">{notes}</div>"""))

    # Feature flags and permissions (step 3 of 3)
    fp = need(data, "flags_and_permissions", "the page")
    tests = "".join(f'<p>{t["lead"]}</p>{bullets(t.get("results", []))}' for t in fp.get("tests", []))
    screens.append(screen("flags", "Flags", "Feature flags and permissions", f"""
      {top_row("Before you test: step 3 of 3", board_url)}
      <h2 tabindex="-1">Feature flags and permissions</h2>
      <div class="prose fp">
        <p class="lede">{fp.get("intro", "")}</p>
        <h3>Feature flags</h3>
        {"".join(f"<p>{p}</p>" for p in fp.get("flags_summary", []))}
        {bullets(fp.get("flags", []))}
        <h3>Permissions</h3>
        {"".join(f"<p>{p}</p>" for p in fp.get("permissions_summary", []))}
        {bullets(fp.get("permissions", []))}
        {tests}
      </div>"""))

    # One screen per feature
    n = len(features)
    for i, f in enumerate(features, 1):
        f["tab"] = f'{f["short"]} [{i}/{n}]'
        bugs = f.get("bugs", [])
        bug_html = bullets([f'<a href="{esc(b["link"])}">{esc(b["number"])} {esc(b["title"])}</a>' for b in bugs]) if bugs else "None"
        stories = [
            f'<div class="card story"><h3><a href="{esc(s["link"])}">{esc(s["number"])} {esc(s["title"])}</a>'
            + (' <span class="kind">(bug)</span>' if s.get("kind") == "bug" else "")
            + f'</h3><p>{esc(s["note"])}</p>{spec_line(s)}</div>'
            for s in f["stories"]]
        risks_button = f'<button type="button" class="risksbtn" data-risks="{esc(f["id"])}" aria-expanded="false">Risks</button>'
        eyebrow = f"Feature {i}/{n}" + (f' · {esc(f["number"])}' if f.get("number") else "")
        screens.append(screen(f["id"], f["tab"], f["short"], icon=f.get("icon", ""), body=f"""
      {top_row(eyebrow, f.get("board_link") or board_url, risks_button)}
      <h2 tabindex="-1">{icon_span(f)}{esc(f["name"])}</h2>
      <div class="featbar{" hasbugs" if bugs else ""}">
        <div class="bugs"><b>Open bugs:</b> {bug_html}</div>
      </div>
      {story_boxes(stories)}"""))

    # Risk categories that matched
    risks = need(data, "risks", "the page")
    matched = {c: [f for f in features if c in [r["category"] for r in risk_list(f)]] for c in risks.get("primary", []) + risks.get("secondary", [])}

    def chip(c, f):
        if f in matched[c]:
            return f'<button type="button" class="chip" data-risks="{esc(f["id"])}" aria-expanded="false">{icon_span(f)}{esc(f["short"])}</button>'
        return f'<span class="chip off"><span class="sr">Doesn\'t apply: </span>{icon_span(f)}{esc(f["short"])}</span>'

    def items(cats):
        return "".join(
            f'<li><strong>{esc(c)}</strong><div class="chips">'
            + "".join(chip(c, f) for f in features)
            + "</div></li>" for c in cats)

    groups = ""
    if risks.get("primary"):
        groups += f'<p class="group-label">Primary focus</p><ul class="risklist">{items(risks["primary"])}</ul>'
    if risks.get("secondary"):
        groups += f'<p class="group-label">Secondary focus</p><ul class="risklist">{items(risks["secondary"])}</ul>'
    screens.append(screen("risks", "Risks", "Risk categories that matched", f"""
      {top_row("Reference", board_url)}
      <h2 tabindex="-1">Risk categories that matched</h2>
      <p class="prose">{risks.get("intro", "")}</p>
      {groups}
      {full_risk_list(risks.get("full_list"))}"""))
    panels = "\n".join(
        f'<template id="r-{esc(f["id"])}" data-title="{esc(f["short"])}" data-icon="{esc(f.get("icon"))}">{external_links(risk_panel(f, risks))}</template>'
        for f in features)

    # Links to the board and to work items open in a new tab. Links between screens don't.
    for sc in screens:
        sc["html"] = external_links(sc["html"])

    style = (HERE / "base.css").read_text()
    nav = json.dumps([{"id": s["id"], "tab": s["tab"], "title": s["title"], "icon": s["icon"]} for s in screens])
    bodies = "\n".join(f'<template id="t-{s["id"]}">{s["html"]}</template>' for s in screens)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
{THEME_SCRIPT}
<link rel="preconnect" href="https://fonts.googleapis.com">
{FONTS}
<style>{style}{EXTRA_CSS}
  :root {{ --feature-count: {n}; }}
</style>
</head>
<body>
<header class="top">
  <div class="wrap">
    <span class="pagename">{esc(title)}</span>
    <div class="theme" role="group" aria-label="Theme">
      <span class="lbl">Theme</span>
      <button type="button" data-theme="light">Light</button>
      <button type="button" data-theme="dark">Dark</button>
      <button type="button" data-theme="system">System</button>
    </div>
  </div>
</header>

<div class="frame"><main class="wrap"><div class="panel" id="main" aria-live="polite"></div></main></div>

<aside class="riskpanel" id="riskpanel" role="dialog" aria-labelledby="riskpanel-title" hidden>
  <div class="panelhead">
    <h2 id="riskpanel-title" tabindex="-1"></h2>
    <button type="button" class="closebtn" id="riskpanel-close">Close</button>
  </div>
  <div id="riskpanel-body"></div>
</aside>

<nav class="bottom" aria-label="Screens">
  <div class="wrap">
    <button class="navbtn back" id="back" type="button">Back</button>
    <div class="sections" id="sections"></div>
    <span class="count" id="count"></span>
    <button class="navbtn" id="next" type="button">Next</button>
  </div>
</nav>

{bodies}
{panels}

<script>
const SCREENS = {nav};
const PAGE = {json.dumps(title)};
const secEl = document.getElementById("sections");
SCREENS.forEach((s, i) => {{
  const b = document.createElement("button");
  b.type = "button";
  if (s.icon) {{ const g = document.createElement("span"); g.className = "g"; g.setAttribute("aria-hidden", "true"); g.textContent = s.icon + " "; b.appendChild(g); }}
  b.appendChild(document.createTextNode(s.tab));
  b.addEventListener("click", () => show(i, true));
  secEl.appendChild(b);
}});
let cur = 0;
/* The risks panel: a button with data-risks opens that feature's risks. Close,
   Escape, the same button again or another screen closes it. */
const panel = document.getElementById("riskpanel");
let opener = null;
function markOpener(id) {{
  document.querySelectorAll("#main [data-risks]").forEach(b => b.setAttribute("aria-expanded", String(b.dataset.risks === id)));
}}
function openRisks(id, from) {{
  const t = document.getElementById("r-" + id);
  if (!t) return;
  const h = document.getElementById("riskpanel-title");
  h.textContent = "";
  if (t.dataset.icon) {{ const g = document.createElement("span"); g.className = "g"; g.setAttribute("aria-hidden", "true"); g.textContent = t.dataset.icon; h.append(g, " "); }}
  h.append(t.dataset.title + ": risks");
  const body = document.getElementById("riskpanel-body");
  body.innerHTML = "";
  body.appendChild(t.content.cloneNode(true));
  panel.dataset.id = id;
  panel.hidden = false;
  panel.scrollTop = 0;
  placePanel();
  opener = from || null;
  markOpener(id);
  h.focus({{ preventScroll: true }});
}}
/* The panel starts below the buttons, so they can still be clicked. */
function placePanel() {{
  if (panel.hidden) return;
  const b = document.querySelector("#main .topbtns").getBoundingClientRect();
  document.documentElement.style.setProperty("--panel-top", Math.max(0, Math.round(b.bottom + 10)) + "px");
}}
window.addEventListener("scroll", placePanel, {{ passive: true }});
window.addEventListener("resize", placePanel);
function closeRisks(refocus) {{
  if (panel.hidden) return;
  panel.hidden = true;
  markOpener(null);
  if (refocus && opener && opener.isConnected) opener.focus();
  opener = null;
}}
document.getElementById("riskpanel-close").addEventListener("click", () => closeRisks(true));
const navEl = document.querySelector("nav.bottom");
const setNavHeight = () => document.documentElement.style.setProperty("--nav-h", navEl.offsetHeight + "px");
new ResizeObserver(setNavHeight).observe(navEl);
function show(i, focus) {{
  closeRisks(false);
  cur = Math.max(0, Math.min(SCREENS.length - 1, i));
  const sc = SCREENS[cur];
  const main = document.getElementById("main");
  main.innerHTML = "";
  main.appendChild(document.getElementById("t-" + sc.id).content.cloneNode(true));
  [...secEl.children].forEach((b, j) => b.setAttribute("aria-current", String(j === cur)));
  document.getElementById("count").textContent = `Screen ${{cur + 1}}/${{SCREENS.length}}`;
  document.getElementById("back").disabled = cur === 0;
  document.getElementById("next").disabled = cur === SCREENS.length - 1;
  if (location.hash !== "#" + sc.id) history.replaceState(null, "", "#" + sc.id);
  document.title = (cur ? sc.title + " · " : "") + PAGE;
  window.scrollTo(0, 0);
  if (focus) {{ const h = main.querySelector("h1, h2"); if (h) h.focus(); }}
}}
document.getElementById("back").addEventListener("click", () => show(cur - 1, true));
document.getElementById("next").addEventListener("click", () => show(cur + 1, true));
document.getElementById("main").addEventListener("click", e => {{
  const r = e.target.closest("[data-risks]");
  if (r) {{ if (!panel.hidden && opener === r) closeRisks(true); else openRisks(r.dataset.risks, r); return; }}
  const a = e.target.closest("a[data-go]");
  if (a) {{ e.preventDefault(); show(SCREENS.findIndex(s => s.id === a.dataset.go), true); }}
}});
document.addEventListener("keydown", e => {{
  const t = e.target;
  if (t && t.closest && t.closest("input, textarea, select, summary, [contenteditable]")) return;
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key === "Escape") closeRisks(true);
  if (e.key === "ArrowRight") show(cur + 1, true);
  if (e.key === "ArrowLeft") show(cur - 1, true);
}});
/* An address such as #bank-account opens a screen, and #bank-account/risks
   opens it with its risks panel. */
function fromHash() {{
  const [id, part] = decodeURIComponent(location.hash.slice(1)).split("/");
  return {{ i: SCREENS.findIndex(s => s.id === id), risks: part === "risks" ? id : null }};
}}
function openFromHash(h, focus) {{
  show(Math.max(h.i, 0), focus);
  if (h.i >= 0 && h.risks) openRisks(h.risks, document.querySelector("#main [data-risks]"));
}}
window.addEventListener("hashchange", () => {{
  const h = fromHash();
  if (h.i >= 0 && (h.i !== cur || h.risks)) openFromHash(h, true);
}});
function applyTheme(t) {{
  document.documentElement.dataset.theme = t;
  document.querySelectorAll(".theme button").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.theme === t)));
}}
document.querySelectorAll(".theme button").forEach(b => b.addEventListener("click", () => {{
  const t = b.dataset.theme;
  try {{ if (t === "system") localStorage.removeItem("{THEME_KEY}"); else localStorage.setItem("{THEME_KEY}", t); }} catch (e) {{}}
  applyTheme(t);
}}));
applyTheme(document.documentElement.dataset.theme || "system");
openFromHash(fromHash(), false);
</script>
</body>
</html>
"""


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 -I build_page.py <page-data.json> <page.html>")
    data = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2]).expanduser()
    out.write_text(build(data))
    print(f"{out} written, {len(data['features']) + 5} screens")
