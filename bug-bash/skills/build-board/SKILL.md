---
name: build-board
description: Builds the bug bash board. Starts from the project and board named in the request, reviews that project's saved setup, reads the stories under test from the team's work tracking system (read only), groups them by feature, runs story-qa-notes on them, finds open bugs on those features, matches the risk list's categories to the stories, and builds a shared board from the plugin's packaged layout for the kind of board, or from the project's own template board, with a scope and workflows for each feature and a findings area under each, then makes a bug bash page, one HTML file with the setup, story notes, flags and permissions, open bugs and each feature's risks, one screen at a time. Can also write test scenarios and assign them to testers, in rounds when asked. Writes a markdown file in place of the board when there's no whiteboard connection. Use when someone says "build the bug bash board", "make a bug bash board", or names a team or sprint for a bug bash.
---

# Build a bug bash board

Build a shared board and a page for one bug bash. The page is what someone walks everyone through at the kickoff and testers reopen while testing: setup, how to record findings, flags and permissions, a screen for each feature with its story notes and open bugs, and each feature's risks. The board holds only what testers test from and write in: each feature's scope and workflows, a line that says where to find its risks, and a findings area under each.

Before the first question, tell the person: "Building a board takes about 20 minutes for four stories. More stories take longer, because I read each story's code for its notes."

## Rules

- **What it reads and writes.** It reads stories and bugs from the work tracking system, and code from the repos. It reads the plugin's packaged layouts and board text, or the project's own template board when the setup file names one, and writes only the new board, or a markdown file when there's no whiteboard connection, and the page and its data file in the page folder. It never writes the setup file or the risk list itself: never use Edit, Write or a shell command on either file, not even to save one line. When something needs saving, start the setup skill from this plugin with the Skill tool and ask for its update step, which shows the change and asks before saving. Never create, change or comment on stories or bugs, and never change code, flags or permissions. It changes who can open the board only when the person picks that in Step 6 and names the people.
- **One yes before any check.** Before the person says yes to the list in Step 1, read only the setup file and the risk list file. Run no command, call no connector and read no other file. Don't rely on the session's permission mode to ask for you, because some modes run commands without asking.
- **Only what's on the list.** Run only the checks the person said yes to. If a step needs a check that isn't on the list, ask before running it. A skipped check becomes a question the person answers by typing, such as pasting the story numbers and descriptions.
- **One plain command per call.** Run one plain command in each tool call: no loops, no `cd` first, and no commands joined with `&&`, `||`, `;` or `|`. To run git in a repo, use `git -C <repo> <command>`. In most permission modes each tool call brings its own approval prompt, and a joined command can bring one the person didn't expect.
- **No settings changes.** Never change a feature flag, a permission or an account. The board only tells testers about them. If someone asks for help setting them up, say that isn't part of building the board.
- **Show it in the reply, not in your thinking.** Anything the person needs to see, such as an opener, the overview, a draft or a summary, goes in your reply text, written out in full. Never leave it only in your thinking: some terminals show thinking as one gray line, so the person never sees it. Write the reply text first, then show the pick list in the same turn.
- **When a command is refused.** Say which command was refused and which check needed it. Skip only that check, and go on with the others. One refused command doesn't mean the next one will be refused, so try each one. List the skipped checks with what the person can type in their place.
- **Four answers.** Ask in four messages: the review and checks in Step 1, this bug bash in Step 2, the questions after the story notes in Step 3, and the build question at the end of Step 3. Fill in a default for each question from the request, the setup file or what you found. The person can reply "all defaults" or change only some. Ask a follow-up only when an answer needs one. Wait for each answer before going on.
- **How to ask.** End each message with the question and its options, with nothing after them. Put everything the person needs to read first above the question, such as what you found, why you're asking and what happens next. Give each option a letter, a short bold label, then what happens if the person picks it, so the person can reply with just the letter. Each message has at most one lettered question, and it comes last. When a message asks several numbered questions, their choices are bold names with no letters, with the default marked, and the person answers with the number and the name, such as "2: exploratory." When the answer is something the person types, such as story numbers, one option says what to type. When the person may not know the answer, offer "not sure" as an option and say what you'll do with that answer.
- **Say what each question is for.** Each question says what you're asking, why the board needs it, and whether it's optional.
- **Everyday examples.** Examples in a question come from tools and situations most people know, not from one client's project.
- **Report what you can't reach.** When a tool refuses or a story can't be read, say which one and why, and carry on with the rest.

