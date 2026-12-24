# bug-bash

Builds a bug bash board and a bug bash page. The plugin reads the stories under test, writes a plain-language note on what each story is about, and makes two things: a page that someone walks everyone through at the kickoff and testers reopen while testing, and a shared board where testers test and drop their findings.

- **What it reads:** the stories and open bugs in your work tracking system, and, if you allow it, your code.
- **What it writes:** a new board for each bug bash in your whiteboard tool, or a markdown file when it can't connect to one, a page for each bug bash as one HTML file on your computer, and three files on your computer: a setup file with your projects' details, a details file that shows the same details laid out for reading, and a risk list.
- **What it never changes:** your stories, bugs, code, feature flags or permissions.

## Before it checks anything

- **Connector check:** the setup skill first says it's checking, then looks at Claude's own list of connectors. A connector is a link Claude uses to read an app. This look doesn't use any connector.
- **One pick message:** the setup skill asks, in one message, which app you use for work tracking, for the bug bash board and for logs, which folder holds your code, and where your specs are. A spec says what a story is meant to do. By default, the skills find each story's spec from its card, so you only answer when your specs are stored somewhere the cards don't point to. Each option says whether Claude has a signed-in connector for it, a connector that isn't signed in, a command line tool it hasn't checked yet, or no way to reach it. For an app Claude can't reach, you paste what it needs, or Claude points you to the app maker's setup page.
- **The list comes first:** each skill shows every check it wants to make, one line per app: what it is, what the skill does with it, then what it uses or runs. It waits for one yes. Before that, it reads only its setup file and Claude's own list of connectors.
- **Skipping:** you can say no to the whole list or skip any check. For a skipped check, the skill asks you a question and you type the answer.
- **Safeguards (optional):** with your yes, the setup skill reads your Claude Code permission settings to see whether they stop Claude from editing files, committing or pushing in your repos. If they don't, it suggests rules you could add, as one line in the setup draft, and walks you through adding them if you want to. You can skip this, for example if you use Claude to write code in those repos. It never changes your settings.
- **Stories:** you can name the columns that mean a story is ready for testing, or give a list of story numbers at each bug bash.
- **Password manager:** a password manager such as 1Password may ask you to approve a tool, such as `gh` or `git fetch`. That request comes from the password manager, not from the skill.

## Skills

| Skill | Command | What it does | When to run it |
|:---|:---:|:---:|:---:|
| `setup` | `/bug-bash:setup` | Asks about your project's tools, writes your setup file and copies the risk list | Once, and again to add a project, change a tool, archive an entry or change the risk list |
| `build-board` | `/bug-bash:build-board` | Asks about this bug bash, reads the stories and builds the board | Before each bug bash |
| `story-qa-notes` | `/bug-bash:story-qa-notes` | Writes short notes on what a story changed for the person using the app | The build-board skill runs it, and you can run it on its own |

## Setting it up

