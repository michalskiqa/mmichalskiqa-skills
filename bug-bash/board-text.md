# Board and page text

The build-board skill copies these blocks onto every board and page word for word. Blanks in square brackets get filled in. Change a block here to change it on every new board and page.

## Kind of bug bash

The board's description. Use the line for the kind the person picked.

- **Story checklist:** "Story checklist bug bash: work through each story's checklist and confirm it does what the story says."
- **Exploratory:** "Exploratory bug bash: try the features the way a user would to finish their work."
- **Both:** "Story checklist and exploratory bug bash: work through each story's checklist, then try the features the way a user would to finish their work."

## Board: Start here

The text of the board's Start here frame, in this order.

**Before you test:** read the bug bash page. [The page's link, or, until the page is hosted: Its link goes here once the page is hosted.]

**Adding a finding**

[The "Adding a finding" block below.]

**Pasting screenshots**

[The "Pasting screenshots" block below.]

**Tags**

Copy one tag's icon to the front of each sticky note, so we know what to do with it afterward.

[Each tag from the "Tags" block below, one bulleted line each, with its definition.]

## Board: Ambiguous outcomes

The first line of the Ambiguous outcomes frame, followed by one numbered line per case.

Nobody explicitly said how these should work, so the AI made a decision. Check that each decision is reasonable for what the feature is trying to do.

## Board: Risks line

The line under Risks in each feature's column. Use the second line until the page is hosted, and the third when no risk category matched the feature.

[Risks to try for [the feature's short name]](the page's address, then # and the feature's id, then /risks)

Open the [feature's short name] tab on the bug bash page and click Risks.

No risk categories matched this feature.

## Page: lede

The line under the page's title on the Start screen. Fill in what each feature column holds for the kind of board: "its scope and workflows" for Exploratory, or "its scope, workflows and checklist" for Story checklist and Both.

**Read this page before you test.** Then test on the [bug bash board, linked], where each feature has [what each feature column holds], and a findings area for your sticky notes.

When there's no board, because the skill wrote a markdown file instead:

**Read this page before you test.** Then record what you find in the bug bash file, under each feature's Findings heading.

## Test accounts reminder

On the page's Setup screen, under Test accounts.

Each person signs in with their own account. A test that needs two people needs two different accounts.

## Adding a finding

On the page's "Recording what you find" screen and the board's Start here frame.

Add a sticky note in your feature's findings area, under its column on the board. Start it with a tag's icon, such as 🐛 for a bug, then say what you did and what you saw. Findings that aren't tied to one story go in "Findings: not tied to one story."

## Pasting screenshots

On the page's "Recording what you find" screen and the board's Start here frame.

Paste screenshots with URLs inside your feature's findings area. Add a sticky note next to each one that says what you did and what you saw.

## Tags

On the board's Start here frame, with the icon first on each line. The findings areas list the same icons and tags, without the definitions.

- ✅ **Verified:** you understood what the story says should happen, and confirmed it does.
- 🐛 **Bug:** something doesn't work the way the story or the rest of the app says it should.
- ⛔ **Blocked:** something stopped you from trying it, such as missing access or data.
- ❓ **Question:** you're not sure it's right, or you need someone to explain it.
- 💡 **Suggestion:** it works, and you have an idea to make it easier or clearer.
- 🎨 **Formatting:** layout, alignment, spacing, colors or fonts look wrong.
- ✏️ **Text Update:** wording, spelling, labels or messages to change.

When the project's setup file has its own tags or definitions, use those in place of these. A tag with the same name as one of these keeps its icon. Give any other tag a color emoji that no other tag uses.

## Feature flags and permissions

On the page's "Feature flags and permissions" screen.

**Intro:** You're testing the permissions that changed in the features under test. A feature flag is a [flag tool] setting that turns a feature on or off. A flag can affect a feature even when these stories didn't add it.

**No new flags:** No new feature flags apply to these features.

**No new permissions,** for a feature whose stories changed none: no new permissions.

## Risks

On the page's Risks screen, under its heading.

Click a feature to see its risks.

## How the rounds run

Only for assigned rounds. On the page's Setup screen.

Find your name on the run sheet and your tester card on the board. Everyone starts round 1 at the same moment, when the organizer says go. When the checks for round 1 are done, everyone starts round 2 at the same moment, and so on.

## Naming test data

Only when testers can see each other's records. On the page's Setup screen.

Start the name of each record you create with the scenario number, your initials and the time, such as "S3 AB 1015." Leave out the scenario number when you're exploring.

## After the bug bash

On the page's Setup screen.

People who know what the stories are meant to do, such as the product owner, a developer and a tester, review the findings. They decide which are bugs, which are working as intended, and how urgent each bug is.

## Markdown file

The first line of the markdown file the build-board skill writes when there's no whiteboard connection:

Read the bug bash page first. Record what you find by talking into a transcription tool, or type it under each feature's Findings heading. Start each finding with its tag's icon.
