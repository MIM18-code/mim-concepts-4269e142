# Sharing a project

Sharing lets someone else open and work in your project from their own Mac. Your Mac keeps the only copy of the files. They work in it live, over your Wi-Fi or over Tailscale. Nothing goes through a cloud server.

In this chapter the person who owns the project is the host, and the person who joins is the guest. The examples use Dana Ruiz hosting, Sam Okafor joining and a project called "Lantern Road".

Sharing is not the same as Send a Copy. Send a Copy hands someone a separate file, and the two copies drift apart. Sharing keeps one project that both of you work in. See [Projects, backups, and sending a copy](projects-and-sending.md) for Send a Copy.

## Before you start

- Both Macs need the same Backlot release.
- Both Macs need to be on the same Wi-Fi or wired network, or both signed in to the same Tailscale network.
- The host's Backlot has to be open on the project, and the host's Mac awake. Guests can reach the project only then.
- Whoever you invite can see everything in the project, including the budget and contacts' phone numbers and emails. Backlot has no role that hides the budget.

## Share a project (host)

1. Open the project in Backlot.
2. Choose File > Share Project…, or click Share in the top bar.
3. Type your name in "Your name" and choose Save name. Guests see it, and it appears in History next to your changes.
4. Turn on Sharing. The line reads "Sharing is on". The top bar now shows "Shared · nobody connected". Click it to reopen the panel.
5. macOS may ask whether Backlot can accept incoming connections. Choose Allow. If you choose Deny, no one can connect.

"Keep this Mac awake while sharing" is checked by default. Closing the lid still puts the Mac to sleep, and guests lose the connection until it wakes.

The panel shows a plain-English readiness line ("Ready for teammates on the same Wi-Fi" or "Ready for teammates on your Wi-Fi or working remotely with Tailscale") and an expandable guide for sharing across different locations with Tailscale. Exact network addresses and the Port setting live under **Network & advanced settings** at the bottom of the panel (leave the Port as-is unless another app uses it).

Sharing stays on for that project. When you open the same project in Backlot again, sharing resumes.

## Invite someone (host)

1. In the Sharing panel, type the person's name under "Their name".
2. Choose their Access: "Can edit" or "Can view".
3. Choose Create Invite.
4. Choose Copy Invite and send the text to that person yourself, by Messages or email.

The invite works once, on the first Mac that uses it, and expires in 72 hours. Backlot shows it once. After you leave the panel, you cannot read it again, so create a new one if you lose it. Until it is used, the person's row says "Invite not used yet" and when it expires. Choose Revoke… on that row to cancel it.

Each person you have invited has a row with the access menu, Rename… and Revoke…. Under each Can edit person is a "Can send to crew" checkbox, covered below.

## Join a shared project (guest)

1. Click the link in the invite. Or choose File > Join Shared Project…, paste the whole invite message and choose Continue.
2. Backlot shows who the invite is from and which access it gives (expand **Connection details** if you want to check the exact network addresses and port first). Nothing has connected yet. If you did not expect this invite, choose Cancel.
3. Choose Join. Backlot says "Connecting to Dana Ruiz's Mac…" and opens the project in your window.

The top bar shows "Shared by Dana Ruiz · Can edit" where the project switcher normally sits. Click it to see your device code.

Later, open the project again from Home, under "Shared with you". The card reads "Lantern Road · from Dana Ruiz".

### Compare the codes

Your code appears in the top bar menu: "Your code with Dana Ruiz: 482 913". The host sees the same number next to your name in the Sharing panel: "Code 482 913". Compare them by phone or in person. If they differ, someone may have intercepted the invite. The host chooses Revoke… and sends a new invite. The check is optional and you can do it at any time.

## What you can do as a guest

- **Can view.** You can look at everything and open report previews. Controls that change the project are disabled, and the top says "You can view this project. Ask Dana Ruiz for edit access to make changes."
- **Can edit.** You can change the board, breakdown, budget, people, locations, call sheet drafts and day reports. You can add and delete attachments. You can issue a call sheet.
- **Can edit with "Can send to crew".** You can also email call sheets and daily reports, remind people, text crew and sync confirmations.

Your changes show on Dana's screen within about a second. Dana sees a toast such as "Sam Okafor: Move scene 12 to Day 2", and History lists the change under your name with "· remote". You see Dana's changes the same way.

⌘Z undoes your own latest change, and nothing else. It never undoes Dana's or another guest's. If someone changed the same items afterwards, Backlot says who and refuses. If you have nothing to undo, it says "You have nothing of your own to undo."

Some things only the host can do, from the host's Mac. They stay visible in your window but are disabled, with a reason such as "Only Dana Ruiz can import a script, from their Mac.". These are AI suggestions, importing a script, schedule or breakdown, linking a live script, saving PDFs and the production book, exporting files, restoring backups, Send a Copy, setting up mail, and resolving an uncertain delivery. Phone-page previews and the host's folders are hidden.