1. Install the plugin. You need [Claude Code](https://claude.com/claude-code). On Windows, install [Git for Windows](https://git-scm.com/downloads/win) first. In Claude Code, type these two commands, one at a time:

   ```
   /plugin marketplace add michalskiqa/mmichalskiqa-skills
   ```

   ```
   /plugin install bug-bash@mmichalskiqa-skills
   ```

   The first command adds this collection of skills. The second installs the bug bash plugin from it. If Claude Code says to run `/reload-plugins`, type that too. To get a newer version later, type `/plugin`, open the **Installed** tab, choose bug-bash and choose **Update now**.

2. Type `/bug-bash:setup`. After its checks, it shows a draft of your whole setup, filled in from what it found and from defaults. You fill in what it couldn't find and correct the rest in one reply. It writes your setup file to `~/.claude/bug-bash/setup.md`, and your risk list to `~/.claude/bug-bash/risk-list.md`. The setup file holds your projects' details, so keep it out of any repo. Setup doesn't build anything in your whiteboard tool.
3. Type `/bug-bash:build-board` a few days before the bug bash. It asks for four answers, each with defaults filled in: the review and checks, this bug bash, the questions after the story notes, and the build. You can reply "all defaults" or change only some.

`setup-template.md` shows every item the setup file holds, and `risk-list-template.md` is the starting risk list. `board-layouts/` holds the board layouts for each kind of bug bash, and `board-text.md` holds the text that's the same on every board. Change those to change every new board.

**Several projects:** one setup file holds all your projects. Each entry has a short name you choose and the project it belongs to. When you ask for a bug bash, name the project and anything else you know, such as "bug bash for Client A's mobile app, using the Ready for QA column." The build-board skill asks only about what you didn't name.

**Keeping it current:** each time you build a board, the build-board skill shows what's saved for your project and asks whether it's still current. If something's changed, it runs the setup skill's update step, then goes on with the bug bash. Out-of-date entries can be archived: they move to an Archived section at the end of the setup file, and the skills skip them.

## Flags and permissions

Feature flags and permissions are often set once and forgotten, so testers may not know they're there. Before each bug bash:

- **story-qa-notes** lists the flags and permissions each story adds, removes or checks, such as LaunchDarkly flags or IAM policies, or says none were found.
- **The build-board skill** compares them with the ones saved in your setup and marks new ones. With your yes, it also searches the whole code and lists what's changed since setup. It doesn't change any settings. It puts them on the page's "Feature flags and permissions" screen, which names the flags and permissions for every feature and says when there are none, and offers to save new ones to your setup. Setup doesn't search the code, so the first board's search makes the first saved list.
- **When a saved one is missing,** the build-board skill searches the history for the commit that removed it, and sorts it as deleted, renamed or not found in the history. It shows the evidence and asks before it archives or renames anything. When an earlier search saved something that was never a flag or permission, the skill archives it quietly, without asking. A move to another repo looks like a delete, and a flag deleted from the code can still exist in the flag tool, so it says both.

## Risk list

The risk list groups common risks into categories, such as screens and controls, dates and times, and money and numbers. Each category has an "Applies when" line, a few heavy hitters and more to check. Before each bug bash, the build-board skill matches the categories to the stories under test. The page shows each feature's risks in a panel, under each category that matched its stories, rewritten for that feature. The Risks screen lists the matched categories by name, with the features each one applies to. The build-board skill asks which risks to show: the heavy hitters, everything that applies, or the heavy hitters plus the full list. You can add your own risks during setup or any time after with `/bug-bash:setup`.

## What every bug bash gets

**The page,** one HTML file that shows one screen at a time, with a "Test it on the board" button in the upper right corner of every screen, tabs at the bottom, Back and Next, the arrow keys, and Light, Dark and System themes. Each screen has its own address, so you can link a tester straight to a feature.

- **Start:** the title with the bug bash date, a link to the board, and one card per feature.
- **Setup:** where to test, devices, test accounts, testing constraints, design prototypes when your setup has any for the features under test, and what happens after the bug bash.
- **Recording what you find:** adding a finding and pasting screenshots.
- **Feature flags and permissions:** the flags and permissions for every feature, with "none" when there are none, and an on and off test for each new permission.
- **One screen per feature:** a Risks button that opens the feature's risks in a panel, its open bugs, and a short note on what each story is about, with a link to the story and a line naming its spec and the criteria it must pass.
- **Risks:** the matched risk categories, under Primary focus and Secondary focus, with the features each one applies to. Clicking a feature opens its risks in a panel.

The skill saves the page on your computer. It doesn't host it.

**The board,** which holds only what testers test from and write in:

- **Start here:** where to find the page, adding a finding, pasting screenshots, and the tags with what each one means.
- **Testers fill in:** who's testing with what, and test data changes.
- **One column per feature,** in shorthand. What it holds depends on the kind of bug bash, which the build-board skill asks about:
  - **Exploratory:** the feature's scope, where to find its risks on the page, and its workflows as it works now, each in its own box with lettered steps, and testers try the features the way a user would.
  - **Story checklist:** the scope, where to find the risks, workflows, and a checklist from each story's spec. Without a spec, the checklist comes from the card's acceptance criteria, then its description.
  - **Both:** the scope, where to find the risks, workflows and checklist, then a line to explore.
- **A findings area for each feature,** plus one for findings not tied to one story. Each area starts with the tags and a link to what they mean. Testers copy a tag's icon to the front of each sticky note: ✅ Verified, 🐛 Bug, ⛔ Blocked, ❓ Question, 💡 Suggestion, 🎨 Formatting or ✏️ Text Update. Setup lets you rename, add or take out tags.
- **A board name** built from the pattern you pick in setup, such as the team and date, always with the bug bash date.
- **A sharing choice:** the build question asks whether you'll share the board yourself or want it shared with people you name.

## How long it takes

These times come from one test run with four stories, counting 2 minutes for each answer you give.

- **Setup:** about 20 minutes.
- **Building a board:** about 20 minutes for four stories. More stories take longer.

## Three ways to run the testing

The build-board skill asks which ways you want, and you can mix them:

- **Open exploring:** each tester uses the feature columns as a guide and tries whatever they think could break. It finds surprises, but two testers may try the same things and miss others.
- **Test scenarios:** the skill writes scenarios for each feature, each with numbered steps and an expected result. Each scenario's steps are written down, so you can see which scenarios were run and by whom. The skill can also assign the scenarios to testers, so every scenario is covered and nobody repeats someone else's.
- **Assigned rounds:** the skill writes test scenarios, groups them into rounds, and gives each tester their scenarios for each round. Everyone in a round starts at the same moment, which can catch problems that only show up when several people work at once. The next round starts when the checks for the round before it are done. The board gets a run sheet with each scenario's round, tester and settings, and one card per tester, and the page's Setup screen says how the rounds run.

With test scenarios or assigned rounds, the board can also hold:

- **A checker's checklist:** for someone who checks results outside the app's screens, such as an email inbox or another system the app sends data to.
- **Shared checks:** the checks every tester does after every scenario.

Any bug bash can also have:

- **Ambiguous outcomes,** on the board: decisions the AI made because nobody explicitly said how something should work. Testers check that each decision is reasonable for what the feature is trying to do.
- **A naming pattern for test data,** on the page's Setup screen: when testers can see each other's records, so each person can find their own.

## What you need

- **Claude Code**, because this is a Claude Code plugin. Only the person who builds the board needs it. Testers need only the board and the page.
- **A connection to your work tracking system**, such as an MCP connector or a command line tool that's signed in. Without one, you can paste a list of story numbers and their descriptions.
- **The code repos on your computer**, if you want story-qa-notes to read what each story changed. Without them, the notes come from the story text only.
- **A connection to your whiteboard tool**, such as an MCP connector for Miro. Without one, the build-board skill writes a markdown file instead.
- **Python 3** on your computer, for the page builder. Without it, the skill gives you the page's data file, and no page.
