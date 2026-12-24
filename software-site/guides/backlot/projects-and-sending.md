# Projects, backups, and sending a copy

![The project change journal](images/history.png)

A Backlot project is one folder: `project.json` with attachments, issued PDFs, the journal and the backups beside it.

## Back the right thing up

Back up the entire project folder, not `project.json` alone. Attachments and issued call sheets live beside it.

## Undo and the journal

The History view lists changes with a note and offers Undo where it is available. Press `⌘Z` outside a text field to undo the latest eligible change. Sent call sheets and reports remain sent; their delivery records and changes they lock cannot be undone. History explains other blocked actions, including gaps in the journal.

1. Undo and redo add new entries rather than rewriting existing ones, so the journal is a complete record.
2. If an undo would overwrite a later edit, Backlot blocks it and names the conflicting entry.

## Backups and restores

1. Backlot writes a backup once a day, and before risky operations such as restoring, renumbering and sorting the board.
2. The thirty newest backups of each kind are kept, so a run of sorts or imports cannot push out the daily backups.
3. Restore one from the Home view. The restore is recorded in the journal and is undoable like any other change.

Backlot asks for a confirm before sorting, renumbering and draft re-imports apply.

## Send a project

1. File > Send a Copy, or Send a copy on the Home view.
2. Backlot saves one `.backlot` file holding the project, its history, attachments, saved call sheets and reports, then offers Mail, Messages or AirDrop.
3. The other person opens the `.backlot` file with Backlot.

When they send it back and you double-click it, Backlot recognizes the project and offers to replace your copy. Your own copy is saved first, as a `.backlot` file in the project's backups folder; files you keep in the project folder stay where they are.

To work in one project together instead of passing copies, see [Sharing a project](sharing.md).

Backlot cannot combine two sets of edits. While the other person has the project, leave your copy alone. If both copies changed, Backlot says so before replacing, and replacing keeps only theirs; choose Open as Separate Project to keep both side by side and go back from that saved backup whenever you want.

## Approving a send an assistant prepared

Claude, or another program on this Mac that uses Backlot, can prepare an email of a call sheet, a reminder, texts to the crew or a daily report, but it can't send any of them. The send waits until you approve it in the Backlot window.

1. A notification says what is waiting, for example "Claude wants to send the Day 4 call sheet", and a badge beside the share chip says how many sends are waiting. The Distribute panel and the daily report show a link to a send prepared for them.
2. Click the badge to open Approvals. Each card shows exactly what would go out: the account it sends from, the attachment and sides, the note, every recipient with how they stand on the sheet, and anyone skipped. Warnings come first: an issue the board has moved away from, people who aren't on the sheet, and contact details the program changed since a person last edited them.
3. Approve and Send asks once more, with Cancel as the default. Backlot then sends exactly what the card showed and the card follows the send to its end. For texts, Messages opens on this Mac with the texts ready, and sending them is up to you.
4. Decline sends nothing. You can tell the program why.

If the project changed after the program asked (a new issue, a changed address, another mail account), the card turns grey, lists what changed and sends nothing. Ask the program to prepare the send again. A request nobody answers expires after 24 hours.

Only this Mac's Backlot window can approve. A guest in a shared project never sees these requests. If another program started the project's service, for example an MCP client running its own, Approvals lists the requests but can't approve them until you close that program and open the project here.
