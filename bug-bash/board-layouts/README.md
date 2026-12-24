# Board layouts

The build-board skill fills in one of these files and sends it to the whiteboard in one call, so it doesn't have to work out the layout each time. The files are in Miro's board format, where each `<g data-frame>` is a frame.

The board holds only what testers test from and write in. Setup, story notes, flags and permissions, open bugs and the risks are on the bug bash page, which build-board makes after the board.

| File | Kind of board | Feature column |
|:---|:---|:---|
| `exploratory.svg` | Exploratory | Scope, a line about its risks, Workflows |
| `story-checklist.svg` | Story checklist | Scope, a line about its risks, Workflows, Checklist |
| `both.svg` | Both | Scope, a line about its risks, Workflows, Checklist, then a line to explore |

Every file has the same other frames, laid out so testers start at the top left:

- **First column:** Start here, then Testers fill in below it, then Ambiguous outcomes below that. When there are no ambiguous outcomes, remove that frame.
- **Second column, only for test scenarios or assigned rounds:** the run sheet, shared checks, tester cards and checker checklist, from top to bottom. Without them, there's no second column.
- **To the right:** one feature column per feature, 1280 pixels wide, each with its findings area below it at the same width, then "Findings: not tied to one story."

## Filling in the blanks

Every `{{BLANK}}` must be filled in, or its line removed, before the file is sent. A blank left in the file shows on the board as text.

**Text blanks:**

- **`{{START_TEXT}}`:** the Start here text from `board-text.md`.
- **`{{AMBIGUOUS_TEXT}}`:** the Ambiguous outcomes text from `board-text.md`, then one numbered line per case.
- **`{{TAGS_LINK}}`:** the link to the Start here frame, where the tags are defined. Its id isn't known until the board exists, so send the first call with "what they mean" as plain text, and make it a link in the fit-to-text update. The link is the board's address followed by `?moveToWidget=` and the Start here frame's id.
- **Feature column blanks:** `{{FEATURE_NAME}}`, `{{FEATURE_LINK}}`, `{{FEATURE_NUMBER}}`, then the rest below. `{{FEATURE_NAME}}` is the feature's full name, as its card in the work tracking app gives it, in the frame title and the column. The short name is only for the page.
  - **`{{SCOPE}}`, `{{IN}}`, `{{OUT}}`:** the feature's scope statement, then what's in and what's out.
  - **`{{RISKS_LINE}}`:** the Risks line from `board-text.md`. The risks themselves are on the page.
  - **`{{WORKFLOW_NAME}}`, `{{STEP}}`:** one gray box per workflow. The workflow's number and name are the box's first line, in bold, and its steps are lettered below it, a, b, c, one line each. Workflows get numbers and steps get letters, so nobody reads separate workflows as one list of steps. The boxes sit side by side, two to a row, numbered from left to right. Copy or remove a box, and copy or remove step lines, to match. In a copy, change the id and the number, such as `feature-1-workflow-3`, and use its own row's position and height, such as `{{ROW_2_Y}}` and `{{ROW_2_HEIGHT}}`. When the number of workflows is odd, the last box goes across the whole column, at x 64 and 1152 wide, so there's no blank space beside it.
  - **`{{STORY_NUMBER}}`, `{{STORY_TITLE}}`, `{{WHAT_SHOULD_HAPPEN}}`:** in the checklist, the story's number and title in bold, then one short line per thing its acceptance criteria say should happen. Repeat the story heading and its lines for each story.

Write the feature lines in shorthand: short fragments, not full sentences, such as "Orders list: empty, and no new order, if the store's ship-from ADDR or next order # is missing."

**Position blanks.** All sizes are in pixels. Text is 24 pixels, about 40 pixels per line, and about 13 pixels per character, so an 872-pixel-wide text box holds about 67 characters a line, and a 1152-pixel-wide one about 88. A workflow box has space inside its edges, so count 40 characters a line in a side-by-side box, and 84 in one that goes across the whole column. Estimate each text's height from that.

| Blank | Value |
|:---|:---|
| `{{START_HEIGHT}}` | The Start here text's height plus 128 |
| `{{FILL_IN_Y}}` | `{{START_HEIGHT}}` plus 160 |
| `{{AMBIGUOUS_Y}}` | `{{FILL_IN_Y}}` plus 828 |
| `{{AMBIGUOUS_HEIGHT}}` | The ambiguous outcomes text's height plus 128 |
| `{{RIGHT_X}}` | 1240, or 2480 when the board has the second column for test scenarios or assigned rounds |
| `{{FEATURE_X}}` | `{{RIGHT_X}}` for the first feature, plus 1520 for each one after it. That leaves 240 pixels between columns |
| `{{ROW_1_Y}}` | 64, plus the height of the text above the boxes, plus 24 |
| `{{ROW_1_HEIGHT}}` | 40 for each line in the row's box with the most lines, counting a long step's wrapped lines, plus 48. Both boxes in a row are the same height, and each row has its own |
| `{{ROW_2_Y}}` | The row above's top plus its height plus 24. The same for each row after it |
| `{{BELOW_Y}}` | The last row's bottom plus 40. Only in the Story checklist and Both layouts |
| `{{FEATURE_HEIGHT}}` | The bottom of the lowest item in the tallest feature column, plus 64. Use the same height for every feature column, so the findings areas line up |
| `{{FINDINGS_Y}}` | `{{FEATURE_HEIGHT}}` plus 64 |
| `{{CATCHALL_X}}` | `{{RIGHT_X}}` plus 1520 for each feature |
| `{{CATCHALL_HEIGHT}}` | `{{FINDINGS_Y}}` plus 1400 |

## More than one feature

Copy the `feature-1` and `findings-1` groups once per feature. In each copy, change the feature's number in every id, such as `feature-2`, `feature-2-workflow-1`, `findings-2` and `findings-2-tags-1`, so no two items share an id.

## Frames some boards need

Copy the pattern of an existing frame:

- **White text frames,** such as the run sheet, shared checks, tester cards or the checker checklist: copy the `ambiguous` group, with a new id, title, position and text. Put them in the second column at x 1240, one below another with 160 pixels between them.
- **Findings areas,** such as one for each role when roles reach different things: copy the `findings-1` group, with a new id, title and position.

## After the first call

Read back each text box's height, then send one update that resizes the white frames to fit their text, moves the frames below them, moves the workflow boxes so none overlaps the text above it, and turns "what they mean" into a link. **Each frame in an update must keep its `data-title`,** or Miro refuses the update. Don't send more updates for layout unless something overlaps.

Then read the id of each feature frame. The page's "Test it on the board" button for each feature links to the board's address followed by `?moveToWidget=` and that feature frame's id.