## Step 1: Start from the request, review the setup, and ask before checking

Read `~/.claude/bug-bash/setup.md`. If it doesn't exist, say there's no setup yet, tell the person to type `/bug-bash:setup` first, and stop. Don't run the setup skill from here. Skip every entry in the Archived section.

**Read the request.** Take whatever the request names, such as "bug bash for Client A's mobile app, using the Ready for QA column on the team board." Match each item to the saved entries: the project, the board or team, the columns or story numbers, the test setup, the devices and anything else it names. Don't ask anything the request already answers.

**Ask only for what's missing.** When the request doesn't name a project, ask which one, with a letter for each project in the setup file. When there are more than six projects, first ask which ones are still active, with a letter for each, then ask which one this bug bash is for. When something the request names doesn't match a saved entry, say so and ask about it. When the project has more than one entry in a section and the request didn't name one, ask which to use. For a work tracking entry with more than one board or team, ask which board or team too.

**Review the project's saved details and ask for the checks, in one message.** First copy the project's table from the setup file's Overview section into your reply text, exactly as saved. If the section is missing, build it as the setup skill's "Showing saved details" says and save it without asking. Show a group in full only when the person asks. When they ask for everything, open `~/.claude/bug-bash/setup-details.md` the way the setup skill's "Show everything" does. Put the check list under its own heading, so its numbers aren't confused with the overview's. Then show this list, numbered and filled in from the picked entries only, and end with the combined question below.

> Before I check anything, here's every check I'd like to make.
>
> 1. **<Work tracking app>, for stories:** read the stories in <board or team>'s <ready-for-testing columns>, or the story numbers you give me. I'd use <connector or command line tool>. This only reads.
> 2. **<Work tracking app>, for open bugs:** read the open bugs on those stories' features, so testers know what's already reported. I'd use <connector or command line tool>. This only reads.
> 3. **Your code in <repo folder>:** find what each story changed, for the story notes, and read each story's spec, found from its card<, or in <spec location>>. I'd run git commands in each repo, such as `git log` and `git diff`, and read the spec files. These only read.
> 4. **`git fetch` in <repo folder>:** I read only the copies of your repos on this computer. A fetch updates their copies of the remote branches first, so stories merged since your last fetch show up. I'd run `git fetch` in each repo. It doesn't change your files or your branches. If you skip it, I use your copies as they are, and stories merged on the remote since your last fetch won't show up.
> 5. **Feature flags and permissions in <repo folder>:** search the code for all feature flags and permissions, so I can show what's changed since your setup. Flags and permissions are often set once and forgotten, so a new one can slip by unnoticed. I'd search the code with read-only commands such as `git grep`.
> 6. **<Board app>, for the bug bash board:** create a new board from the plugin's layout for the kind of bug bash you pick, then add this bug bash's stories. I'd use <connector>. I'll show you a summary and ask again before I build it.
> 7. **The bug bash page, on this computer:** write the page's text to a data file in a folder you pick, then run the plugin's page builder, `python3 -I <plugin folder>/page/build_page.py`, which makes the page as one HTML file next to it. These write only those two files.
>
> A password manager such as 1Password may ask you to approve a tool, such as `gh` or `git fetch`. That request comes from the password manager, not from this skill.
>
> **Saved details and checks: may I go ahead?**
>
> - **A. All current, yes to all checks:** I run every check on the list.
> - **B. Something's changed:** tell me what. I'll update your setup first, then run the checks.
> - **C. Skip some checks:** give their numbers, such as "C, skip 4."
> - **D. No checks:** I run none, and ask you instead.
>
> You can combine B and C, such as "B and C, skip 4: the test site moved to https://test.example.com."

When the person picks B, start the setup skill's update step for this project with what they said. Name the board, team or test setup each change belongs to, such as "the Ready for QA tag, Team A board only." When the person didn't say which, ask before handing it over. When it hands back, read the setup file again, then run the checks.

When the setup file names a template board of the project's own, item 6 says "copy your template board, '<template name>,' into a new board" instead. Leave out an item when the setup file says it's `not used`. Fill in the list from the project's entries only. Leave out item 5 when the project has no code entry, or when both its flags and its permissions are `not used`. If a connection the person approved doesn't work in this session, say which one, and ask whether to continue without it.

## Step 2: Ask about this bug bash

