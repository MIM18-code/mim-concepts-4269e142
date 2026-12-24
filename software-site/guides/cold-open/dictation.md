# Format Draft and dictation

Format Draft turns rough text into screenplay elements. Dictation writes the rough text in the first place.

## Format Draft

Format > Format Draft Selection / Paragraph (`⌘⇧Enter`) formats the selected text, or the current paragraph if nothing is selected, into screenplay elements.

The toolbar calls it "Format Draft" with the shortcut shown next to it.

1. Paste or type a rough passage. Wording from Wispr Flow, a dictation transcript or a friend's email all work.
2. Select it.
3. Press `⌘⇧Enter` or choose Format > Format Draft Selection / Paragraph.
4. Review the result. If a preview opens, choose Apply formatting or Keep original.

Without a selection, only the current paragraph is formatted. To preview each manual formatting result, turn on "Always preview manual Format Draft changes" in Settings > Draft formatting. It is off by default. Uncertain results, wording changes, styled text, and held Auto-format takes always show a preview regardless of the setting. Other results apply directly as one undoable edit.

If Auto-format held a take for review, pressing `⌘⇧Enter` or choosing **Format Draft** (with the passage selected, inside it, or from the blank line right below it) opens that held result immediately without running the model again.

## Automatic formatting for Wispr Flow

Turn on **Auto-format** beside Format Draft, or use Settings > Draft formatting > Automatically format incoming text. Wispr Flow's completed dictation and plain-text paste from other apps then format automatically. The option is off until you enable it.

Auto-format and Format Draft check for a formatter before they run. With no AI set up, the Set up AI sheet opens first and Auto-format stays off until setup finishes; close the sheet and nothing changes. Once setup finishes and you close the sheet, Auto-format turns on, or Format Draft formats the passage you asked for. If AI was set up but stopped working (Ollama not running, the formatting model missing, ChatGPT signed out or an API key missing), a message says what is wrong and opens the place to fix it.

Each incoming passage goes into its own paragraph. The cursor moves to a fresh line so you can dictate again or keep typing while formatting runs. Earlier writing stays outside the replacement range, including text before and after a paste made in the middle of a paragraph. Successive takes format in order.

If you edit or undo an incoming passage before formatting finishes, that result cannot replace your work. Turning Auto-format off cancels pending formatting, clears any held review take, and keeps the incoming text. Incoming passages format cleanly right onto the page without inserting review notes. Missing times of day are inferred from the scene context, and speech with no named speaker uses `UNKNOWN` (keeping any extension such as `(V.O.)`).

Only an unavailable formatter or damage to the words (dropped, added, or reordered text) leaves the incoming passage unchanged. The notice explains why in plain terms for pasted or dictated text ("original words", "the scene"). Editing a held passage, switching documents, or turning Auto-format off clears the held result. If the formatter was unavailable or returned an error, no result is cached; select or place the cursor in the passage and run **Format Draft** again once the formatter is ready.

A highlighted selection uses normal paste. Text copied within Cold Open keeps its existing screenplay formatting. Normal typing does not trigger automatic formatting.

## The formatting model

Settings > Dictation > Format with decides which model formats Dictate, Format Draft, Auto-format and dictation from your iPhone:

- **My selected AI model** (the default). If Settings > AI has ChatGPT signed in, or an API key set for the provider you chose, that provider formats. Cold Open uses the provider's fast model automatically unless you chose a specific model in Settings > AI, so Auto-format and Dictate stay quick. The text you dictate or select is sent to that provider to be formatted. If no cloud provider is set up, the model on your Mac formats instead.
- **Only a model on this Mac.** Nothing is sent off your Mac for formatting, whatever Settings > AI says.

Speech-to-text always runs on-device (on your Mac for Dictate, or on your iPhone before it sends text to your Mac for formatting). Settings > Dictation shows which model will format the next take, and each take says "Formatted with ChatGPT" or "Formatted on this Mac". The same checks run on every result, whichever model wrote it. If the selected provider fails during a take (you signed out, hit a usage limit, or lost the connection), Cold Open says so and keeps your text. It does not switch to the local model partway through.

