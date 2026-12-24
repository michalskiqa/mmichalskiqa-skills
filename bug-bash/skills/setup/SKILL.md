---
name: setup
description: Setup for the bug-bash plugin. Looks at Claude's own list of connectors, asks which work tracking app, bug bash board app and log app the project uses, in one message, and checks only the picked apps, the code and the person's Claude Code safeguards after one yes. Then shows the whole setup as one draft, filled in from the checks and defaults, with blanks for what only the person knows, and writes the corrected draft to ~/.claude/bug-bash/setup.md, with a project name on each entry. Each bug bash board starts from the plugin's packaged layouts, unless the person names a template board of their own. Copies the plugin's risk list to ~/.claude/bug-bash/risk-list.md. One setup file holds all the person's projects. Its update step can add, change or archive entries, and the build-board skill runs it when saved details are out of date. Use when someone says "set up the bug bash plugin", runs the build-board skill for the first time, or wants to add a project or change a tool.
---

# Bug bash setup

Ask about the project once, and write the answers to a setup file that the build-board skill reads before each bug bash.

## First: look for a saved setup

Before anything else, read `~/.claude/bug-bash/setup.md` directly, in one step. Don't list folders, and don't read any other file before the person's first answer: the setup template and risk list get read later, only when a step needs them.

- **The file is there:** go to "If a setup file already exists," and skip the summary below.
- **The file isn't there:** this is a first setup. Start with the summary below.

## Start with this summary

Show the person this summary first, before any check or question, in your own words if it reads better:

> This skill sets up a shared visual space for a bug bash that everyone on the team can open. The space explains which stories are under test, gives testers the context they need, and gives them a place to drop their results as sticky notes, screenshots or another method.
>
> **What it writes:** three files on your computer: a setup file, `~/.claude/bug-bash/setup.md`, that holds your answers, a details file, `~/.claude/bug-bash/setup-details.md`, that shows the same answers laid out for reading, and a risk list, `~/.claude/bug-bash/risk-list.md`, that you can add to. Each bug bash board starts from a layout that comes with the plugin, so setup doesn't build anything in your whiteboard tool.
>
> **What it never changes:** your stories, bugs, code, feature flags, permissions or Claude Code settings.
>
> **After each bug bash:** we strongly recommend a review after the bug bash, with people who know what the stories are meant to do, such as the product owner, a developer and a tester. Together, decide which findings are bugs, which are working as intended, and how urgent each bug is.
>
> First I'll look at Claude's own list of connectors. Then I'll ask which apps you use, in one message, show you what I'd like to do with each one, and wait for your yes before I check anything else.
>
> After the checks, I'll show you a draft of the whole setup, filled in from what the checks found and from defaults. You fill in what I couldn't find and correct the rest in one reply. You only do this once, because the answers go in the setup file. A project here is whatever you group your test sites and boards under, such as a client, a product or a team. If you work on more than one project, you can add an entry for each one, such as two work tracking apps or two code folders, and give each a short name. Each entry gets the name of the project it belongs to. When you ask for a bug bash, you name the project.
>
> You can change this setup any time. Each time you build a board, I'll show you what's saved for your project, so you can update it or archive what's out of date.
>
> Setup takes about 20 minutes. Your answers are saved at the end, so keep this session open if you stop partway.

## Rules