Ask questions 1 to 4 in one message. Number them and give each one its default: from the request, from the setup file, or what you found, such as the stories in the ready-for-testing columns. End the message with:

> **This bug bash: are these right?**
>
> - **A. All defaults:** I'll use every answer as shown.
> - **B. Change some:** reply with the numbers and the changes, such as "1: Team A bug bash 2026-03-17, 2: exploratory, 3: take out 104."

Leave out a question when the setup file says the item is `not used`, or when the request already answered it. When a question offers something from the setup file, offer only the project's entries from Step 1.

1. **Team and board name.** "Which team is this bug bash for?" Then offer a board name built from the project's board name convention in the setup file, such as "Team A bug bash 2026-03-14" for team and date. "Should I call the board this, or something else?" When the setup file has no convention, use the team and the date. The date is the day of the bug bash, from the request. When the request doesn't say, use today's date and say so. The board name and the page title always include the bug bash date, so it's clear when the bug bash is.
2. **Kind of bug bash.** "What kind of bug bash is this? It sets what each feature column holds. Every board has the same finding tags."

    > - **Story checklist:** each feature column has its scope, workflows and a checklist from each story's spec, or its acceptance criteria when there's no spec.
    > - **Exploratory:** each feature column has its scope and workflows, and testers try the features the way a user would.
    > - **Both:** the scope, workflows and checklist, then a line to explore.

    These choices have no letters, since the message ends with its own lettered question. Mark the default with "(default)" after its name. Don't pick the default from a folder or file name.
3. **Stories under test.** When the picked board or team has ready-for-testing columns, read those columns and list the stories you find there with their numbers and titles. "These are the stories in <columns>. Should I use these, add some or take some out?" When the picked board or team says "story list given at each bug bash," don't read any columns. Ask: "Which story numbers should this bug bash test?"
4. **Backend-only stories.** List any story that looks like it changes only the backend, such as a data migration or a background job, and say why you think so. "These can't be tested on screen. Should I include them?"

**Not asked: defaults shown in the summary.** Don't ask questions 5 to 15. Use these defaults, and show them in the summary at the end of Step 3, where the person can change any of them:

- **Where and on what:** the setups from the setup file that the stories use, and the saved devices.
- **Test accounts:** the saved accounts. Say when a story needs two accounts, from its notes.
- **Testing constraints and logs:** from the setup file.
- **How people test:** open exploring.
- **Naming test data:** added only when the story notes show testers can see each other's records.
- **Ambiguous outcomes:** added to the board only when item 9 of Step 3 finds some.

When the person changes one of these in the build question, use its question below for any follow-up. When they pick test scenarios or assigned rounds, ask questions 11, 12 and 13 in one short follow-up.

5. **Where and on what.** "Which setups and devices will people test with this time?" Offer the environments and devices from the setup file.
6. **Test accounts.** "Which accounts will people test with? Do any tests need two people signed in at once, each with their own account?"
7. **Flags and permissions.** Don't ask here. After the story notes show which ones the stories touch, Step 3 drafts the page's flags and permissions screen and asks whether its text is right.
8. **Testing constraints.** "Anything that limits testing this time, beyond the constraints in the setup file?"
9. **Logs (optional).** "What logging is being done, and is checking the logs part of the test?" Offer the link from the setup file.
10. **How people test.** Explain all three ways before asking, because a first-time user won't know there's a choice:

    > "Testers can work three ways, and you can mix them. For example, people can explore after the assigned rounds are done.
    >
    > - **Open exploring:** each tester uses the feature summaries as a guide and tries whatever they think could break. It finds surprises, but two testers may try the same things and miss others.
    > - **Test scenarios:** I write scenarios for each feature, each with numbered steps and an expected result. Each scenario's steps are written down, so you can see which scenarios were run and by whom.
    > - **Assigned rounds:** I write test scenarios, group them into rounds, and give each tester their scenarios for each round. Everyone in a round starts at the same moment, which can catch problems that only show up when several people work at once. The next round starts when the checks for the round before it are done.
    >
    > Which ways do you want?"
