---
name: story-qa-notes
description: Write short, QA-ready notes for one or more stories that say what changed in how a person uses the app, and answer questions about what those stories impact. Reads the stories from the work tracking system and the code changes from the repos named in the bug-bash plugin's setup file. Use when someone gives story numbers and asks what changed, what to test, release notes, or what a story will impact. Works on merged and unmerged stories, and only counts the story's own changes.
argument-hint: <story numbers...> [question about impact]
---

# Story QA notes

Written by Valerie Nielson and Miranda Michalski, pairing.

Turn one or more stories into short notes a tester can work from right away: what a person can now do, what they can no longer do, and what behaves differently, compared with how the app worked before the story.

## Input

- One or more story numbers, in whatever form the work tracking system uses, such as `4521`, `PROJ-4521` or `#4521`.
- Optionally, a question such as "what will these impact?", "do any of these touch payments?" or "what should we regression test?".

If no story numbers are given, ask for them. Don't guess.

## Rules

- **One yes before any check.** Before the person says yes to the list in Step 1, read only the setup file. Run no command, call no connector and read no other file. Don't rely on the session's permission mode to ask for you, because some modes run commands without asking. When another skill runs this one, that skill's list and the person's answer to it take the place of this skill's list.
- **Only what's on the list.** Run only the checks the person said yes to. If a step needs a check that isn't on the list, ask before running it.
- **How to ask.** End each message with the question and its options, with nothing after them. Put everything the person needs to read first above the question, such as what you found, why you're asking and what happens next. Give each option a letter, a short bold label, then what happens if the person picks it, so the person can reply with just the letter. Each message has at most one lettered question, and it comes last. When a message asks several numbered questions, their choices are bold names with no letters, with the default marked, and the person answers with the number and the name, such as "2: exploratory." When the answer is something the person types, such as story numbers, one option says what to type. When the person may not know the answer, offer "not sure" as an option and say what you'll do with that answer.
- **One plain command per call.** Run one plain command in each tool call: no loops, no `cd` first, and no commands joined with `&&`, `||`, `;` or `|`. To run git in a repo, use `git -C <repo> <command>`. In most permission modes each tool call brings its own approval prompt, and a joined command can bring one the person didn't expect.
- **When a command is refused.** Say which command was refused and which check needed it. Skip only that check, and go on with the others. One refused command doesn't mean the next one will be refused, so try each one. List the skipped checks with what the person can type in their place.
- **Read only.** Don't commit, push, check out branches, change files, or change anything in the work tracking system. Return the notes as text. When another skill runs this one, that skill decides where the notes go.
- **What a person sees and does.** Describe what a person can click, type, see appear or disappear, and how the screen behaves. Leave out colors, spacing, fonts, styles, component names, endpoints, data structures, services and tests.
- **Changes only.** Compare with how the screen worked before the story. Things that were removed, hidden, disabled, renamed or moved matter as much as things that were added.
- **This story only.** Ignore anything merged after the story. Do include the story's changes to things that earlier stories built.
- **Short.** Bullets, a few words each. A tester should be able to skim a story's notes in under a minute.

## Step 1: Find the setup and ask before checking

Read `~/.claude/bug-bash/setup.md` if it exists. It names:

- the work tracking system and how to connect to it
- where the code repos live
- where specs are: from the cards, or a folder, repo or link

Skip every entry in the setup file's Archived section. When the setup file has more than one work tracking entry or code entry, ask which to use, one question at a time, and list the entries by their short names. Skip these questions when another skill ran this one and passed along the picked entries.

If there's no setup file, ask where the repos are and how to read the stories. If there are no repos to read, write the notes from the story text only, and say at the top of each story's notes: "From the story text only. The code wasn't checked."

Unless another skill ran this one, show this list, numbered and filled in from the setup file or the person's answers, and wait for the answer:

> Before I check anything, here's every check I'd like to make.
>
> 1. **<Work tracking app>, for stories:** read <story numbers>, so I know what each story meant to change. I'd use <connector or command line tool>. This only reads.
> 2. **Your code in <repo folder>:** find what each story changed, and read each story's spec, found from its card<, or in <spec location>>. I'd run git commands in each repo, such as `git log`, `git branch` and `git diff`, and read the spec files. These only read.
> 3. **`git fetch` in <repo folder>:** I read only the copies of your repos on this computer. A fetch updates their copies of the remote branches first, so stories merged since your last fetch show up. I'd run `git fetch` in each repo. It doesn't change your files or your branches. If you skip it, I use your copies as they are, and stories merged on the remote since your last fetch won't show up.
>
> A password manager such as 1Password may ask you to approve a tool, such as `git fetch`. That request comes from the password manager, not from this skill.
>
> **Checks: may I run them?**
>
> - **A. Yes to all:** I run every check on the list.
> - **B. No to all:** I run none, and ask you instead.
> - **C. Skip some:** give the numbers of the checks to skip, such as "C, skip 3."

When the person skips the stories check, ask them to paste each story's title and description. When they skip the code check, write the notes from the story text only, with the line above.

## Step 2: Read each story

Read each story's title, description and acceptance criteria from the work tracking system, read only. Use them to understand what the story meant to change. The spec is the source of what should happen. The code is the source of truth for what it did change.

Then find each story's spec. A spec says what the story is meant to do, such as a spec, design or plan document.

- **Follow the card.** Follow any spec, design, plan or work record the card names or links to. A card may name a work record, such as a plan, that names the spec in turn. Follow that too. When the spec is only on a web page that no check on the list can read, ask the person to paste it, or use the card's own text.
- **Look up a name.** When the card gives only a name, look it up in the setup file's spec location. When there isn't one, look in the repos in the code folder, including repos that hold only documents. Search file names first, then file contents.
- **Use the story's own criteria.** When a work record lists which of the spec's criteria its story must pass, such as "Done when AC-6 and AC-5.8 pass," use that list. Otherwise, use the spec's criteria that match what the story says it changes.
- **When no spec turns up,** use the card's own text, and say so at the top of the story's notes: "No spec found. From the card's text."

Read the spec, read only. Keep its name, its web address when it has one, and the criteria the story must pass.

## Step 3: Find the repos

List the folder the setup file names, and treat every folder in it that is a git repo as a candidate. Skip repos that hold only documents, specs or knowledge bases when listing changes. You may read their files to understand a story's intent.

Only when the person said yes to `git fetch`: in each repo, run `git fetch --quiet` first if a remote is reachable, so merged work shows up.

When the fetch doesn't run in a repo, because the person skipped it, a setting blocked it or the remote server couldn't be reached, show this in the chat and wait for the answer. When another skill ran this one, tell that skill instead, so it shows the message.

> The fetch didn't run in <repos>, because <you skipped it / your Claude Code settings block `git fetch` / the remote server couldn't be reached>. I'll use the copies on your computer, so stories merged on the remote since your last fetch won't show up in the notes. To include them, run `git fetch` in those repos yourself first.
>
> **Fetch: how should I go on?**
>
> - **A. Fetched:** I ran `git fetch` myself. I'll read the repos again.
> - **B. Continue:** use what's on my computer.

When the person picks A, read the repos again. When they pick B, go on with the local copies, and put this line at the top of each story's notes that used a repo without a fetch:

> From the copy of the repo on this computer, without a fetch. Work merged on the remote since the last fetch may be missing.

## Step 4: Find each story's changes

Search each repo's commit messages and branch names for the story number. Teams write it in different ways, such as `4521 Add a filter`, `[4521]` or `#4521`, so search for the number itself and don't ask the person how their team writes it:

```bash
git log --all --oneline --grep='<story number>'
git branch -a --list '*<story number>*'
```

A number right after "Merged PR" is the pull request's number, not a story's. Don't count a commit as the story's when the story number shows up only in that spot.

A commit can also mention another story's number, such as "follow-up to 4521." Before using a commit, read its title and full message, and count it as the story's only when it says the work is for this story. When you can't tell, compare its change with what the story says it changes. If it's still not clear, leave it out, and name the commit in the story's notes so a person can check.

Find the repo's main branch (`git symbolic-ref refs/remotes/origin/HEAD`, usually `main` or `master`). Then work out the story's change set, using only commits that belong to the story:

- **Merged with a merge commit:** the change is that merge commit compared with its first parent: `git diff <merge>^1 <merge>`. If the story has more than one merge in the same repo, do each one and combine them.
- **Merged as one squashed commit:** the change is that commit compared with its parent: `git diff <commit>^ <commit>`.
- **Not merged yet** (only a branch): compare the branch with where it split off: `git diff $(git merge-base origin/<main branch> <branch>) <branch>`. Say in the notes that the story isn't merged yet.

This leaves out everything merged after the story, and keeps the story's changes to earlier work.

If the spec or the story's text and the code disagree, describe what the code does, and mention the gap.

## Step 5: Read the change as a person using the app would

- **Screen code** (pages, templates, views, components, mobile screens): read closely. Look for buttons, links, inputs, dropdowns, checkboxes, columns, tabs, dialogs and messages, and for what's shown, hidden, enabled or disabled, and when. Look for behavior too: what's remembered or cleared, sort order, paging, focus, keyboard use and navigation. Ignore style-only changes unless they hide or show something.
- **Server code** (APIs, services, jobs): include a change only if a person would notice it on screen, such as a new error message, a different sort order, a validation rule, records that now show up or no longer show up, or a new limit.
- **The merge or pull request description** (`git show -s <commit>`): it often has a testing section that says the intended behavior. Check it against the change.
- **Flags and permissions:** look for the feature flags and the permissions or roles the change adds, removes or checks. That includes calls to the flag tool the setup file names, such as LaunchDarkly, flag names in configuration files, role or permission checks in the code, and permission rules in configuration or infrastructure files, such as IAM policies. For each one, note its name, whether the story adds, removes or checks it, and the file where you found it. These are easy to miss because they're set once and forgotten, so look even when the story text doesn't mention them.
- **Not testable yet:** if something is visible but not wired up, such as a button that does nothing or a field that's saved but not used, list it under **Not testable yet** and name the story that finishes it, if one is mentioned.

## Step 6: Write a section for each story

Order the stories by merge date, oldest first. Unmerged stories go last. Use this format, and leave out any heading that has nothing under it, except **Flags and permissions**. When the code was read, that heading is always there, so testers know it was checked:

```
**Story <number>, <short title>**
*<Area > Screen>* · <merged YYYY-MM-DD | not merged yet>
Spec: <name and web address, or name only> · criteria: <the criteria the story must pass> | No spec found

**Added**
- <new thing the person can do or see>

**Removed or hidden**
- <thing that's gone, hidden or disabled, and when>

**Changed**
- <what works differently now than before>

**<Behavior heading, such as "Selection should stay when you:">**
- <step a tester can try>

**Keyboard**
- <keyboard or focus behavior, if it changed>

**Not testable yet**
- <visible but not hooked up, and the story that finishes it>

**Flags and permissions**
- <flag or permission name>: <adds, removes or checks it>, in <file>
- or: None found in this story's code.
```

When another skill ran this one, also give that skill the flags and permissions for each story as a list, so it can compare them with the saved lists. Give it each story's spec too: its name, its web address or none, and the criteria the story must pass, or "not found."

For behavior that depends on what happened before, write two lists from the tester's point of view, such as "should stay when you:" and "should clear when you:", so each bullet is a step they can try.

## Step 7: Impact across all the stories

When there's more than one story, or the person asked a question, add this after the story sections:

```
**Combined impact**
- **Screens touched:** <screen> (<story numbers>), ...
- **Overlap:** <screens or features more than one story changes, and how they interact>
- **Shared pieces changed:** <shared piece changed by a story, and the other screens that use it>
- **Regression check:** <short list of existing screens or flows worth a quick look>
```

To fill in **Shared pieces changed**, search the repo for other uses of anything shared that a change touched, such as a component, helper or style. List only screens a person would recognize.

If the person asked a question, answer it directly under **Answer**, above Combined impact, in a few bullets drawn from the changes. If the changes can't answer it, say so.

## Before you reply

- Every bullet is something a tester can see or do. Remove anything about styling or code.
- Removed or hidden things are listed, not only new ones.
- Nothing comes from work merged after the story.
- If a story number had no matches in any repo, say that clearly, and don't make up notes for it from the code.
