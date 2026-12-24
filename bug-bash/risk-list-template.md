# Bug bash risk list

The setup skill copies this file to `~/.claude/bug-bash/risk-list.md`, and you can change your copy any time. The build-board skill compares each story under test with each category's "Applies when" line, and puts the categories that match on the bug bash page.

Each category has the same three parts:

- **Applies when:** the kinds of change that make the category worth a tester's time.
- **Heavy hitters:** the few risks that cause the most trouble. The build-board skill rewrites these for each feature in the feature's risks panel on the page.
- **More to check:** the rest, for testers and organizers who want more ideas.

A category can leave out "More to check" when there's nothing more. To add your own, copy a category's layout. Keep each heavy hitter to one or two sentences, so it's quick to read.

## Screens and controls

**Applies when:** a story adds or changes a screen, form, field, button, menu or label.

**Heavy hitters**

- **Same words everywhere:** a status or label uses the same word on every screen. Calling something "Active" on one screen and "Joined" on another confuses people, and can split the numbers in reports.
- **Repeated clicks:** clicking or tapping a button several times fast, or pressing Enter, does the action only once.
- **Field formats and limits:** dates, numbers, addresses and masked values, such as the last four digits of an ID number, show and accept input the way people expect. That includes character limits, negative numbers and zero.
- **Menus on top, in the right place:** menus, pop-ups and drop-down lists open next to what opened them, and show in front of the page, not behind it.
- **Scrolling and small screens:** scroll bars and long content work on phones, especially Android, and in small windows.
- **Tab titles:** each browser tab's title says which page and which record it shows.

**More to check**

- Address line 1 and line 2, and whether a postal code lookup fills in the rest.
- Number fields: whether decimals are allowed, and whether a mouse or touchpad scroll wheel changes the value by accident.
- Zero in a number field: it may be wrong when placing an order but right when updating one, as a way to remove an item.
- Codes with a fixed set of values, such as a gender field with an "unknown" or "other" choice.
- Units and conversions, such as metric and imperial.
- A time picker that shows 15-minute steps from 12:00 AM to 11:59 PM.
- Sign-in choices such as Google, Apple ID with "Hide my email," fingerprint and face sign-in.

## Accessibility

**Applies when:** a story adds or changes a screen, form, pop-up, menu or anything a person clicks or types into.

**Heavy hitters**

- **Keyboard only:** every button, link and field can be reached and used with the keyboard alone.
- **Pop-up traps:** inside a pop-up, the keyboard moves through the pop-up, can't get behind it, and can get out of it.
- **Focus you can see:** the item the keyboard is on is easy to see.
- **Color contrast:** text and controls stand out from their background.

**More to check**

- Which accessibility standard the app has to meet, such as WCAG level AA or AAA, and which version.

## Dates and times

**Applies when:** a story shows, stores, compares or calculates a date or time, or anything that runs on a schedule.

**Heavy hitters**

- **Time zones:** users, servers and stored times in different time zones. A flight shows its departure in the departure city's time and its arrival in the arrival city's time. A dinner reservation shows the restaurant's time, not the phone's.
- **Whose clock:** whether a calculation uses the server's time or the person's device time.
- **Rolling over:** midnight, and the end of a day, month, year or fiscal year. Something that starts one day and ends the next.
- **Daylight saving time:** the switch to and from it.

**More to check**

- Date formats, such as month/day/year in the U.S. and day/month/year in many other countries.
- Statuses that change with time, such as Open Soon, Open, Closing Soon and Closed, instead of a plain switch between open and closed.
- Holds that expire, such as a booking that holds a seat for 15 minutes.
- Past and future appointments added out of order, to check that the soonest one shows first.

## Money and numbers

**Applies when:** a story calculates, stores or shows money, prices, tax, fees, quantities or other numbers.

**Heavy hitters**

- **Rounding:** cents and totals that have to add up exactly. A 2.95% fee on $10.12 is $0.29854, so where and when it's rounded matters.
- **Tax by place and item:** tax rates differ by location and by item, such as a refund at a store in a different state than the one where the item was bought.
- **Adding it up:** whether a total includes every charge, such as a charge plus a late fee, and leaves out what it should, such as refunds.
- **Field type:** a database field that stores fewer decimal places than the screen shows.

**More to check**

- Currency exchange.
- Sale prices.

## Things that change over time

**Applies when:** a story changes inventory, prices, statuses, or how records are removed or refreshed.

**Heavy hitters**

- **Old records keep old values:** after a price or tax change, reports and order history still show what each sale was at the time.
- **Inventory comes back right:** canceled orders and returned items go back into stock when they should, and damaged items don't.
- **Removing something:** whether it's hidden or truly deleted, and what else changes when it goes.
- **What refreshes when:** what triggers a refresh, and how often it happens.

**More to check**

- Lower prices for returned or used items.
- Holding the last item while someone checks out, so they don't find out at the end that it's gone.
- Reports, analytics and forecasts built from these records.

## Many users at once

**Applies when:** a story changes something more than one person can view or change, or something only one person can use at a time.

**Heavy hitters**

- **Two people, one record:** two people working on the same record at once.
- **One at a time:** anything only one person can use at a time. For example, a store cash drawer is assigned to one clerk, and nobody else can use it until that clerk closes it out.
- **Leaving partway:** canceling or leaving a page while it's still saving, and whether the save should stop too.
- **Speed with real amounts of data:** pages that slow down with many records, or reload after every change.

**More to check**

