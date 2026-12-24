# Troubleshooting

Cold Open leaves state readable on purpose: errors stay in a place you can open and act on, not in a toast that vanishes.

## First addresses

1. Tools > Operation Error History…: lists up to 50 errors from this session so you can read them after a toast closes (use the panel or status bar for feature-specific retry buttons).
2. The status bar and the panels' own headers carry per-feature state (model, sync, phone) with their retry paths.
3. Tools > Command Palette… lists any command with the reason it is currently unavailable.

## The AI provider is not ready

1. Settings > AI: choose Test connection. Settings > Local features shows whether each provider reports ready; a ready provider can still fail a request or hit a usage limit.
2. Local (Ollama): choose Tools > Set up AI… > Set up local AI for me, or Download writing model if Ollama is already running. If using a custom model, check Settings > AI > Advanced; its name must exist in Ollama (`ollama list` in a terminal shows what is pulled).
3. ChatGPT: sign in again from Settings > AI if the status is stale; the browser opens, then the connection resumes. Usage limits are your plan's, not Cold Open's.
4. API keys: check the key and its remaining balance with your provider.

Apart from draft formatting, which follows Format with under Settings > Dictation, nothing switches from local to cloud (or the reverse) by itself. Even for formatting, if the chosen provider fails partway through a take, Cold Open keeps your text rather than falling back to another model.

## Format Draft says it has no model

Format Draft uses your selected AI model when **Settings > Dictation > Format with** is set to "My selected AI model" and a cloud provider is ready in Settings > AI. Otherwise (or when set to "Only a model on this Mac"), it uses the local Ollama model:

1. Tools > Manage Local Formatting Models….
2. Choose Set up formatting on this Mac… and confirm Download model.
3. Wait for the formatter download, then choose Pin and use this version for Format Draft. The model manager displays 3.10 GB for the model alone.
4. A broken or partial download resumes rather than restarting; Pause cancels Cold Open's request only.

Format Draft for pasted text needs no microphone, only a ready formatter (your selected AI provider, or this local model).

## Dictation does not start

1. Dictate panel or Settings > Dictation: download the offline Parakeet speech engine once (about 603 MB; a paused or interrupted download resumes from where it stopped), then choose Prepare engine if needed. Apple speech requires macOS 26 or later and may download the system speech asset for your language; prepare it before going offline.
2. macOS needs microphone permission the first time. Check System Settings > Privacy & Security > Microphone.
3. The speech helper path is found automatically; if it is not, Choose… points at it manually.

## Voice packs fail to download

1. Cold Open > Settings… > Local features: Refresh voice packs.
2. In the packs dialog, cancel and resume the download; a resumed pack continues rather than restarting.
3. Neural packs need macOS 15. On macOS 14, use installed Apple Premium or Enhanced voices (System Settings > Accessibility > Spoken Content > System Voice > Manage Voices). Quick Read uses a neural pack and also needs macOS 15.
4. Clearing the speech cache never removes weights; if disk space is tight, clear the cache, not the packs.

## Co-writing will not connect

1. Open the Connection diagnostics in the Co-writing panel: it separates what your Mac reports from whether a live connection exists.
2. Same-network share: both Macs need the same Wi-Fi. On a hotel or captive network this may fail; use Tailscale.
3. With no network at all, the invite only works on this Mac; Cold Open says so when you share.
4. Tailscale: both Macs signed in, MagicDNS on, and the same tailnet.
5. A self-hosted relay: check the relay address in Settings > Co-writing and that the relay is running.
6. Folder sync: the shown status is local truth. Confirm the file actually arrived on the other Mac before you trust it.

## The iPhone can't reach the Mac

1. Check the Mac first: it must be awake, with Cold Open and the paired script open. Keep this Mac awake, in the Phone panel, stops it going to sleep on its own while it shares.
2. Paired at home: the iPhone has to be on the same network as the Mac. Away from home this pairing never connects. Back at the Mac, pair through Tailscale ([The phone remote](phone.md#connect-from-anywhere-tailscale)).
3. Paired through Tailscale: check that Tailscale is on and signed in to the same account on the iPhone and on the Mac.
4. What you wrote is not lost. It waits on the iPhone, or goes to the iCloud Drive folder if you chose one, and sends when the iPhone reaches the Mac again.

## Backlot will not connect or schedule flags are missing

1. "Open this project in Backlot first, then try again." A handoff talks to the running Backlot project. Open that exact project in Backlot, then choose Reconnect in the handoff dialog (or pick the open project from the list).
2. "That file is not valid JSON" or "This is not a Backlot project file." Select the folder Backlot created for your project (or its `project.json` file), not a script file or unrelated JSON. Cold Open keeps your previous linked project if you pick an invalid file.
3. "The Backlot project file can't be found." The project folder moved or was renamed. Choose Change project… in the Production changes panel (or Settings > AI > Production data) to point at the new location.
4. "This Backlot is newer than Cold Open knows." Update Cold Open so it matches the newer Backlot project contract.
5. Update Backlot… is disabled. Resolve every unmatched scene in the preview list (match it to an existing scene or choose Create a new scene) and choose Update preview so Cold Open gets a fresh preview before updating Backlot.
6. Duplicate scene numbers block preview. Open Production > Scene Number Conflicts… to resolve duplicate scene numbers before sending a draft to Backlot.

## One scene number, two scenes

1. Production > Scene Number Conflicts….
2. Cold Open shows each conflict; resolve by renumbering or accepting which scene keeps which.
3. Coordinate anything already published with your production team before renumbering.

## Someone's typing ended up in the wrong place after a scene move

1. Production > Scene Move Conflicts….
2. Cut the flagged text and paste it into the moved scene. Cold Open never deletes it for you. The watch has limits (moves older than the last eight per writer, and typing left by an Undo of a move can go unnoticed); nothing is lost either way, it just may not be flagged.

## An FDX export refuses to run

A script note is detached from the text it was pinned to. Reattach it from the Script Notes panel and export again. Cold Open blocks the export instead of saving a changed note.

## The file changed while Cold Open was saving

If the file changes outside Cold Open, autosave pauses. Open Settings > Autosave > Review file conflict… and choose Save a copy… to keep both versions. Reloading the disk version discards edits that only exist in the open draft.

## Cold Open crashed

Recovery is separate from autosave and from history. On the next launch, accept the recovery prompt; the recovered snapshot is per document and explicit. If you chose Keep for later, open File > Recover Unsaved Scripts… to bring the prompt back. File > Draft History / Named Snapshot… (`⌘⇧H`) holds up to 64 versions (128 MB) per document with up to 20 named snapshots protected from pruning.

## Gatekeeper will not open the app

Cold Open ships signed and notarized. "Cold Open is an app downloaded from the Internet" needs one click on Open, once. If macOS shows "damaged" instead, the download is broken: delete the app and download the `.dmg` again, or reinstall the Homebrew cask.