11. **Tester assignments.** Only when the answer to question 10 includes test scenarios without rounds. "I can assign the scenarios to testers so every one is covered, and nobody repeats someone else's. Do you want that? If so, who's testing?"
12. **Testers and rounds.** Only when the answer to question 10 includes assigned rounds. "Who's testing? How many rounds do you want, or should I suggest a number once I've written the scenarios?"
13. **Checker (optional).** Only for test scenarios or assigned rounds. "Does anyone need to check results somewhere other than the app's screens, such as an email inbox, a report or another system the app sends data to? If so, who? I'll give that person their own checklist for each round, or one checklist when there are no rounds."
14. **Naming test data.** "Can testers see each other's records, such as orders or customers someone else created? If so, I'll put a naming pattern on the page, so each person can find their own records and the checker can find each one."
15. **Ambiguous outcomes (optional).** "Should the board have an Ambiguous outcomes frame? It lists decisions the AI made because nobody explicitly said how something should work. Testers check that each decision is reasonable for what the feature is trying to do."

## Step 3: Gather the content

1. **Features.** For each story, find its feature the way the setup file says stories group into features. Stories with no feature go under "Other stories".
2. **Story notes.** Run the story-qa-notes skill from this plugin on all the stories at once, so its combined impact section covers them together. Tell it the project's entries from Step 1 and which checks they said yes to, including whether to run `git fetch`, so it doesn't ask again. When story-qa-notes reports that the fetch didn't run in a repo, show the person its message about the fetch, with its A and B options, and wait for the answer. Keep each story's section. The page's story notes and the board's scope, workflows, risks and checklists in item 11 come from it. The board doesn't show the story notes themselves.
3. **Flags and permissions.** Skip this when the setup file says both are `not used` and the story notes found none.
   - **What the stories touch:** collect the flags and permissions from each story's notes.
   - **New since setup:** compare them with the project's saved lists. Mark any that aren't saved "new in these stories." When the setup file has no saved flags or permissions yet, as on the first board after setup, leave out the "new" marks.
   - **Searching the whole code:** when the person said yes to the flag and permission search, search each repo in the project's code folder with read-only commands, such as `git grep`. For flags, look for calls to the flag tool named in the setup file, such as a LaunchDarkly client, and for flag names in configuration files. For permissions, look for permission, role and policy names in the code and in configuration and infrastructure files, such as IAM policies. List each one with the file it's in.
   - **What changed in the whole code:** compare the search with the saved lists, and list what was added and what's no longer found, even outside the stories under test. When nothing is saved yet, list what the search found, without calling it added.
   - **How they're set, and saving new ones:** ask these in the questions after the story notes, described after item 10.
   - **Missing ones:** for each saved flag or permission the search no longer finds, find out why before changing anything. Never archive or rename one without showing the evidence and getting the person's yes, except the skill's own mistakes, below.
     1. Search the history for the commit that removed it, such as `git log --all -S'<name>'`, in each repo in the project's code folder.
     2. Sort it:
        - **Deleted:** a commit removed it and added nothing in its place. It may also have moved to a repo outside the code folder, or to one that isn't cloned on this computer, because a move looks the same as a delete in this repo.
        - **Renamed:** the commit that removed it added a different name in the same spot, such as the same line of the same file.
        - **Not found in the history:** no commit removed it. The local copy may be out of date, because the fetch didn't run, or the code may build the name from pieces or read it from a settings file the search doesn't cover.
        - **Never a real flag or permission:** the skill's own mistake. What an earlier board's search saved wasn't one, such as a word in a comment. Fix it quietly: archive it through the setup skill's update step without asking, and don't mention it on the board or in the chat.
     3. For each one that isn't the skill's own mistake, show the evidence: the commit, its story or pull request, and for a rename, the old and new names.
     4. Ask about each one separately:
        - **Deleted:** "A. Archive it. B. Keep it." Say it may have moved to another repo. For a flag, also say: "A flag deleted from the code can still exist in the flag tool, such as LaunchDarkly. I only read the code, so you may want to check the flag tool too."
        - **Renamed:** "A. Update to the new name. B. Keep the old name."
        - **Not found in the history:** "A. Keep it, marked 'not found in the code on <date>.' B. Archive it." When the fetch didn't run, say so.
   - **Saving the answers:** when the person saves new ones, or archives, renames or marks missing ones, run the setup skill's update step from this plugin for this project with those answers, then read the setup file again.