- **What it changes.** Never create, change or comment on anything in the work tracking system, the code repos, the flag tool, the log tool or the person's Claude Code settings. Never create or change anything in the whiteboard tool. The only files this skill writes are the setup file, the details file and the risk list file.
- **One plain command per call.** Run one plain command in each tool call: no loops, no `cd` first, and no commands joined with `&&`, `||`, `;` or `|`. To run git in a repo, use `git -C <repo> <command>`. In most permission modes each tool call brings its own approval prompt, and a joined command can bring one the person didn't expect.
- **An answer about one entry changes only that entry.** An answer about one board, team, app or test setup changes only that one. When an answer could fit more than one entry and doesn't say which, ask which ones, with each entry as a lettered option. Never copy an answer to an entry the person didn't name.
- **Show it in the reply, not in your thinking.** Anything the person needs to see, such as an opener, the overview, a draft or a summary, goes in your reply text, written out in full. Never leave it only in your thinking: some terminals show thinking as one gray line, so the person never sees it. Write the reply text first, then show the pick list in the same turn.
- **When a command is refused.** Say which command was refused and which check needed it. Skip only that check, and go on with the others. One refused command doesn't mean the next one will be refused, so try each one. List the skipped checks with what the person can type in their place.
- **One yes before any check.** Before the person says yes to the access request, read only the setup file and Claude's own list of connectors. Run no command, use no connector and read no other file. Don't rely on the session's permission mode to ask for you, because some modes run commands without asking.
- **Only what's on the list.** Run only the checks the person said yes to. If a step needs a check that isn't on the list, ask before running it. A skipped check becomes a question the person answers by typing.
- **Few messages.** Ask in as few messages as the steps allow: one pick message, one access request and one draft. Wait for each answer before going on.
- **How to ask.** End each message with the question and its options, with nothing after them. Put everything the person needs to read first above the question, such as what you found, why you're asking and what happens next. Give each option a letter, a short bold label, then what happens if the person picks it, so the person can reply with just the letter. Each message has at most one lettered question, and it comes last. When a message asks several numbered questions, their choices are bold names with no letters, with the default marked, and the person answers with the number and the name, such as "2: exploratory." When the answer is something the person types, such as a folder path, one option says what to type. When the person may not know the answer, one option is "not sure," with what you'll do, as the "No impasse" rule says.
- **Say what each question is for.** Each question says what you're asking, why the bug bash needs it, and whether it's optional.
- **Look, with a yes.** When a question can be answered by a check the person said yes to, check first, then ask the person to confirm what you found. Say where you looked.
- **No code search for flags or permissions.** Setup never searches the code for feature flags or permissions. The build-board skill does that before each board, and saves what it finds with the person's yes.
- **No sign-in requests.** A status row may say that the person can sign in to a connector from Claude. Don't ask them to sign in. When they pick an app the skill can't use, offer the options in that app's fourth-status row.
- **Use everyday examples.** Examples in a question come from tools and situations most people know. Don't use examples from any one client's project.
- **Optional means optional.** When the person skips an optional item, write `not used` and move on.
- **No impasse.** When a question asks something the person may not know, such as how developers name commits, offer "not sure" as an answer and say what you'll do with it, such as saving what you found marked "not confirmed." Never leave the person stuck on a question they can't answer.

## If a setup file already exists

This is the update step. Use the setup file you already read. Don't read it again.

**When a saved view is missing.** If the setup file has no Overview section, or opening `~/.claude/bug-bash/setup-details.md` fails because the file doesn't exist, build the missing one from the saved entries, save it without asking, and say so in one line, such as "I saved an overview of your setup, so reviews come up faster." Don't change anything else in the setup file.

**Start with the picker, not the saved details.** Write exactly this short summary as reply text, word for word, filling in only the bracketed parts from the setup file: "You already have a bug bash setup. These settings are what I use to build a bug bash board, where a team collects its test results for a feature, a set of features or a release. Your setup has saved details for [each project], with the [boards or teams] boards." Name each project and its boards or teams instead of counting them, such as "Client A, with the Web and Mobile boards, and Client B, with the Support board," because people group their work in different ways. Don't show the long summary, the saved details or anything else yet, so this line stays at the top of the screen. Then ask with the AskUserQuestion tool, which shows a pick list the person moves through with the arrow keys and picks from with Enter. Use these three options:

- **Review saved details:** copy the setup file's Overview section into your reply text exactly as saved, with no rewording and no other text, then show the review pick list in the same turn.
- **Add a project:** skip the review, and go to Step 1 to add the new project's entries. Adding entries never removes the ones already there.
- **Leave setup:** end without changes. Say exactly this, and nothing else: "Your setup is unchanged. Type `/bug-bash:setup` any time to review it." Don't add notes about suggestions that weren't saved.

