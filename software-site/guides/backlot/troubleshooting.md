# Troubleshooting Backlot

## Unexpected totals

1. Check which board is active: the Board menu at the top of the Stripboard.
2. Check which budget alternative is active: Budget view > Budget administration and alternatives. The active one is marked.
3. Budget lines do not read the board's day count; they use the Shoot days global. The Mismatches row in the Budget view says when that global or a day-priced line disagrees with the board.
4. For dated fringes, the board's dates decide how much of the fringe is charged, so fixing the Calendar can fix the fringe math.
5. Actuals and estimated final cost overrides are the same in every alternative: switching alternatives changes budget figures, never what was spent.

## An older version reports missing tools

Beta 8 includes FDX/Fountain reading, tagged FDX export, actor sides and desktop PDF output. Update an older Backlot if script import asks for a Python reader or desktop PDF output asks for Chrome. Gorilla/Movie Magic budget interchange remains separate and is disabled when unavailable.

## A project will not create

If **Create** is disabled, enter a title. Leave **Advanced** closed unless you need company details, budget files or a custom project file. Backlot asks where to save the project if you haven’t picked a folder yet.

If a folder with the same name already exists, your form stays open. Click **Create** again to accept the suggested folder name, or use **Choose folder** to save elsewhere. A custom project file in Advanced overrides the suggested folder. Clear that field to return to the automatic folder name.

To reopen the existing project instead, click **Cancel** and choose it under Recent, or use **Open file…** to select its project file.

## Reports will not save as PDF

The desktop app includes its PDF renderer. Keep the project open, retry Save PDF or Issue, and report the exact message if it fails. An issue that fails to produce its PDF remains a draft. A separately launched headless service still needs Chrome; this does not apply to the packaged desktop workflow.

## Script import fails

Backlot previews a script before importing scenes. If you cancel the preview during project creation, the new project stays open. Choose **Review attached script** in Breakdown to try again. If the file cannot be read, keep the original and use **Import script** to choose another Final Draft or Fountain file. Report a valid file that fails.

If an older app reports a missing screenwriting bridge or Python interpreter, update Backlot. Do not install development repositories to make the basic import workflow work.

## Gorilla or Movie Magic export is disabled

These budget/schedule interchange formats use a separate integration that this installer does not supply. PDF reports and CSV exports still work. Signing into AI does not enable those formats.

## Call sheet delivery looks stuck

1. Open the issue's delivery history: every attempt and its outcome is listed.
2. Retry failed deliveries; resend to late additions; remind unconfirmed recipients.
3. A delivery with unknown outcome must be resolved first, by design, so retrying cannot send twice.

## Email is refused

In-app call-sheet email needs a configured email service and confirmation site. If they have not been set up for this installation, save the issued PDF and attach it manually in your own mail app. The [delivery setup notes](setup-and-ai.md#email-and-confirmation-links) explain the difference.

## An AI assist answers with the wrong provider

The provider is one explicit setting with no silent fallback. Open the AI settings from the AI pill in the top bar and check the active provider; every response names the provider that answered.

## Sharing problems

Backlot's own message names the cause. The common ones:

1. "Backlot couldn't reach Dana Ruiz's Mac…": the host's Backlot must be open on the project with Sharing on, the Mac awake, and both Macs on the same Wi-Fi or both on Tailscale. On a different network, install Tailscale on both and ask for a new invite.
2. macOS asked about incoming connections and the host chose Deny: allow Backlot in System Settings > Network > Firewall, then turn Sharing off and on.
3. "This invite was already used or has expired": an invite works once, within 72 hours. Ask for a new one. If you did not use it, tell the host, who should revoke any device they do not recognize.
4. The two device codes differ: the host revokes the person and sends a new invite.
5. "Dana Ruiz's Mac is busy issuing or importing. Try again in a moment.": the host's Mac is rendering or importing. Try again.
6. "Backlot can't store sharing keys securely on this Mac because the Keychain isn't available": sharing and joining need the macOS Keychain on that Mac.
7. A strip across the top says the host's Mac went to sleep or quit: the project stays on screen read-only and Backlot reconnects when the host is back.

For help with invites, access or revoking a device, see [Sharing a project](sharing.md).

## Union status changed after project start

There is nothing to recalculate. Change Union status, and the SAG agreement for a SAG-AFTRA project, in the Parameters row of the Budget view. The DOOD and the agreement rule checks follow the new status at once. Rates and fringes you entered on budget lines stay as they are, so review the cast lines against the new agreement.

## A change went the wrong way

Undo it in the History view (or `⌘Z` outside a text field), or restore a backup from the Home view. Both actions are journaled, so undoing the undo is possible.

## Ask for help

Report a problem on the [public Backlot issue tracker](https://github.com/MIM18-code/homebrew-backlot/issues). Include the exact message, Backlot version, macOS version and the action you tried. Describe whether you started with an empty project or opened an existing one. You can report the error without attaching your screenplay, account keys or a production project.