4. **Known issues.** Search the work tracking system for bugs on those features that aren't closed or done. List each with its number, title, status and link. Each feature's screen on the page lists its open bugs, or says "None." Don't search another way on your own, such as by tag. Item 4 of the questions after the story notes asks.
5. **Test scenarios and assignments.** Only when the person asked for test scenarios or assigned rounds in Step 2. Number each scenario, such as S1, S2 and S3. Base each one on the story notes, and give it numbered steps and an expected result for each step. When assigning, give every scenario a tester, and spread the testers so every feature has at least one.
6. **Rounds.** Only for assigned rounds. Group the scenarios into rounds:
   - Put scenarios that use the same records, or something only one person can use at a time, in the same round, so they run at the same moment.
   - Put a scenario that needs another scenario's result in a later round than that scenario.
   - Give each tester about the same number of scenarios in each round.
   - Make a run sheet: one row per scenario, with its number, round, tester and the settings it needs, such as an account, a flag or a setup.
7. **Shared checks.** Only for test scenarios or assigned rounds. Draft a short list of checks every tester does after every scenario, based on the story notes. For example: the saved record shows the values you entered, no error message appeared, and the logs show no new errors when checking logs is part of the test.
8. **Checker checklist.** Only when the person named a checker in Step 2. For each round, or once when there are no rounds, list each scenario the checker checks, what to look for and where, with a checkbox and a notes line for each.
9. **Ambiguous outcomes.** List decisions that nobody explicitly made, and ask the person to add or take out cases. Find them in two places:
   - **In the spec:** a decision the spec marks as provisional, assumed, derived or an open question, or one it doesn't show a person confirming when it does show that for others.
   - **In the story notes:** something the code does that neither the spec nor the card says.

   Leave out anything the spec states as decided. When the spec settles a case, it isn't ambiguous, even when it's unusual.

   Write each case as the situation in one short sentence, then a short question about the result the feature is for, then "Is the workflow efficient?" For example: "Cancel the print dialog on a test receipt. Does the receipt print? Is the workflow efficient?" Don't say what the code does today, because testers would check for that instead of judging the result.
10. **Risks.** Read `~/.claude/bug-bash/risk-list.md`, or `risk-list-template.md` from this plugin when the person has no risk list file. Compare each story and its story notes with each category's "Applies when" line, and keep the categories that match, with the stories and features that made each one match. Order them in two groups. **Primary focus**, in this order when they match: Security and privacy, Money and numbers, Things that change over time, Many users at once. **Secondary focus:** every other matched category, with Accessibility always last.

   When no category matches, say so in the summary before building. The page's Risks screen then says "No risk categories matched these stories."
11. **Feature text.** From the story notes and the code, write for each feature:
    - **Short name:** two or three words for the page's tab and Start card, such as "Bank account" or "Settings tab."
    - **Icon:** one color emoji for the page, a solid, everyday object that fits the feature, such as a bank for a bank account page. Never two features with the same icon. Thin-line symbols, such as a slider, are hard to read at text size, so don't use them.
    - **Story notes, for the page:** for each story, two or three sentences on what the story is about and what a tester sees, in plain words, so a tester understands the story without opening it.
    - **Scope, for the board:** one sentence on who does what in this feature, like an exploratory charter, then **In:** the screens and actions under test, and **Out:** what's left to other features or not under test.
    - **Workflows, for the board:** how to use the feature as it works now. Each workflow is separate and gets its own box: its number and a short bold name, then its steps, lettered a, b, c, one action per step. For example: "**1. Set up a store**," then "a. Go to Admin > Settings," "b. Open a card that needs setup and fill it in" and "c. Save and Close." Workflows get numbers and steps get letters. Describe how it works now. Don't write "added," "new" or "changed" lines. Check every step against the spec and the code before it goes on the board: the screen, button and field names match what the app shows, and the steps are in the order the app allows. When the spec and the code disagree on a step, write what the app does, and list the difference in the summary before building.
    - **Risks, for the page's risks panel:** for each matched category that applies to this feature's stories, the category's heavy hitters that apply, rewritten for this feature, one line each: what to try and what should happen, such as "**Many users at once:** one tester holds a run open, another saves. Banner names the right person, save refused." Leave out categories that don't apply to this feature. When the feature's stories add or change who can reach something, the Security and privacy line says who can reach it, such as "user without Can Manage Store: no Settings tab." Never suggest testing with records, settings or other data left over from earlier testing. A risk that needs a record in a certain state says how to make that record now.
    - **Checklist,** for Story checklist and Both: for each story, one short line per thing the spec's criteria for that story say should happen. Without a spec, use the card's acceptance criteria. Without those, use what the card's description says should happen. Name each story checked from its description in the summary before building.

    Write the board lines in shorthand: short fragments, not full sentences.

**After the story notes.** Ask these together in one message, numbered, each with its default:

