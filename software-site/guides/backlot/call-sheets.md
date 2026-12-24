# Call sheets

![A draft call sheet](images/call-sheets.png)

Open Call sheets (`⌘8`) to prepare a shoot day. You can review a draft, save a numbered PDF and send it to the crew in separate steps.

## Draft and review

1. Choose **Draft** beside the day you want. Backlot fills in the scheduled scenes, roles and linked locations.
2. Use **Before issuing** to go straight to missing details. Enter the date and calls, check the crew list and confirm each location's address and nearest emergency room. A date entered here applies to this sheet. Clear it to use the board date.
3. If a role needs an actor, select the prompt to open [People](people-and-dood.md). Add the actor or link an existing contact, then use the return link above the People tabs to reopen the same draft.
4. Choose **Preview draft** to review a copy while you can still make changes.
5. Choose **Issue PDF** to review any remaining warnings. Cancel to make changes or continue if the omissions are intentional. Issuing locks a numbered copy. Nobody receives a message until you send one.

## Make sides

Sides are the script pages for that day's scenes. The **Sides** section lists the scene numbers and the source Backlot will read. **Choose script** attaches a file for reading. If the script changed, review the new pages with **Import script** in Breakdown before making sides. When Backlot reports changes from a live Cold Open session, choose **Review changes** in Breakdown.

Choose **Make sides** for your day to save a PDF. If the attached pages differ from the last import, choose **Cancel** to review them or **Make sides anyway** to print the attached draft. If someone edits those pages again before you confirm, check the latest pages and try again. To include sides when emailing the issued sheet, select **Attach sides** under Distribute.

## Distribute

Issue a call sheet, then send it by email, as a text message, or as a phone-friendly published page. Recipients confirm receipt from their copy, and you can remind anyone who has not confirmed.

Confirmation links need the deployed confirm pages and a shared secret (see [Setup and AI providers](setup-and-ai.md#email-and-confirmation-links)); without them, save the issued PDF and attach it manually in your own mail app. Backlot's distribution panel has no attachment-only email mode.

## What the phone page uploads

When the confirmation site is set up, every email or text you send uploads one phone page per recipient to that site. The office's own Netlify confirm site stores it in its `sheets` store. Each page holds the same details as that person's call sheet:

- the production name, shoot day, date and general call
- the recipient's name and their own call, pickup, makeup and on-set times, and any personal note
- each location's address, parking and notes, and the site contact's name and phone number
- the nearest hospital, today's scenes with their synopses, the notes and safety notes
- background performers' names and notes, and the advance schedule for the next day

Only someone with that person's link can open the page. The link carries a long random code, and the page is never listed or indexed by search engines. Anyone the recipient forwards the link to can open it too.

When they tap "Got it", the site also records the issue, the time and the phone's browser name for that link.

While Backlot is open, it checks now and then for shoot days more than 30 days past and removes the pages and confirmation records of the issues this Mac sent for them, saving any confirmations first; a day already more than 90 days past is left to the confirm site. Publishing a page starts the confirm site's periodic cleanup, which removes pages last published more than 60 days ago. When you send a correction, each earlier page shows only a notice that the sheet was replaced, without the earlier sheet's names, times or phone numbers.

## Corrections

To change an issued sheet, issue a correction. Backlot marks the change inside the corrected sheet; the original stays as issued. Then choose Distribute for the new issue and send it to the recipients. Issuing alone does not notify them.

## Delivery history

Each issue keeps a delivery history with one row per attempt and its outcome.

1. Retry failed deliveries from the history.
2. Send the same issue to recipients added late.
3. Remind recipients who have not confirmed.
4. A delivery with an unknown outcome must be resolved before retrying, so one retry cannot become a duplicate send.

## Video walkthrough

[Draft and preview a call sheet](videos/call-sheets.mp4) · [Captions](videos/call-sheets.srt). See [video notes and draft narration](videos/index.md).