The model on your Mac runs through Ollama. No microphone is needed. To set it up:

1. Try Format Draft. If the default formatter is missing, its setup opens. You can also open Tools > Manage Local Formatting Models….
2. Choose Set up formatting on this Mac… and confirm Download model. Cold Open can install and start the local runtime for you; allow about 4 GB for the runtime and model.
3. Wait for the formatter download to finish. The model is qwen3.5:4b. Cold Open displays its size as 3.10 GB, using binary units; the [Ollama registry](https://ollama.com/library/qwen3.5:4b) uses decimal sizes. This is a one-time download outside Cold Open's release.
4. Choose Pin and use this version for Format Draft. A newer download never replaces the pinned version without your say.

The same model setting lives under Settings > Dictation (Model server: Ollama, or an OpenAI-compatible server such as LM Studio on the local machine only).

## Dictation

Tools > Start/Stop Dictation (`⌘⇧D`) starts and stops recording. Talk the scene in order; no voice commands are needed. What you get is draft text on the page, in the sequence you spoke.

Each take continues at the end of the script, even if you left the cursor earlier in the page. Stop recording and a take that passes the formatting checks formats cleanly right onto the page in the main editor. The cursor stays after the new text, ready for the next take or more typing. Undo removes one take at a time.

To replace existing text, highlight it before starting dictation. The Dictate panel shows the take for review and offers **Replace selected text**. Moving the cursor afterward does not change what will be replaced. If you edit the highlighted passage before applying the take, Cold Open keeps the take for review and refuses to replace your newer work.

Dictated passages format cleanly right onto the page without inserting review notes. Missing times of day are inferred from context, and speech with no named speaker uses `UNKNOWN`. Spoken edit commands, replacements, and takes where the formatter dropped, added, or reordered words open the Dictate panel for review. Insert or discard the current take before formatting another transcript. You can type the next transcript while a take is pending; Cold Open keeps that text in its box.

![The Dictate panel](images/panel-dictation.png)

To set the engine, open Settings > Dictation:

1. Speech engine: Parakeet (recommended), Apple speech recognition (macOS 26 or later), or Whisper.
2. Download the offline Parakeet speech engine once (about 603 MB) from the Dictate panel or Settings > Dictation. It stays installed across Cold Open updates and runs offline on your Mac afterward. Choose Prepare engine to warm it before recording. Apple speech needs macOS 26 or later and may download the [system speech asset](https://developer.apple.com/documentation/speech/assetinventory) for your language when you choose Prepare engine; prepare it while online before recording offline.
3. Dictation button: click to start and stop, or hold to talk.

macOS asks for microphone access the first time; only recording needs it.

For Wispr Flow, choose **Continue at end** in the toolbar to put the cursor after your script, then use Flow's shortcut. With Auto-format on, the new passage formats automatically. With it off, select the dictated passage and press `⌘⇧Enter` to format it in place. Without a selection, manual Format Draft formats the current paragraph.

The Dictate panel also accepts a pasted transcript. Paste it, choose Format, then Insert to append the result to the script. Insert returns focus to the editor so you can keep writing.

## What each piece costs

- Cold Open itself is free.
- The local formatter model is a 3.10 GB Ollama model, downloaded once, on your disk.
- Formatting with ChatGPT counts against your ChatGPT plan's usage; with an API key, the provider bills that key.
- Dictation runs offline on your Mac after a one-time 603 MB Parakeet download inside the app. Wispr Flow users can use Flow's normal shortcut in the script editor.
- Wispr Flow, if you use it, bills under its own plan; Cold Open only receives its text.

## Video walkthrough

[Format a transcript and set up dictation](videos/format-draft-dictation.mp4) · [Captions](videos/format-draft-dictation.srt). See [video notes and draft narration](videos/index.md).