1. **Flags and permissions screen:** draft the page's "Feature flags and permissions" screen by the rule in Step 5, show the draft, and ask "Is this flags and permissions text right?" Default: yes. Say that you don't change any flag or permission, and that whoever sets up the test accounts does that before the bug bash. When the code skips a check, such as a save that doesn't check a permission the page checks, tell the person here, as a question for the team. That note doesn't go on the page or the board.
2. **Saving new ones:** only when item 3 found flags or permissions that aren't saved, or the setup file has none saved yet. "Should I save them to your setup?" Default: yes.
3. **Known issues another way:** only when item 4 found no open bugs on the features. "Should I search for known issues another way, such as by a tag or an area?" Default: no. When the person says yes, they name the tag or area, and the search runs as part of check 2.
4. **Risks:** list the matched categories with the features each one matched. "Testers see each feature's risks in a panel on the page. Which risks should it show?" Give the three choices as bold names with no letters: **Heavy hitters**, the few risks in each matched category that cause the most trouble; **Everything that applies**, the heavy hitters plus the "More to check" risks that apply; or **Heavy hitters plus the full list**, which also puts the whole risk list on the page's Risks screen, for testers who want more ideas. Default: **Heavy hitters**. Skip this question when no category matched.

End with "**After the story notes: are these right?**" and the same A and B options as Step 2. Ask about missing flags and permissions separately, one at a time, as item 3 says.

Show the person a short summary before building the board: the features, each with its short name and icon, the story count for each, the known issue count, the scenario count and round count when used, anything you couldn't read, each story whose spec wasn't found, each workflow step where the spec and the code disagree, each repo where the fetch didn't run, with the reason, the flags and permissions the stories touch, marked when they're new, and the matched risk categories. Also show the defaults from Step 2 that weren't asked: where and on what, accounts, constraints, logs, how people test, naming test data and ambiguous outcomes. Show the run sheet, the shared checks and the ambiguous outcomes when used, because the person may want to change them. Show the folder for the page, `~/Documents/bug-bash/` unless the person names another. Show the whole summary first. The question and its options are the last thing in the message, even when the summary is long. Don't put the question, or a short form of it, above the summary. Then ask:

> **Building the board and page: should I go ahead?**
>
> - **A. Build them, and I'll share the board myself:** I'll build the board and the page, and tell you where the board's sharing button is.
> - **B. Build them and share the board:** give the email addresses, and I'll give each person edit access to the board once it's built.
> - **C. Change something first:** reply with the changes, such as "how people test: assigned rounds," "devices: add iPhone" or "page folder: ~/Desktop." I'll show the summary again.

## Step 4: Build the board

The board holds only what testers test from and write in. Everything else goes on the page in Step 5.

If the picked whiteboard entry names a connection that works, create a new board with it. Its name is the board name from Step 2, which includes the bug bash date. Put the "Kind of bug bash" line from `board-text.md` in the board's description. Read the connector's own guidance before the first write. Don't change the board's sharing settings here. Step 6 shares it when the person picked B.

**Start from a layout.** Read the plugin's `board-layouts/README.md` and the layout file for the kind of bug bash: `story-checklist.svg`, `exploratory.svg` or `both.svg`. Fill in every blank as the README says, add a feature column and findings area for each feature, and send it in one call, such as Miro's `canvas_create_from_svg`. Then send one update to fit the frames to their text and turn "what they mean" into links. Don't design the layout yourself.

**A template board of the project's own.** When the setup file's Board template section names a template board link for the project, read the whole template with the connector, such as Miro's `canvas_read_as_svg`, and use its frames, sizes and positions in place of the layout file's. Put in the same text the layout file would hold. When the template can't be read, use the layout file, and say so in the handover.

Lay the board out like this, left to right and top to bottom:

