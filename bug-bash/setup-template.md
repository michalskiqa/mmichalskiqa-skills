# Bug bash setup

The setup skill fills in this file. The build-board skill reads it before each bug bash. Keep your filled-in copy at `~/.claude/bug-bash/setup.md`, outside any repo, because it holds your project's details.

One file holds all your projects. Each section can hold more than one entry, such as two work tracking apps, two code folders or three test setups. Give each entry a short name, such as "Azure DevOps" or "Linear, client B," and the name of the project it belongs to, such as "Client A, mobile app." An entry several projects share lists each project. When you ask for a bug bash, name the project, and the build-board skill uses that project's entries.

You can change this file any time. Each time you build a board, the build-board skill shows what's saved for your project, so you can update it or archive what's out of date. Archived entries move to the Archived section at the end, and the skills skip them.

The risk list is in its own file, `~/.claude/bug-bash/risk-list.md`.

Leave a line as `not used` when it doesn't apply.

## Overview

The setup skill rewrites this table each time it saves. Don't edit it by hand: change the entries below instead.

| # | Entry | Saved |
|---:|:---|:---|
| | **[group]** | |
| 1 | [short name] | [what's saved, in about 8 words] |

## Work tracking

One entry per app. An entry can list several boards or teams.

### <entry name>

- **Project:** <project name>
- **System:** <such as Jira, Azure DevOps, Linear or GitHub Issues>
- **How Claude connects:** <MCP connector name, or command line tool and how it signs in>
- **How stories group into features:** <such as parent Feature card, Epic, label, or not used>

| Board or team | Where to read | Stories under test |
|:---|:---:|:---:|
| <board or team name> | <organization, project, board or team names> | <ready-for-testing columns or statuses, such as "QA, Merging", or "story list given at each bug bash"> |

## Code

One entry per folder of repos.

### <entry name>

- **Project:** <project name>
- **Repo location:** <folder that holds the repos>
- **How commits name a story:** <such as "Merged PR 123: title (TICKET-456)", or the branch name, or not known yet>, <confirmed or not confirmed>

## Specs (optional)

Where each story's spec is found. A spec says what a story is meant to do.

### <entry name>

- **Project:** <project name>
- **Where specs are:** <from the cards, or the folder, repo or link where they're stored>

## Environments

One entry per setup people test in. A setup can mix pieces, such as the app's screens running on your own computer connected to a shared test backend.

### <setup name>

- **Project:** <project name>
- **How to open the app:** <URL, command or app>
- **Test data:** <database, tenant, store or account set testers use>
- **Notes for testers:** <anything testers should know when they open it, such as a colored banner that shows they're on the test site, or not used>

## Design prototypes (optional)

One entry per prototype. The page's Setup screen links the prototypes for the features under test.

### <prototype name>

- **Project:** <project name>
- **Link:** <URL>
- **Features it covers:** <feature names>
- **Notes for testers:** <such as "walk through the workflow" or "use it to set up data," or not used>

## Devices

### <entry name>

- **Project:** <project name>
- **Devices:** <such as Chrome and Safari on desktop, iPhone, Android tablet, desktop app>

## Test accounts

### <entry name>

- **Project:** <project name>
- **Accounts testers sign in with:** <shared test accounts, their own accounts, or both>
- **How a tester gets one:** <who to ask or where to request it>

## Feature flags (optional)

### <entry name>

- **Project:** <project name>
- **Flag tool:** <such as LaunchDarkly, a tool the team built, or not used>
- **Where flags are set:** <link or who sets them>
- **Flags found in the code:** <list, or not searched>

## Permissions (optional)

### <entry name>

- **Project:** <project name>
- **How the app controls access:** <such as roles, permissions or groups, or not used>
- **How a tester gets a permission:** <who to ask or where to set it>
- **Permissions found in the code:** <list, or not searched>

## Logs and errors (optional)

### <entry name>

- **Project:** <project name>
- **Tool:** <such as Datadog, New Relic or Sentry, or not used>
- **Link testers can watch:** <URL>

## Whiteboard

### <entry name>

- **Project:** <project name>
- **Tool:** <such as Miro, FigJam or Mural>
- **How Claude connects:** <MCP connector name, or not connected>

Without a connection, the build-board skill writes a markdown file with the same sections.

## Board names

One line per project.

- **<project name>:** <team and date, team and sprint, team and feature numbers, or the person's own pattern>

## Finding tags

### <project name>

Every board shows all the tags, as one list.

- **Tags:** <such as Verified, Bug, Blocked, Question, Suggestion, Formatting, Text Update>
- **<tag>:** <what it means>

## Board template

One line per project.

- **<project name>:** <packaged layouts, or the link to a template board of your own>

## Testing constraints

One line per constraint. Start each line with the project it belongs to.

- **<project name>:** <anything that limits how people can test>

## Archived

Entries moved here are skipped by the skills. To bring one back, run `/bug-bash:setup` and ask for it.

- **<entry name>, from <section>:** archived <YYYY-MM-DD>. <the entry's lines, as they were>