- Whether data is saved on the device or on the server.

## Test data

**Applies when:** a story reads, saves, imports or moves data.

**Heavy hitters**

- **Real-looking data:** data like existing users have, including their permissions, not only fresh test accounts.
- **Empty and duplicate values:** blank fields, missing values and duplicate records.
- **Odd characters:** special characters, text in number fields, such as a phone number typed with parentheses, and upper and lower case.
- **Moving data:** whether the story moves or converts existing data, and what happens to records made before the change.

## Location and language

**Applies when:** a story depends on where a person is, which language they use, or which country's rules apply.

**Heavy hitters**

- **Location rules:** features limited to an area, such as a whole state, one city, or within 500 feet of a building, and what happens when location access is turned off.
- **Country rules:** postal codes outside the U.S., and rules that differ by country. A VPN can help test this.
- **Language:** switching the language, and text that grows longer in another language.

**More to check**

- Military mailing addresses, such as APO and FPO.
- Privacy rules such as GDPR, which affect how data is deleted and what the terms of service and privacy policy say.

## Phones and device settings

**Applies when:** a story runs on phones or tablets, or shows text, dates or colors that device settings can change.

**Heavy hitters**

- **Android navigation:** test with gesture navigation on, and again with it off, which shows the three buttons at the bottom.
- **Device settings:** 24-hour time, another region's date format, larger font size, and light and dark mode.
- **Older app versions:** a phone app that hasn't updated yet still works with a newer server.

## Sign-in and choices

**Applies when:** a story changes sign-in, guest use, checkout, saved choices or what carries over from page to page.

**Heavy hitters**

- **What carries over:** what stays filled in or selected when moving between pages or tabs, and what should reset.
- **Guest or signed in:** signing in partway through, such as from the cart, and what happens to what the person already did.
- **Empty states:** what shows when there are no search results, on first use, and after deleting the last item.
- **Clearing and starting over:** a clear or X button in search fields.

**More to check**

- Saving a card during payment.
- Printing with Ctrl+P compared with a print button.
- Printed and PDF output: text wrapping, check boxes that always show as checked, fields that hide their contents, and fonts that look different on paper.

## Security and privacy

**Applies when:** a story shows, prints, exports or logs private data, such as health, financial or personal records, or changes sign-in, sessions, roles or who can see what.

**Heavy hitters**

- **Who can see it:** each role sees only what it should. Test with a role that shouldn't see the data, not only one that should.
- **Private data in the wrong place:** private data doesn't show up in a web address, an error message, a log, a file name or an export where it doesn't belong.
- **Signing out and timing out:** after signing out or timing out, the back button and a reopened tab don't show private data, and a shared computer doesn't keep the session.
- **A record of who did what:** when the app keeps an audit trail, changes to private data are recorded with who made them and when.

**More to check**

- Printed and exported copies: what's on them, and whether masked values stay masked.
- Two tabs signed in as different people.
- Changing a person's role while they're signed in.
- Emails, texts or letters that could reach a real person from a test environment.

## States you only get once

**Applies when:** a story changes how something looks or works before or at a first time, such as before setup or on first use, or changes something that moves through stages as days pass.

**Heavy hitters**

- **Empty states:** what shows before the first record exists. Once someone adds one, the empty state is gone for everyone who shares that data.
- **First time:** a first sign-in, a new user's first visit, a setup step nobody has finished yet, or a first-time offer such as a new-member discount.
- **Dates have states:** a hearing is in the future, today or in the past. Test data moves between states as days pass, so a record that worked yesterday may not work today. Test each state, and make new data when yours has moved on.
- **Once a year:** dates such as a tax filing deadline or the switch to a new year. Testers need records dated for them, or a way to change the test date.

**More to check**

- Test the once-only states first, and keep one untouched account, site or record for each tester who needs one.
- Before the bug bash, ask who can put a state back, such as a developer resetting the test data.

## Other systems

**Applies when:** a story sends data to, or reads data from, another system, such as a document store, a payment service, a file import or export, or another team's app.

**Heavy hitters**

- **What arrives:** the other system gets the right data, in the right format, once.
- **When it's slow or down:** what the person sees, and whether the data is sent again or lost.
- **Results testers can't see:** when the result shows only in the other system, someone checks it there.

**More to check**

- Files with unusual names, sizes or characters.
- Data the other system changes or turns away.

## Settings shared by everyone

**Applies when:** a story adds or changes a setting that applies to everyone at a site, store, team or account, not just to one person.

**Heavy hitters**

- **One change, every tester:** a setting one tester changes changes the app for every tester using that site. Agree on who changes it, and when.
- **Putting it back:** note the setting's value before changing it, and how to put it back, in "Test data changes."
- **What depends on it:** other screens and processes that read the setting, such as a run or a report that needs it set first.

**More to check**

- A setting that's locked while something is running.
- Settings that differ between test sites.

## Release

**Applies when:** a story adds a feature flag, changes the database, changes an API, or needs steps in a set order when it's released.

**Heavy hitters**

- **Check the logs:** look for new errors while testing, even when the screen looks fine.
- **Feature flags:** test with the flag on to create data, then with it off to make sure the feature is hidden.
- **Order of release:** database changes, content changes and API changes go out in the right order.
- **Older callers:** an API that changes before the phone app does still works with the current app, and versioned API endpoints still answer.

**More to check**

- A separate test environment that's clean enough to rehearse the release before it goes to production.
- Emails and other messages that a change could stop sending.