If the host changes your access while you work, you see "Dana Ruiz changed your access to Can view." or "Dana Ruiz turned off sending to crew for you."

## Send to crew from a shared copy

You need Can edit and "Can send to crew". If sending is off, the Send, Remind and Text controls are disabled with "Dana Ruiz has turned off sending to crew for you. Ask Dana Ruiz to send it, or to turn it back on."

1. Open Call sheets and choose the day. Choose Issue PDF if the sheet is not issued yet. You get "Issued Day 4, issue 3." with Open PDF.
2. In the Distribute panel, tick the recipients. The list shows only the people the call sheet calls. You cannot add anyone else or type an address.
3. Add an optional note under "Note at the top of the email (optional)". The crew read it as "Note from Sam Okafor."
4. Choose Send to 28. A confirm names the mail account: "Each person gets the PDF and a one-tap confirmation link, from office@lanternroad.example (Dana Ruiz's account). Dana Ruiz gets a notice that you sent it." Choose Send.
5. The panel shows "Sending… 12 of 28" and a Stop button. At the end you get a toast such as "Sent to 26, 2 skipped".

The email goes out from Dana's mail account, run by Dana's Mac. Phone pages go to Dana's confirm site. Texts are different: Text the crew opens Messages on your own Mac and the texts come from your own number. The confirm says so.

Daily reports work the same way. Choose Send… on the day report, pick "Producers and department heads" or "Everyone with an email", and confirm.

You can stop a send with Stop. Backlot asks "Stop after the current email? 16 people won't get it until someone sends again." Choose Stop Sending, or Keep Sending to carry on. The email already going out still finishes, and the rest stay unsent so you can send them later.

Closing your window or losing the connection does not stop the send. It runs on Dana's Mac. When you reconnect, Backlot shows how it went. If Dana's Backlot restarted in the meantime, you see "Dana Ruiz's Backlot restarted during your send. The delivery list shows who got it; ask Dana Ruiz to check anyone marked uncertain."

Backlot limits what one guest can send: one send at a time, 12 sends and 10 issues an hour, and 300 recipients in 24 hours. A send over a limit is refused whole.

### What the host sees

Dana gets a notification and a toast when your send starts, with a Stop button: "Sam Okafor is sending the Day 4 call sheet" with "Issue 2 to 28 people from office@lanternroad.example. Open Backlot to stop it." When it ends: "Sam Okafor sent the Day 4 call sheet", with how many it reached and how many were skipped. If you entered or changed a recipient's address in the last week, the end notice names that person. History lists each delivery under your name.

Dana can also stop your send. Then you see "Dana Ruiz stopped your send of the Day 4 call sheet after 12 of 28. The other 16 haven't been sent it."

## When the host's Mac goes away

If the host's Mac sleeps, the host quits Backlot, opens another project or turns sharing off, your window keeps what it last showed, read-only. A strip across the top says why, for example "Dana Ruiz's Mac went to sleep. Showing “Lantern Road” as of 18:04. Changes are off until it wakes." Backlot keeps trying and picks up when the host is back. Do not retype changes in the meantime. They will not save.

A change that was being saved when the connection dropped shows "The connection to Dana Ruiz's Mac dropped while saving “Move scene 12”. It may or may not have saved." Choose Retry. Backlot does not save it twice if it already landed.

## Stop sharing, revoke and leave

**Host: stop sharing.** In the Sharing panel, turn off Sharing. If people are connected, Backlot asks first: "Stop sharing “Lantern Road”? Sam Okafor disconnects now. The people you invited keep their access and reconnect when you share again." Choose Stop Sharing. Any send a guest is running stops after the current email.

**Host: quit or switch projects.** Quitting, or opening another project, disconnects guests. Backlot asks first and names them: "Sam Okafor is working in “Lantern Road”. Quit and disconnect them?" If a guest's send is going out, the dialog names it and says it stops after the current email.

**Host: revoke.** Choose Revoke… on the person's row and confirm: "Stop sharing with Sam Okafor?" Revoke ends their access for good. Their Backlot disconnects now and cannot reconnect. To work with them again, send a new invite. A send they have running stops after the current email.

**Host: change access.** Use the access menu on the row to switch between Can edit and Can view, or tick or clear "Can send to crew". Clearing it while the person is sending asks "Turn off sending and stop it after the current email?"

**Guest: revoked.** Your window shows "Dana Ruiz stopped sharing “Lantern Road” with you." Choose Back to Home.

**Guest: leave.** Choose File > Leave Shared Project…. Backlot asks "Leave “Lantern Road”?" and tells you that you will need a new invite from Dana Ruiz to come back. Choose Leave.

## If something goes wrong

Joining and connection problems are in [Troubleshooting](troubleshooting.md#sharing-problems).
