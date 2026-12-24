# Handoff to Backlot

Backlot is MindInMotion's separate scheduling and production app for breakdowns, schedules, budgets and call sheets. Link a Backlot project only if you are syncing this script with production. Cold Open sends it the script, its breakdown tags, and the scene identity needed for revisions to line up.

## Find and link your Backlot project

Open your production in Backlot. In Cold Open, open the script you want to send. Choose **File > Review Draft in Backlot…** or open **Production changes**. When Backlot already has a project open on this Mac, click **Connect to “\<Project\>”** directly (or choose **Choose Backlot folder…** to pick a folder on disk).

Cold Open remembers the production for this script on this Mac. **Save As** carries the link with you. Open **Production changes** to check the title, change projects or unlink. A new script needs its own selection. Access for the AI assistant is a separate choice in **Settings > AI > Production data**.

## Send the script

1. Choose **File > Review Draft in Backlot…**. Check the project title. If the production was closed, open it in Backlot and choose **Reconnect** (or click the open project button).
2. Review the cast choice and revision label. By default Backlot adds new names and keeps existing cast.
3. Choose **Preview changes**. Cold Open includes the scene lengths and start pages from the printed layout. If you edit the script while reviewing, click **Refresh preview** to pull in your latest edits without closing the window.
4. Check the highlighted shooting days and call sheets. Match any uncertain scenes. A missing scene stays active by default. For each missing scheduled scene, choose **Keep active** or **Mark omitted**. Choose **Update preview** if prompted.
5. Choose **Update Backlot…** and confirm. You can undo the import in Backlot. With a compatible Backlot open on this Mac, use the button to open an affected day or the shooting schedule.

Preview saves a read-only Final Draft snapshot inside the selected Backlot project folder without changing the production project. Earlier snapshots stay on disk so Backlot can keep its import history. Cold Open does not change your schedule, send call sheets, or run AI breakdown automatically. If Backlot's own synopsis automation is turned on, it may run after the import.

Matched scenes keep their identities from the last reviewed import, so a renamed heading stays on the same scene and missing scenes stay active unless you deliberately omit them.

## Watch production changes

View > Show Production changes opens a panel that compares this draft with the last Backlot handoff:

![Production changes panel](images/panel-backlot.productionChanges.png)

- Every scene that has not been sent yet shows as Added.
- Choose **Review in Backlot…** to open the handoff dialog, click **Connect to “\<Project\>”** if Backlot is already open, or use **Choose Backlot project…** to pick a project folder without going to Settings.
- When Backlot is open on this Mac (or sharing live in a co-writing session), Cold Open reads live schedule and issued call-sheet status directly from Backlot and marks affected scenes with **Needs Backlot review**.
- During a handoff preview, Cold Open sends the outgoing change summary and Backlot checks those changed scenes against its own schedule board, returning a list of affected shooting days that calls out scheduled scenes and any scenes (including split parts) on a day with an issued call sheet.
- When Backlot is closed, Cold Open reads `project.json` if it uses a format Cold Open knows, or keeps the last flags seen in this session with a timestamp until you reopen the project in Backlot.

## Watch for changes as you write

To share ongoing changes, expand **Want Backlot to follow your edits live instead?** in the handoff dialog. Start sharing in **Co-writing**, then copy the **Read-only invite**. In Backlot, open **Breakdown > Watch for changes…** and paste the invite. The other person can follow edits. Choose **Review changes** in Backlot to approve a new draft. Stop watching to disconnect.

A change to a line of action or dialogue can affect production even when the scene length stays the same. Cold Open compares the text after the first handoff with this feature. Only the current excerpt is shown.

## From Backlot's side

Backlot imports `.fdx` files (with tags), Fountain, and the same handoff you produced above. Its user guide in the Backlot repo's docs folder covers that side of the flow.

## Save the master

Keep exporting from the same `.screenplay` file. It is the one format that holds revision colors, tags, locked numbers, script notes, project material and structure points together in one place.

## Video walkthrough

[Tag text and review a Backlot handoff](videos/breakdown-to-backlot.mp4) · [Captions](videos/breakdown-to-backlot.srt). See [video notes and draft narration](videos/index.md).