| Area | Where | Color | What it holds |
|:---|:---:|:---:|:---|
| Start here | First column, top left, so testers start there | White | The "Board: Start here" text from `board-text.md`: the line about the page, Adding a finding, Pasting screenshots and the tags with their definitions |
| Testers fill in | Below Start here | White | The two gray boxes from the layout: "Who's testing with what" and "Test data changes" |
| Ambiguous outcomes | Below Testers fill in | White | Only when item 9 of Step 3 found some. The "Board: Ambiguous outcomes" line from `board-text.md`, then one numbered line per case |
| Run sheet | Second column, top | White | Only for assigned rounds. A table with each scenario's number, round, tester and settings |
| Shared checks | Second column, below the run sheet | White | Only for test scenarios or assigned rounds |
| Tester cards | Second column, below the shared checks, one card per tester | White | Only for assigned rounds. The tester's name, then for each round the tester's scenarios, each with numbered steps and the expected result for each step |
| Checker checklist | Second column, below the tester cards | White | Only when there's a checker. One checklist per round, each scenario with a checkbox and a notes line |
| Feature | One column per feature, to the right of the first column, or of the second column when it's there | White, 1280 pixels wide | The feature's name and link, then the sections from item 11 in Step 3 for the kind of board: **Exploratory:** Scope, Risks, Workflows. **Story checklist:** Scope, Risks, Workflows, Checklist. **Both:** Scope, Risks, Workflows, Checklist, then the "Then explore" line. Risks is only the "Board: Risks line" from `board-text.md`, because the risks themselves are on the page. Each workflow is in its own gray box, two boxes to a row, and an odd last box goes across the whole column. For test scenarios without rounds, the feature's scenarios come last. With assigned rounds, the scenarios live on the tester cards, so the feature column lists only the numbers of the scenarios that cover it. Nothing else |
| Findings | Below each feature frame, same width | Light yellow | At the top: "**Tags** (what they mean). Copy a tag's icon to the front of each sticky note, and add screenshots with URLs:", with "what they mean" linked to Start here, then each tag's icon and word as a bulleted list in three short columns, without definitions. Leave the rest empty |
| Findings not tied to one story | To the right of the feature columns, from the top of the feature frames to the bottom of the findings areas, about two columns wide | Light yellow | Titled "Findings: not tied to one story." The same Tags line and list as the other findings areas. Leave the rest empty |

Story notes, setup, flags and permissions, known issues and the risks go only on the page. Don't put them on the board.

**Tags.** Every findings area shows the same tags: Verified, Bug, Blocked, Question, Suggestion, Formatting, Text Update, or the project's own tags from the setup file, as one list even when the setup file groups them. Each tag has an icon, by the rule under "Tags" in `board-text.md`. Testers add their own sticky notes and copy a tag's icon to the front of each one. Don't put sticky stacks on the board.

**White frames fit their text.** In every white frame, start the text 64 pixels below the top of the frame, and end the frame 64 pixels below the text. The text's height isn't known until the whiteboard draws it, so after the first call, read back each text box's height and fit the frames in the one update `board-layouts/README.md` describes. Then read the id of each feature frame, for the page's "Test it on the board" buttons.

If there's no working whiteboard connection, write a markdown file instead, named `bug-bash-<team>-<YYYY-MM-DD>.md`, with the bug bash date, in the page folder. Put the "Markdown file" line from `board-text.md` at the top, then the board's areas in the same order, as headings. Put the tags under each Findings heading, and add a "Findings: not tied to one story" heading after the last feature. Then make the page in Step 5, with no board links.

## Step 5: Make the page

The page is one HTML file that someone walks everyone through at the kickoff and testers reopen while testing. It shows one screen at a time, with tabs at the bottom, Back and Next, the arrow keys and Light, Dark and System themes. The plugin's page builder makes it, so every page looks and works the same. Don't write the HTML yourself.

**Write the page data file.** Read the plugin's `page/README.md`, which lists the fields. Write the data file, named `bug-bash-<team>-<YYYY-MM-DD>-page.json` with the bug bash date, in the page folder from Step 3. Make the folder first if it doesn't exist. Fill it in like this:

- **Title:** the board name, which includes the bug bash date. Add the date when the board name doesn't have it.
- **Built:** today's date.
- **Lede:** the "Page: lede" line from `board-text.md`, with the board link, or its no-board line when you wrote a markdown file.
- **Setup,** one card per group, in this order, from the setup file and Step 2:
  - **Where to test:** each setup chosen for this bug bash, how to open the app in it, its test data and its notes for testers.
  - **Test data the setup file lists for these setups,** such as test stores or test locations, under the setup file's own heading for it.
  - **Design prototype,** when the setup file has any for the features under test: each prototype's name, link and notes for testers, such as "for reference only. Don't test there."
  - **Devices** for this bug bash.
  - **Test accounts,** the test accounts reminder from `board-text.md`, and any story that needs two accounts at once, from its notes.
  - **Testing constraints** from the setup file and from Step 2. Say what a person can and can't do, such as "**Next order number:** you can raise it, but you can't lower it," not "raising it can't be undone."
  - **Logs:** the link, and whether checking the logs is part of the test, when used.
  - **How the rounds run,** from `board-text.md`, only for assigned rounds. When there's a checker, the checks are the checker's checklist for that round. Without one, they're each tester's shared checks.
  - **Naming test data,** from `board-text.md`, only when testers can see each other's records.
  - **After the bug bash,** from `board-text.md`.
