# Writing and formatting

Cold Open types like Final Draft: elements switch automatically as you write, and Return and Tab follow the same flow.

![A script open in Cold Open](images/01-script.png)

## Elements

Every paragraph in a screenplay has an element type. The Format menu and the toolbar list them all:

| Element | Shortcut |
| --- | --- |
| Scene Heading | `⌘1` |
| Action | `⌘2` |
| Character | `⌘3` |
| Parenthetical | `⌘4` |
| Dialogue | `⌘5` |
| Transition | `⌘6` |
| Shot | `⌘7` |
| General | `⌘0` |
| Lyrics | `⌘9` |
| Cast List | `⌘8` |

Other elements have no shortcut but appear in the same menu: New Act, End of Act, Section, Synopsis, Note.

Choose Character with `⌘3`, or press Tab in an empty Action paragraph. Type the character's name, then press Return once to start Dialogue.

Return advances to the next element in screenplay order. What follows what is editable in Settings > Editor (each element's "After Return, start a new" choice). Bold `⌘B`, italic `⌘I` and underline `⌘U` work as usual.

SmartType suggests character names, locations, transitions and times of day while you type. You can add or exclude entries per project in Settings > SmartType lists.

## Dual dialogue and acts

- Script > Make Dual Dialogue (`⌘⌥D`) places two speeches side by side.
- Format > New Act and Format > End of Act mark act breaks. Templates place them on their own pages.

## Templates

File > New from Template… starts a script with a template's layout and act structure:

- Feature screenplay, standard US layout.
- One-hour TV drama, a teaser and five acts.
- Half-hour single-camera comedy, a cold open, three acts and a tag.
- Multi-camera sitcom, double-spaced dialogue and lettered scene numbers.
- Stage play, centered character names and wide dialogue.

To change an existing script's layout, use Format > Document Layout and Templates…. You can edit margins and every element's indents, spacing, caps and alignment. The commit is one undoable edit and a preview shows the new page count before you apply it.

## Pasting scripts and Smart Paste

Four paste choices live in the Edit menu:

1. Paste (`⌘V`) preserves screenplay elements and inline formatting when you paste from Final Draft, Fade In, WriterDuet, Arc Studio, Highland, Google Docs, Fountain, or another Cold Open script.
2. Paste and Match Style (`⌘⌥⇧V`) pastes plain text into the current element without splitting or reformatting it.
3. Edit > Paste Literal Text inserts the clipboard text literally into the current element with no interpretation.
4. Edit > Smart Paste / Clean PDF Text… (`⌘⇧V`) previews screenplay guesses before inserting and never drops lines. For text copied from a PDF, suspected page numbers, headers and footers start unchecked so you tick only the lines you want removed, and lowercase continuation lines join only if you turn that option on.

Nothing is discarded without a preview. One Undo restores the original draft.

## A reference script beside yours

File > Open Reference Script… opens another script in the Reference right panel, read-only, to read and copy from while you write. You can also drop an `.fdx`, `.fountain`, `.screenplay`, `.spmd` or `.txt` file on the panel. Jump to a scene from the menu at the top. Copied text pastes into your script with its element types. Cold Open never saves the reference file. Choose another… swaps it, Close puts it away, and the panel's edge drags wider.

## Rhyming dictionary

Tools > Find Rhymes for Word (or the Rhymes right panel) searches an offline rhyming dictionary built into the app. Nothing goes to the network.

- Opening the panel looks up the word under your cursor, or the last word of a selected phrase.
- Results group perfect rhymes by syllable count, followed by last-syllable rhymes and near rhymes.
- Rare words, names and places stay hidden until you check Include rare words.
- Click a word to copy it; press Return on a word, or click `↵`, to insert it at your cursor.

## Finding things

- Edit > Find… (`⌘F`), Find Next (`⌘G`), Find Previous (`⌘⇧G`).
- Edit > Find and Replace… (`⌘⌥F`) shows the changes before it applies them.
- Edit > Search Across Script Files… searches the saved versions of up to 30 scripts you choose. It looks nothing up with AI and indexes nothing outside the dialog.

## Renaming characters

Script > Rename Character… lists every character with its speech count and the names that appear in action lines. Choose one, type the new name, and every cue and capitalized or title-case mention changes. Characters who only appear in action lines are also listed so you can rename them too.

## Document tabs and focus

- File > New Document Tab (`⌘T`) opens another script in a tab; `⌃Tab` and `⌃⇧Tab` move between them. Each tab keeps its own save state and undo history.
- View > Focus Mode (`⌘⇧F`) hides both sidebars; Escape brings them back.
- View > Typewriter Mode keeps the line you type near the center of the window.
- View > Zoom In (`⌘=`), Zoom Out (`⌘-`), Actual Size (`⌘⌥0`), Fit Script to Width. Fixed percentages stay fixed when a sidebar opens; Fit width resizes.
