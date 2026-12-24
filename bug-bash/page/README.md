# Bug bash page

`build_page.py` makes the bug bash page from a page data file:

```bash
python3 -I build_page.py <page-data.json> <page.html>
```

The build-board skill writes the data file and runs the builder. `base.css` holds the page's look. The builder needs Python 3 and nothing else, and the page it writes is one HTML file with everything in it except the fonts, which it loads from Google Fonts.

## Screens

Every screen has the "Test it on the board" button in the upper right corner, in the same spot. On a feature's screen it opens that feature's column on the board, and on the others it opens the whole board. Without a board, there's no button.

1. **Start:** the title, the "Built" date, the lede and one card per feature that opens its screen.
2. **Setup** (step 1 of 3): the order of the setup groups doesn't matter, so the builder lays them out by size. A group of 1 or 2 items with 160 characters of text or less becomes one labeled line, such as "Devices: Edge or Chrome on Windows (best), or Chrome on Mac.", and those lines sit together in a bar at the top. The longer groups go in 2 wide columns. The builder estimates each box's height and shares the boxes out so both columns end near the same height and nobody scrolls past a blank half of the screen.
3. **Recording what you find** (step 2 of 3).
4. **Feature flags and permissions** (step 3 of 3).
5. **One screen per feature:** "Feature 1/6 · <number>," a "Risks" button to the left of the board button, the feature name, a bar that lists its open bugs one per line and turns yellow when there are any, then one box per story, ending with a line that names the story's spec and the criteria it must pass, such as "Spec: settings-tab, criteria AC-5.8 and AC-6.", or "Spec: not found.". There are 3 columns when the stories come in threes (3, 6, 9), otherwise 2. When the boxes are close in size, meaning the smallest is at least 65% as tall as the largest, they're all made the same size, and a last box left over from the rows goes across the full width. When their sizes differ more than that, they're packed by size the same way as the Setup boxes.
6. **Risks:** the matched categories in Primary focus and Secondary focus. Each category shows every feature in tab order. Clicking a feature it matched opens that feature's risks panel; a feature it didn't match is crossed out. When the data has a full risk list, it's below, with each category folded until it's clicked.

**The risks panel** opens on top of the right side of the screen, from a feature on the Risks screen or the Risks button on a feature's screen. Nothing under it moves, and it starts below the buttons, so they can still be clicked. It shows the feature's matched categories with the risks written for that feature. Close, Escape, the same button again or another screen closes it.

Each screen has its own address, such as `#setup` or a feature's `#bank-account`, so a link can open one screen. Adding `/risks` to a feature's address, such as `#bank-account/risks`, opens its risks panel too. Links to the board and to work items open in a new tab. Links between screens don't.

## The data file

A JSON object. Fields marked HTML may hold links and bold text. Every other text field is plain text, and the builder escapes it.

| Field | Holds |
|:---|:---|
| `title` | The page title, with the bug bash date |
| `built` | The date the page was built, as YYYY-MM-DD |
| `board_url` | The board's link, or `null` when there's no board |
| `lede` | HTML. The line under the title on the Start screen |
| `setup` | A list of groups, each `{"heading": text, "items": [HTML, ...]}` |
| `recording` | A list of notes, each `{"heading": text, "text": text}` |
| `flags_and_permissions` | `{"intro": HTML, "flags_summary": [HTML], "flags": [HTML], "permissions_summary": [HTML], "permissions": [HTML], "tests": [{"lead": HTML, "results": [HTML]}]}`. Leave out any list that's empty |
| `features` | A list, in the board's column order. Each one is described below |
| `risks` | `{"intro": HTML, "primary": [category, ...], "secondary": [category, ...], "full_list": [{"category", "applies": text, "items": [HTML], "more": [HTML]}, ...]}`, in the order they show. `full_list` is optional |

Each feature:

| Field | Holds |
|:---|:---|
| `id` | The screen's address, lowercase with hyphens, such as `bank-account` |
| `short` | The short name for the tab, Start card and Risks screen |
| `number` | The feature's number in the work tracking system, or `""` |
| `name` | The feature's full name |
| `icon` | One color emoji, or `""` |
| `board_link` | The link to the feature's column on the board, or `null` |
| `bugs` | A list of open bugs, each `{"number", "title", "link"}` |
| `stories` | A list, each `{"number", "title", "link", "kind": "story" or "bug", "note", "spec"}`. `spec` is optional: `{"name", "link", "criteria": [text, ...]}`, with `link` `null` when the spec has no web address, and `name` `null` when no spec was found |
| `risks` | A list of the risk categories that matched this feature's stories, each `{"category": text, "items": [HTML, ...], "more": [HTML, ...]}`. `category` is the same name as in the page's `risks`, `items` holds the risks written for this feature, and `more` is optional |