When the person closes the pick list, such as with Esc, treat it as "Leave setup." When the AskUserQuestion tool isn't available, ask the same question as lettered options in one short message.

After the overview, ask with the AskUserQuestion tool, using these four options:

- **Show a group in full:** ask which group with a second pick list (Stories and code, Where to test, Testers' access, The board), write that group's full table in your reply text, then ask this review pick list again.
- **Show everything:** don't write the details in chat. Open `~/.claude/bug-bash/setup-details.md` right away with the computer's default app for markdown files (`open` on a Mac, `xdg-open` on Linux, `start` on Windows). Don't check first whether the file exists or list its folder. Then print the file's full path on its own line, in case it doesn't open, and ask this review pick list again without "Show everything," since the file is already open.
- **Make a change:** ask the question below.
- **Leave setup:** end without changes, as in the first pick list.

Closing the pick list, such as with Esc, counts as "Leave setup."

For "Make a change," ask:

> **Your setup: what would you like to do?**
>
> - **A. Add entries:** such as a new project's apps or test setups.
> - **B. Change entries:** tell me which ones and what changed.
> - **C. Archive entries:** tell me which ones are out of date. I'll move them to the Archived section at the end of the file, with today's date.
> - **D. Bring back archived entries:** tell me which ones.
> - **E. Change the risk list:** add, change or take out categories and bullets in `~/.claude/bug-bash/risk-list.md`.

The person can pick more than one. For each section they name, show that section's lines as a draft, the way Step 5 does, and use the same draft question. Adding entries never removes the ones already there, and archiving never deletes an entry. When a new or changed entry needs a check, show an access request for that check only, and wait for the yes. Then go to "Write the setup file."

**When the build-board skill runs this step.** The build-board skill runs it for one project, when the person says that project's saved details have changed. Skip the pick list, and show only that project's entries. Skip the summary and the connector check, and leave the risk list out of the draft. After saving, say "Your setup is updated. Next time, you can also type `/bug-bash:setup` to change it," and hand back to the build-board skill instead of showing the closing message. When the build-board skill hands over answers the person already gave, such as which new flags to save, save them without asking again, then say in one line what was saved, such as "Saved 3 new flags to your Client A setup."

## Showing saved details

Show saved entries in two steps, so the first screen comes up fast. Claude writes every row it shows, so a long first screen is a slow one. Both views are saved when the setup is saved, so a review copies or opens them instead of working them out:

- **The overview** is saved in the setup file's Overview section.
- **The full details** are saved in `~/.claude/bug-bash/setup-details.md`, laid out as the rest of this section describes, with every group in full.

**The overview.** Show it first, every time, by copying the Overview section as saved. When saving, build it this way: One table for each project, with three columns: "#", "Entry" and "Saved." Put each group's name, such as "**Where to test**," on its own bold row, then one row per entry: its number, its short name, and what's saved in about 8 words, such as "test store site, purple banner note." Name a long list by its count, such as "9 flags, by feature." Right-align the "#" column, because it holds only numbers. Show nothing else in the overview.

**A group in full.** Show a group's full table in chat only when the person asks for that group. For everything, open the details file. The build-board skill uses the saved overview, and the details file on request, when it reviews a project's saved details.

- **By project.** Start with a bold line, "[project]: saved details." An entry several projects share goes under "Shared by all projects."
- **Four groups, in this order,** each under its own small heading:
  - **Stories and code:** work tracking, code and specs.
  - **Where to test:** each test setup, then test data lists such as test stores or test accounts, then design prototypes.
  - **Testers' access:** devices, test accounts, permissions and feature flags.
  - **The board:** the board app and template, board names, finding tags, and finding tag definitions. Finding tags and finding tag definitions are two separate entries.
  - End with "Not used and archived": the optional items saved as `not used`, and what's archived. Show it as one small table with one row per item, labeled with the item's name, such as "Logs | not used" and "Archived | nothing archived." Give these rows no "Used for" row and no number.
- **One table per group,** with two columns, "Label" and "Value." Each entry starts with a bold row holding its number and short name, such as "**4. Online store**," with the Value cell empty. Its details follow, one per row, with plain labels. Number the entries through the whole message, so the person can answer "change 9" or "archive 5."
- **Testers' access without a table.** Show the Testers' access group without a table, because its flag and permission values run long and a terminal stacks a wide table into "Label:" and "Value:" lines. Each entry starts with its bold number and short name on its own line, such as "**8. Desktop browsers**." Its details follow as bullets, one per line, with the detail name in bold, such as "- **Devices:** Edge or Chrome on Windows." A list inside an entry gets one bullet per item. When the list is grouped by feature, such as flags or permissions, give each feature a bold bullet of its own, such as "- **Orders**," with its items as sub-bullets under it. Every other group stays a table.
- **A "Used for" row first.** Each entry's first detail row is "Used for," saying in plain words how the plugin uses the entry:
  - **Work tracking:** where the board gets its stories under test, and the features they belong to.
  - **Code:** the story notes: what each story changed in the code.
  - **Specs:** what each story is meant to do. The checklist comes from it.
  - **Each test site:** the page's "Where to test" group: where testers open the app, and what to know first.
  - **A test data list:** the page tells testers which data to test with.
  - **Devices:** the page tells testers which browsers or devices to use.
  - **Accounts:** the page tells testers which accounts to sign in with, and how to get one.
  - **Permissions:** the access testers need, which the organizer sets up before the bug bash.
  - **Feature flags:** the page lists the flags that affect the features under test.
  - **Design prototypes:** the bug bash page's Setup screen links each prototype for the features under test, so testers can see what a feature should look like.
  - **Board app and template:** where each new board is built, and whether it starts from the plugin's layouts or a template board of the project's own.
  - **Board names:** how each new board is named.
  - **Finding tags:** the board's instructions tell testers which tag to start each finding with, as one list.
  - **Finding tag definitions:** the board's instructions say what each tag means.
- **A short first column.** Keep entry names and labels to about 20 characters, so the first column doesn't widen and wrap. When a saved name is longer, show a short name marked "(suggested)" and add a "Covers" row with the full name. The person can change the short name in their answer, and it's saved only when they confirm. When a label needs a qualifier, such as the feature a constraint belongs to, put the qualifier at the start of the value, such as "Orders: you can delete a test order and create it again."
- **What's saved, not a summary.** Each test setup shows Link, Note and Constraint, with "none" when nothing is saved. Its constraints come from the Testing constraints section. A list, such as test stores, gets one row per item with the same label. Show the commit forms and the tag definitions in full.
- **Test data in plain words.** When every test setup uses the same test data, leave the Test data row off each setup. Show the list once, right after the setups, with a name that says what it's for, such as "7. Test stores, used by every test site above." When a test setup has its own test data, its Test data row says what that data is, such as "the Team A test store."
- **No entry numbers in values.** A value never points to another entry by its number, such as "the stores in entry 7." Name the thing instead, in words someone who didn't write the setup would understand.
- **Alignment.** Left-align text columns. Center a column only when every cell in it is an acronym. Right-align a column only when every cell is a number, with the same number of decimal places in each.
- **No quote block** around the tables, because it dims the text.

## Step 1: Check Claude's connectors

Say this, then look at Claude's own list of connectors:

> I'm checking which connectors this session has. A connector is a link Claude uses to read an app. This only reads Claude's own list of connectors, and doesn't use any of them.
>
> I can see only the connectors loaded in this session, and which ones load depends on the folder you started Claude in. If you set up a connector for another folder, it won't show here. To use it, start Claude in that folder and run the setup again.

A connector is signed in when its tools are in this session. It's not signed in when the session lists it as needing a sign-in. Don't name connectors the skill doesn't use, such as Slack or Notion.

## Step 2: One pick message

Ask about the apps and the code in one message, so the person answers in one reply. The person can pick more than one app in a list, such as one app for each project. Each app option gets one of these four statuses:

| Status | When to use it |
|:---|:---|
| Connector, signed in | The session has a signed-in connector for the app |
| Connector, not signed in | The session has a connector for the app that isn't signed in |
| No connector, command line tool not checked yet | No connector, and the app has a command line tool in the table below |
| No connector, no command line tool | No connector, and the app has no command line tool in the table below. Also used after the yes, when the tool check finds the tool isn't installed |

Command line tools the skill knows how to use:

| App | Tool |
|:---|:---:|
| Azure DevOps | `az` |
| GitHub Issues | `gh` |
| Jira | `jira` |
| Linear | `linear` |

Each list shows the apps below, with no letters: the person replies with app names. Add any other connector this session has for that kind of app, such as Asana for work tracking. End each list with "Something else." When the person names another app, tell them its status before going on.

> I'll ask about your apps and your code in one message, so you can answer in one reply. After this, I'll show you the checks I'd like to make, and wait for your yes.
>
> **1. Work tracking.** I'll read your board, so I can suggest which columns mean "ready for testing." You can also tell me the columns yourself, or give me story numbers at each bug bash.
>
> | App | Status | Can I read it? |
> |:---|:---|:---|
> | Jira | <status> | <what the status means> |
> | Linear | <status> | <what the status means> |
> | Azure DevOps | <status> | <what the status means> |
> | GitHub Issues | <status> | <what the status means> |
> | Something else | Depends on the app | Name it, and I'll tell you its status |
>
> **2. Bug bash board.** The build-board skill creates a new board here for each bug bash, and asks you before it does.
>
> | App | Status | Can I use it? |
> |:---|:---|:---|
> | Miro | <status> | <what the status means> |
> | FigJam | <status> | <what the status means> |
> | Mural | <status> | <what the status means> |
> | Something else | Depends on the app | Name it, and I'll tell you its status |
>
> **3. Logs (optional).** Testers can watch the logs during the bug bash to catch errors the screen doesn't show.
>
> | App | Status | Can I use it? |
> |:---|:---|:---|
> | Datadog | <status> | <what the status means> |
> | New Relic | <status> | <what the status means> |
> | Sentry | <status> | <what the status means> |
> | Something else | Depends on the app | Name it, and I'll tell you its status |
> | Skip | Not used | Logs aren't part of the bug bash |
>
> **4. Code folder (optional).** I read your repos to learn what each story changed, for the story notes on the page. Give one or more folders, or skip, and the story notes come from the story text only.
>
> **5. Specs (optional).** A spec says what a story is meant to do, and testers check the app against it. I find each story's spec from its card: the spec, design or plan the card names or links to. When a card gives only a name, I look it up in your code folder. If your specs are stored somewhere the cards don't point to, give that folder, repo or link. Or skip, and I'll find them from the cards.
>
> **Apps and code: which do you use?**
>
> - **Reply with an app name for each list,** such as "1 Azure DevOps, 2 Miro, 3 skip, 4 ~/code/my-app, 5 skip." Name more than one app in a list when your projects use different apps, such as "1 Jira and Azure DevOps."
> - **For the code folder,** type its full path, or "4 skip."
> - **For specs,** type the folder, repo or link where they're stored, or "5 skip" to find them from the cards.

### What each status says

Fill in the last column with the text for the status and the kind of app:

| Status | Work tracking | Bug bash board | Logs |
|:---|:---|:---|:---|
| Connector, signed in | Yes, after you say yes | Yes, after you say yes | Yes, after you say yes |
| Connector, not signed in | Not until you sign in to the <connector> connector from Claude | Not until you sign in to the <connector> connector from Claude | Not until you sign in to the <connector> connector from Claude |
| No connector, command line tool not checked yet | Maybe, through `<tool>`. I'll check only after you say yes | Maybe, through `<tool>`. I'll check only after you say yes | Maybe, through `<tool>`. I'll check only after you say yes |
| No connector, no command line tool | You paste the story numbers and descriptions, or I can help you set up a connection if you'd like | I write a markdown file instead, or I can help you set up a connection if you'd like | You paste the log link, or I can help you set up a connection if you'd like |

### Helping set up a connection

When the person asks for help setting up a connection, name the connector or command line tool that would work, say who makes it, and point to the maker's own setup page. Never install, add or sign in to anything. The person does those steps, then runs the setup again, and the app shows its new status.

## Step 3: Access request

List only the checks the skill wants to run, numbered: the safeguards check, each picked app that has a check, and the code. Each line gives what it is, what the skill does with it, then what it uses or runs. Leave out a line for anything the person skipped. Picked apps with nothing to check during setup go in a short note under the list, headed "No check needed now." Leave the note out when every picked app has a check. Then wait for the answer.

> Here are the checks I'd like to make. Each one only reads. After the checks, I'll show you a draft of your whole setup.
>
> 1. **Safeguards on your repos (optional):** a bug bash doesn't need Claude to edit files, commit or push in your repos. I'd check whether your Claude Code settings already stop Claude from doing those things, and if they don't, suggest rules you could add in the draft. To check, I'd read your Claude Code permission settings: `~/.claude/settings.json`, and the `.claude/settings.json` and `.claude/settings.local.json` files in `<code folder>` and its repos. I only read these files, and I never change them.
> 2. **<Work tracking app>, for stories and bugs:** <what the skill does>. <What it uses or runs>.
> 3. **<Log app>, for logs:** <what the skill does>. <What it uses or runs>.
> 4. **Your code in <folder>:** read a few recent commit messages and branch names, so I can learn how your team names a story in them. I'd run `git -C <repo> log` and `git -C <repo> branch` for each repo, one plain command at a time. I don't search the code for feature flags or permissions during setup. The build-board skill does that before each board.
>
> **No check needed now:**
>
> - **<App the skill can't use>, for <what it's for>:** <note text>.
>
> **Checks: may I run them?**
>
> - **A. Yes to all:** I run every check on the list.
> - **B. No to all:** I run none, and the draft leaves those lines for you to fill in.
> - **C. Skip some:** give the numbers of the checks to skip, such as "C, skip 1."

Fill in each line from the app's status:

| Kind of app | Status | Where it goes | Text |
|:---|:---|:---:|:---|
| Work tracking | Connector, signed in | Checks list | Read your board's columns and one story, so I can suggest which columns mean "ready for testing" and how stories group into features. I'd use the <connector> connector. |
| Work tracking | No connector, command line tool not checked yet | Checks list | The same reading. I'd check whether `<tool>` is installed, run a command such as `az account show` to see which account is signed in, then read the board with the tool, such as `az boards`. A password manager such as 1Password may ask you to approve these commands. That request comes from the password manager, not from this skill. |
| Bug bash board | Connector, signed in | Note | Nothing to check now. The build-board skill creates each board with the <connector> connector, from the plugin's layouts, and asks you before it does. |
| Bug bash board | No connector | Note | The build-board skill writes each bug bash as a markdown file instead. |
| Logs | Connector, signed in | Checks list | Look up your app's log views with the <connector> connector, so I can offer the link testers watch. |
| Any | Connector, not signed in, or no command line tool | Note | I can't use it, because <its connector isn't signed in, or there's no connector or command line tool for it>. <The fourth-status option for that kind of app, such as "I'll ask you to paste the log link later."> |

When the person names the columns or gives a story list in the work tracking answer, change "read your board's columns and one story" to "read the stories in <columns>" or "read one of your stories."

## Step 4: Run the checks

Run every approved check without stopping to ask about each result. Collect what they find for the draft. When a check doesn't work, note which one and why for the draft, and go on with the rest.

### Safeguards

Read the settings files on the list. Read the settings files with Claude's file tools, not a shell command. Look for these deny rules, one `Edit` rule for each repo in the code folder:

| Deny rule | What it blocks |
|:---|:---|
| `Edit(//<full path to the repo>/**)` | Claude's file tools changing files in that repo. A full path needs the two slashes at the start, or the rule doesn't match. |
| `Bash(git commit *)` | Claude committing in a repo |
| `Bash(git push *)` | Claude pushing a branch |

A rule that covers the same thing in another form counts, such as `Bash(git commit:*)`. Suggest one `Edit` rule per repo, never one for the whole code folder, because a rule on the whole folder would also block repos where the person wants Claude to write.

Don't ask about the safeguards here. Their result is one line in the draft.

### Command line tools

For each picked app with the status "No connector, command line tool not checked yet," check whether the tool is installed. When it isn't, say so, and give the app the status "No connector, no command line tool" with that status's options. When a check the person approved doesn't work, say which one and why, and ask whether to continue without it.

## Step 5: The draft

Show the whole setup as one draft, in the order of `setup-template.md` from this plugin. Give each item one line, and end the line with where it came from:

- **(found: <where>)** for what a check found, such as "(found: the QA column on the Team A board)."
- **(default)** for what the plugin starts with.
- **(your pick)** for what the person picked in Step 2.
- **Need from you** for what no check can find.

**More than one entry.** Every picked app and every code folder becomes its own entry, with a short name, such as "Azure DevOps" or "Linear, client B." Offer the app or folder name as the default name. Keep each short name to about 20 characters, because it heads the entry's rows in the saved-details table. When the person gives a longer name, offer a short one, and save the full name on a "- **Covers:**" line under the entry's heading. The person can add more entries in their reply, such as a second test setup.

**Project names.** Ask which project each entry belongs to, such as "Client A, mobile app," and offer the project names already saved as lettered options. An entry several projects share can list each of them. The person names the project when they ask for a bug bash, and the build-board skill uses that project's entries.

The draft holds these lines:

| Item | Line in the draft |
|:---|:---|
| Project names | **Need from you**, unless there's one work tracking board and one code folder. Then offer their names as the default |
| Where to read | Each board or team the check could see, with its columns or statuses (found) |
| Ready for testing | One line per board or team, each with its own columns and tags: the columns that look like "ready for testing" (found). The person can give other columns or a tag for a board, or say they'll give story numbers at each bug bash. A column or tag the person gives goes only on the board they name |
| Features | How the story the check read groups into a feature, such as a parent feature card (found) |
| Story names in the code | The forms found in commit messages and branch names, each with an example and, for one ready-for-testing story, its title next to the commits found for it. Mark it "not confirmed," and say: "You can check with someone on your team who knows the code, or leave it as not confirmed." Don't ask how commits name a story, because the person may be a tester who doesn't make the commits. A number right after "Merged PR" is a pull request number, not a story number |
| Where to test | **Need from you**: for each setup, how people open the app, the test data they use, and anything testers should know when they open it, such as a colored banner that shows they're on the test site. Test data can be a database, a set of accounts, a store, a tenant or anything else the app separates data by |
| Devices | **Need from you**: such as "Chrome and Edge on Windows" or "iPhone and Android phones" |
| Test accounts | **Need from you**: which accounts testers sign in with, and how a tester gets one |
| Feature flags (optional) | **Need from you**: which tool manages them, such as LaunchDarkly, and where they're set, or "not used" |
| Permissions (optional) | **Need from you**: how the app controls who can do what, and how a tester gets a permission, or "not used" |
| Specs (optional) | "From the cards" when the person skipped question 5, or the folder, repo or link they gave |
| Logs (optional) | The link a signed-in log connector found (found), **Need from you** for a log app without one, or `not used` |
| Testing constraints | **Need from you**: anything about the system that limits how people can test, or "none." List the risk list's category names after the line to prompt ideas |
| Board names | Team and date, such as "Team A bug bash 2026-03-14" (default). Other patterns: team and sprint, team and feature numbers, or the person's own |
| Design prototypes (optional) | **Need from you**: each design prototype's link, the features it covers, and notes for testers, such as "walk through the workflow" or "use it to set up data," or `not used` |
| Finding tags | The tags from the plugin's `board-text.md`, words only (default): Verified, Bug, Blocked, Question, Suggestion, Formatting, Text Update. The person can rename, add or take out a tag |
| Risk list | The category names from `risk-list-template.md` (default). The person can add a risk, ask to see a category's bullets, or take one out |
| Template | "The plugin's packaged layouts" (default). The person can paste the link to a template board of their own instead |
| Safeguards | What the check found and the missing rules (found), with: "Leave this to skip it, or reply 'add to my settings' or 'add to each repo' for the steps." Leave the line out when all the rules are there or the check was skipped |
| Checks that didn't work | Each one and why, with what the person can type in its place |

Show the whole draft first. The question and its options are the last thing in the message, even when the draft is long. Don't put the question, or a short form of it, above the draft. Then ask:

> **Your setup draft: what should change?**
>
> - **A. Looks good:** I'll save it.
> - **B. Fill in and correct:** reply in one message with the blanks and any changes, such as "Where to test: https://test.example.com, Devices: Chrome on Windows, Board names: team and sprint."
> - **C. Not sure about some lines:** name them. I'll save them marked "not confirmed," or `not used` when they're optional.

Leave option A out while required lines still say **Need from you**. After B or C, show only the lines that changed and the lines still blank, then ask the same question again.

**When the person asks to add safeguards,** show the steps for the place they named. For their settings file:

> 1. Open `~/.claude/settings.json` in a text editor.
> 2. Find `"permissions"`, then the `"deny"` list inside it. If the file has no `"permissions"` section or no `"deny"` list, pick B below, and I'll show you the whole section to paste.
> 3. Add each missing rule to the `"deny"` list, in quotes, with a comma between rules: <the missing rules, ready to paste>
> 4. Save the file.
>
> A rule in `~/.claude/settings.json` applies to every Claude Code session, wherever you start Claude. A rule in a repo's own `.claude/settings.local.json` applies only when you start Claude in that repo. These rules block an action in every permission mode, including auto mode, according to the Claude Code docs: https://code.claude.com/docs/en/permission-modes.md
>
> These rules have limits. An `Edit` rule doesn't stop every shell command from changing a file. For example, `sed -i` can still change one. A `git` rule matches only the command as written, so it doesn't block a different form such as `git -C <repo> commit`. Claude Code's sandbox adds protection at the operating system level: https://code.claude.com/docs/en/sandboxing.md
>
For each repo, show the same steps with the repo's `.claude/settings.local.json` in place of `~/.claude/settings.json`, and say the rule applies only when Claude starts in that repo. When the person says they're done, read the file again with Claude's file tools and say which rules are now there.

## Write the setup file

1. Fill in every section of `setup-template.md` from this plugin with the confirmed draft. Write `not used` for an optional item the person skipped.
2. When the update step ran, show what will change and ask before saving. Skip this when the build-board skill handed over answers the person already gave, as "When the build-board skill runs this step" says.
3. Write it to `~/.claude/bug-bash/setup.md`, creating the folder if it doesn't exist. If the file already exists, keep its entries, add the new ones and make only the changes the person asked for. Archived entries move to the Archived section with the date.
   - **Overview:** rewrite the Overview section from the saved entries, as "Showing saved details" describes.
   - **Details file:** rewrite `~/.claude/bug-bash/setup-details.md` from the saved entries, with every group in full, as "Showing saved details" describes. Start it with the line "Written by the setup skill on [date]. Change your setup with `/bug-bash:setup`, not here."
   - Do both on every save: a first setup, the update step, and answers the build-board skill hands over.
4. Write the risk list to `~/.claude/bug-bash/risk-list.md`, starting from `risk-list-template.md` with the person's changes. If the file already exists, keep it and make only the changes the person asked for.
5. End with this message, and don't start the build-board skill:

   > Your setup is saved in `~/.claude/bug-bash/setup.md`, and your risk list in `~/.claude/bug-bash/risk-list.md`. You can change either one any time.
   >
   > - **To build a bug bash board:** type `/bug-bash:build-board`.
   > - **To add a project, change a tool, archive an entry or change the risk list:** type `/bug-bash:setup` again.

## Board layouts

Setup doesn't build a template board. The build-board skill starts each board from the plugin's packaged layouts in `board-layouts/`, and copies the text that's the same on every board from `board-text.md`. Save "packaged layouts" in the Board template section, unless the person gives the link to a template board of their own.

**Blanks in board text.** When board text keeps a blank for people to fill in, write it in square brackets, such as [feature name], never in angle brackets. The board is built from SVG text, where angle brackets mark code, so the words inside them get dropped.
