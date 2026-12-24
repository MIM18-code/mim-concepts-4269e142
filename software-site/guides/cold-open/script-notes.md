# Script notes and project material

Two note systems, each with a different job:

- Script notes ride along with the screenplay and reach Final Draft as script notes.
- Threaded notes, bookmarks, cuts and beats stay in your `.screenplay` file. [Alternate dialogue](#alternate-dialogue) also travels with a Final Draft script.

## Script notes

![Script notes panel](images/panel-fdxNotes.png)

Script notes are pinned to a passage in the script. They follow the text as you edit, never print, and export to Final Draft as script notes.

1. Select the passage the note is about.
2. Choose Tools > New Script Note… (or open the Script Notes panel via Tools > Script Notes or View > Show Script Notes and choose New at selection…).
3. Type the note text, set an Author name and a color, and save.

Notes whose text moved away from their anchor become orphans; you can reattach them explicitly. Cold Open retains any uncommon Final Draft range data it does not understand instead of guessing a new range. Notes round-trip through Final Draft 13.

## Notes, bookmarks, alternatives, cuts and beats

![Notes panel with project material](images/panel-rewrite.png)

The Tools menu keeps them together: Tools > Notes, Bookmarks and Alternatives opens the panel, and the shorter items create each kind:

1. Tools > New Note (`⌘⇧M`): a small floating box that saves as you type, attached to the line the caret is on. Press Dictate to talk instead of typing, and `⌘↵` or Esc when you're done. Tools > New Note with Title… opens the longer form.
2. Tools > New Bookmark… (`⌘⇧B`): a mark at a spot in the script.
3. Tools > Save Selected Passage to Cuts…: keeps a copy of selected text and formatting without deleting anything from the draft.
4. Tools > New Alternative…: alternate wording. The script is unchanged until you swap it in, and the swap is reversible.
5. Tools > New Beat…: a planning idea that lives in Beats and the Canvas.

The panel groups them under Project material with filters: Notes, Bookmarks, Alternatives, Cuts, and Include resolved notes. Searching filters them as you type.

Save a `.screenplay` master to keep all the project material. Only the active wording prints.

## Alternate dialogue

1. Place the caret in a dialogue paragraph. Choose **Tools > New Alternative…** and write a different take. **Keep alternative** saves it without changing the speech on the page.
2. Choose **Script > Alternate Dialogue** to see saved takes, including those that came from Final Draft. Search by speaker or wording. **Go to text** shows the line in context.
3. Choose **Swap into draft…** to make a take active. The previous line becomes an alternative. Press `⌘Z` to reverse the swap. If Track Changes is on, rejecting the swap also puts both lines back.

Saving or exporting a full Final Draft file shares the other takes attached to dialogue, even when you haven't swapped them in. Keep private experiments in the Dialogue Desk. Project names, authors, unfinished Dialogue Desk drafts, unattached wording and alternatives to action, lyrics or parentheticals stay in the `.screenplay` file. Fountain and PDF include only the active take.

If Cold Open cannot interpret a group of takes, it keeps the original FDX data and warns you. The editor can hold up to 400 project items, including alternate lines.

## Brainstorm

Click Brainstorm, left of Write in the title bar, and the caret is already in a new note. Type an idea, or press Dictate and talk; the microphone only starts when you press it. The note saves as you go.

Press `⌘↵` or Done to finish the note and start the next one. Your open notes are listed under the box, where you can edit, resolve, reply to or remove them. Brainstorm notes aren't attached to a line in the script, and they also appear in the Notes panel.

## Since last time

When notes arrive while you're away, from the iPhone or a co-writer, the status bar shows how many are new. Click it, or choose Tools > Notes Since Last Time, to see them in a tray where you can resolve a note, pin it to the passage at the caret, or dismiss it.

## Editing character dialogue as a block

Tools > Edit Character Dialogue… (the Dialogue Desk) shows one character's speeches all in context: the parenthetical before, the following beat after. Edit the real source paragraphs there; the field edits apply back to the script with the normal undo and revision handling, and Apply to script is per speech.