- **Recording what you find:** "Adding a finding" and "Pasting screenshots," from `board-text.md`.
- **Feature flags and permissions:** the text the person approved after the story notes, written by the rule below.
- **Features,** in the order of the board's columns, each with its short name, icon, number, name, its "Test it on the board" link, its open bugs with links, and each story's number, title, link, story note and spec. Mark a story that's a bug as a bug.
- **Risks:** the "Risks" line from `board-text.md`, the Primary focus and Secondary focus categories from item 10 in Step 3, and for each feature the categories that matched its stories, each with its risks from item 11. Add the "More to check" risks when the person picked **Everything that applies**, and the whole risk list when they picked **Heavy hitters plus the full list**.

**On every screen and on the board:**

- **Each fact once.** Put each fact in one Setup group only. A fact about what limits testing, such as settings every tester shares, goes in Testing constraints.
- **One spelling per name.** Spell each name, such as a role, a permission or a risk category, the same way on every screen and on the board. Use the setup file's spelling, and the risk list's spelling for a category.

**Flags and permissions rule.** Never use the word "gate" on the page.

- **Intro:** the "Feature flags and permissions" intro from `board-text.md`, with the flag tool named in the setup file.
- **Feature flags:** when the stories add no flag, start with the "No new flags" line from `board-text.md`. Then, for each feature, name the flags that affect it without being new, such as "Orders needs the new-orders flag on. It isn't new." Name each new flag and what it turns on.
- **Permission names:** use the name the app shows on screen, such as "Can Manage Store," and the heading it's under on that screen when it has one. Never show the code's own name for it. Link the name to the line in the code that defines it, using the repo's web address from its remote, when the repo has one.
- **Permissions:** list them in the order a person needs them, from the first one that lets them in to the last one that lets them reach the feature, such as "access to the Admin site, then Can Manage Store." Start with the permissions a person already needed to reach these features, and say they aren't new. Then, for each feature, name each permission its stories add or change and what it lets a person do, such as "Can Manage Store is new in 104. It shows the Settings tab." For a feature whose stories changed no permission, say "no new permissions," and name the permission it needs when that permission is from another feature.
- **Test,** one for each new permission: a line that says which flags and permissions to turn on first, then to turn the new one on, then off, followed by an **On** line and an **Off** line, each saying what the tester sees.
- **Roles reach different things,** such as a clerk and an administrator who see different pages: list each role and what it should see. Testers check each role.
- When the setup file says flags or permissions are `not used`, say so in one line in that section.
- To name a feature in this text, use its short name alone, such as "Settings tab." The "[1/6]" labels belong to the tabs.

**Run the page builder.** Run `python3 -I <plugin folder>/page/build_page.py <data file> <page file>`, where the plugin folder is two folders above this skill's base directory, and the page file is `bug-bash-<team>-<YYYY-MM-DD>.html` in the page folder. When the builder stops with a message about a missing field, fix the data file and run it again. When the command is refused, or Python 3 isn't on this computer, say so, and give the person the data file's path.

**Hosting.** The skill doesn't host the page. The board's Start here frame says the page's link goes there once the page is hosted. When the person hosts it and gives you the link, put it in the Start here frame in place of that line, and change each feature column's Risks line to the linked one in `board-text.md`.

## Step 6: Hand it over

Give the person:

- the board link, or the markdown file's full path
- the page file's full path, with a command that opens it, such as `open "<page file>"` on a Mac
- the number of features, stories and known issues, and the number of scenarios and rounds when used
- anything you couldn't read or left out, and why
- the flags and permissions that are new in these stories, or changed in the code since setup
- each repo where the fetch didn't run, with the reason, and that stories merged on the remote since the last fetch may be missing from the notes

Share the board only when the person picked B in the build question, and only with the people they name, using the whiteboard connector's sharing tool. If a share fails, say which address and why, and carry on with the rest. When the person picked A, tell them where the sharing button is in their whiteboard tool and to check who can see the board before they share the link.
