#!/usr/bin/env python3
"""Build the landing page, one page per app, the sitemap and robots.txt.

    python3 scripts/build-site.py

The words live in this file. Release facts (version, size, links, checksum)
live in releases.json, so a release only edits that file and runs this.
Output is plain HTML checked in beside it; GitHub Pages serves it as is.
"""
import datetime
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://mindinmotionsoftware.com"
RELEASES = {k: v for k, v in json.loads((ROOT / "releases.json").read_text()).items()
            if not k.startswith("_")}
TODAY = datetime.date.today().isoformat()

# Most important first. Sets the order on the home page, the nav and the footer.
ORDER = ["cold-open", "backlot", "dumptruck", "writers-block", "lacquer"]

APPS = {
    "cold-open": {
        "name": "Cold Open",
        "stage": "Writing",
        "color": "green", "tape": "var(--green)",
        "icon": "assets/cold-open-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "GPL-3.0",
        "category": "DesignApplication",
        "title": "Cold Open: free screenwriting app for Mac, Final Draft compatible",
        "description": "Cold Open is a free, open-source screenwriting app for Mac. It opens and saves Final Draft files, with outlining, revisions, co-writing, dictation and table reads.",
        "what": "Free screenwriting for Mac, with Final Draft files",
        "tagline": "Write, outline and revise scripts in Final Draft format.",
        "summary": "Cold Open types and paginates like Final Draft, and it opens and saves .fdx files. Outline on scene cards, run colored revisions, tag a breakdown, co-write live, dictate offline and hear the script read aloud.",
        "shot_alt": "Cold Open with a script open: the scene list on the left, the screenplay page in the middle, and the table-read panel on the right.",
        "lede": "Cold Open is a free, open-source screenwriting app for the Mac. It types and paginates like Final Draft, and it opens and saves .fdx files without losing the Final Draft data it doesn't edit. Around the page you get scene cards and an outline, colored revisions, breakdown tags, live co-writing, offline dictation and table reads. The AI features are optional.",
        "features": [
            ("Writing and Final Draft files", "Tab and Return move through scene headings, action, characters and dialogue. Templates cover features, one-hour drama, half-hour single-camera, multi-camera and stage plays. Cold Open opens and saves .fdx and keeps the Final Draft data it doesn't edit, and it reads and writes Fountain."),
            ("Outlining", "Switch from the page to scene cards, an outline, or a Story Map laid out on structure points you place. Drag scenes in the navigator to reorder them, or split, merge, move and duplicate scenes with a preview first."),
            ("Revisions and production drafts", "Lock pages and scene numbers, add A-numbers, and run colored revision sets with marks in the margin. Print only the revised pages, make watermarked delivery PDFs, and pull actor sides."),
            ("Reports and breakdown", "Nine script reports export to PDF and CSV. Tag cast, props, wardrobe and eleven other categories. The tags survive a round trip through Final Draft, export to Movie Magic Scheduling, and go to Backlot with the script. Production changes also flag scenes Backlot has already scheduled or issued."),
            ("Co-writing", "Co-writers edit the same draft at once, on one network, over Tailscale, or through a relay you run. You see who is in the script, and conflicting changes are flagged instead of overwritten."),
            ("Dictation", "The Parakeet speech model is in the app, so speech-to-text works offline from the first take. Format Draft and Auto-format (for Wispr Flow or pasted text) turn plain prose into screenplay elements using a fast model from your selected AI provider by default, or a local Ollama model (about 4 GB, one-time download) that pre-warms its prompt cache in the background when kept on this Mac. Missing scene heading times of day are inferred from context, unnamed speakers use UNKNOWN without cluttering the page with CHECK notes, and held takes open in Format Draft immediately without running the model again."),
            ("Table read", "Cold Open reads the script aloud and casts voices from what the script says about each character. Use Apple's voices or download local voice packs on macOS 15. Rehearse at 0.75x to 1.5x, or export the read as a WAV."),
            ("AI, if you turn it on", 'Proofreading suggestions, an assistant that answers questions about the whole script, breakdown tag suggestions, and sentence completion that stays off until you switch it on. They run on a local Ollama model, your own Anthropic, OpenAI or Google key, or your ChatGPT plan, and those tools never change your script until you accept it. When a cloud provider is selected, Format Draft and dictation also use it by default unless you pick "Only a model on this Mac" in Settings > Dictation. Sign in with ChatGPT and Cold Open\'s AI features use your ChatGPT plan. Cold Open itself is free. <a href="https://help.openai.com/en/articles/20001542">Learn more</a>'),
        ],
        "clips": [
            ("editor", "The editor, scene list and outline"),
            ("dictation", "Formatting a dictated transcript"),
            ("breakdown", "Tagging a prop and sending the draft to Backlot"),
            ("movie-magic", "Exporting for Movie Magic Scheduling"),
        ],
        "gallery": [
            ("templates", "New from Template, with the five formats."),
            ("breakdown", "The Breakdown panel tagging the cast in scene 1."),
            ("revisions", "Starting a blue revision set."),
            ("dictation", "The Dictate panel."),
        ],
        "install_note": "Open the disk image and drag Cold Open to Applications. Needs an Apple Silicon Mac with macOS 14 Sonoma or later; local table-read voices need macOS 15. The speech model for dictation is included. The local Format Draft model, local AI and voice packs download only when you ask for them.",
        "brew": "cold-open",
        "brew_note": "Homebrew asks you to trust a third-party tap once, which is the second line, and links the <code>cold-open</code> export CLI onto your PATH. Update later with <code>brew upgrade --cask cold-open</code>.",
        "guide": ("guides/cold-open/index.html", "downloads/ColdOpen-user-guide.zip"),
        "repo": "https://github.com/MIM18-code/cold-open",
        "faq": [
            ("Is Cold Open free?", "Yes. It is free and open source under GPL-3.0, and it needs no account. The AI features are optional and run on a local model, your own API key or your ChatGPT plan."),
            ("Can it open my Final Draft scripts?", "Yes. It opens and saves .fdx files and keeps the Final Draft data it doesn't edit, so a script can go back to Final Draft afterwards. Revision colors, script notes and breakdown tags come through. It reads and writes Fountain as well."),
            ("Does my script leave my Mac?", 'Only when you use a feature that sends it. Writing, exports, speech-to-text, and local voices run on your Mac. Format Draft and dictation formatting run on your Mac unless you have a cloud AI provider set up in Settings > AI, and you can lock formatting to "Only a model on this Mac" in Settings > Dictation. Co-writing shares the script with the writers you invite, and a cloud AI provider sees what you ask it about.'),
            ("Why is the download so large?", "Most of it is the speech recognition model that lets dictation work offline. The app is built on Electron, which accounts for most of the rest."),
        ],
    },
    "writers-block": {
        "name": "Writers Block",
        "stage": "Writing",
        "color": "teal", "tape": "var(--teal)",
        "icon": "assets/writers-block-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "MIT",
        "category": "DesignApplication",
        "title": "Writers Block: dictate a screenplay into Final Draft on a Mac",
        "description": "Writers Block is a free Mac app that turns a scene you say out loud into formatted Final Draft paragraphs. The speech recognition runs on your Mac.",
        "what": "Screenplay dictation for Final Draft that runs on your Mac",
        "tagline": "Say a scene out loud and get Final Draft paragraphs.",
        "summary": "Click an empty paragraph in Final Draft, press Command-Option-D and talk through the scene. Writers Block types it up as real Final Draft paragraphs, with the heading, action, character names and dialogue each in its own element. It all runs on your Mac.",
        "shot_alt": "Writers Block: the dictated words on the left and the same scene formatted as a screenplay page on the right.",
        "lede": "Writers Block is for screenwriters who would rather talk a scene through than type it. Click an empty paragraph in Final Draft, press Command-Option-D and say where you are, what happens and who says what. Press it again and the formatted scene opens for you to check, then goes in at your cursor as Final Draft paragraphs. Speech recognition and formatting both run on your Mac.",
        "note": "The formatting model gets most takes right, not every one. Read what it pasted the way you'd read any dictated draft. Every recording and transcript is saved, so a take that goes wrong can be fixed or run again.",
        "features": [
            ("Real Final Draft elements", "Scene headings, action, character cues, parentheticals and dialogue arrive as Final Draft's own paragraph types, not as typed text you have to reformat. Turn on automatic insertion in Settings to skip the check and paste straight at your cursor."),
            ("Your words, kept", "The model decides which of your sentences is action and which is dialogue. It isn't asked to rewrite them. When a take drops or changes words, Writers Block tells you which words to check."),
            ("Corrections as you talk", "“Scratch that”, “no wait” and corrections partway through a sentence are handled. Say “interior of Maya's bedroom” and you get INT. MAYA'S BEDROOM, with no time of day made up."),
            ("Record, open or paste", "Dictate from Final Draft, or use the Writers Block workspace to record a take, open an audio file, or paste text from another dictation app."),
            ("Any writing app", "From the workspace you can copy the scene, send it to any open writing app, or export Fountain, FDX or plain text."),
            ("Where it runs", "Parakeet transcribes your recording and a writing model running in Ollama formats it, both on your Mac. On first launch, Writers Block walks you through installing Ollama and downloading the two models, about 6 GB in all."),
        ],
        "clips": [
            ("format", "Formatting a pasted transcript with the local model"),
        ],
        "install_note": "Open the disk image and drag Writers Block to Applications. Needs an Apple Silicon Mac with macOS 14 Sonoma or later and about 8 GB free for the models. On first launch it asks for the microphone, and for Accessibility so it can paste into Final Draft. It also helps you install Ollama, the free app that runs the writing model.",
        "faq": [
            ("Do I need Final Draft?", "No. Writers Block pastes into Final Draft if you have it, and its own workspace exports Fountain, FDX or plain text for any other writing app."),
            ("Is my voice sent anywhere?", "No. Speech recognition always runs on your Mac, and so does formatting unless you turn on the optional ChatGPT formatter, which asks before it sends each take."),
            ("How much disk space does it need?", "About 8 GB free. The two models it downloads on first launch are about 6 GB together."),
        ],
    },
    "backlot": {
        "name": "Backlot",
        "stage": "Pre-production",
        "color": "blue", "tape": "var(--blue)",
        "icon": "assets/backlot-mark.svg",
        "macos": "macOS 13 Ventura or later", "license": "GPL-3.0",
        "category": "BusinessApplication",
        "title": "Backlot: free film budgeting and scheduling software for Mac",
        "description": "Backlot is a free, open-source production office for Mac: breakdowns, stripboards, budgets, cost tracking, day out of days, call sheets and daily reports.",
        "what": "Free film budgeting, breakdown and scheduling for Mac",
        "tagline": "Budgets, breakdowns, schedules and call sheets for a film shoot.",
        "summary": "Import a Final Draft, Fountain or Cold Open script, tag the breakdown and schedule it on a stripboard. Backlot also keeps the budget and what you've spent, the day out of days, call sheets and daily reports, and prints them as standard production forms.",
        "shot_alt": "Backlot's stripboard: colored scene strips for interior and exterior scenes, split by black end-of-day bars across three shoot days.",
        "lede": "Backlot is a free, open-source production office for Mac, for the producer, AD or UPM running an independent shoot. Import the script, tag the breakdown and schedule it on a stripboard. The same project holds the budget and what you've spent against it, the day out of days, call sheets and daily reports, and prints them all as PDFs. Each project is a folder on your Mac, with undo history and automatic backups.",
        "features": [
            ("Script breakdown", "Import a Final Draft or Fountain script, or send one over from Cold Open. Tag cast, props, vehicles, stunts and the other standard categories. When a revised draft comes in, Backlot shows what changed before it touches anything and marks changed scenes in revision colors."),
            ("Stripboard and calendar", "Drag scenes into shoot days on a board colored the way paper stripboards are. Sort board drafts an order by location, set and time of day for you to review. Backlot flags days over your page target, and the calendar gives each day its date."),
            ("Budget and costs", "Budget lines take rates, fringes and globals such as shoot days, and the budget warns when those disagree with the board. Keep budget alternatives to compare. Post purchase orders, invoices and petty cash to see committed, spent and variance on every line."),
            ("Cast, crew and the DOOD", "People holds cast, crew, vendors and locations, with deal memos and employment dates. The day out of days comes from the board, the calendar and those records, with work days and holds for each cast member."),
            ("Call sheets and day reports", "Draft a call sheet from the day's strips, issue it as a locked PDF, and send it by email, text or a phone page. Recipients confirm, and you can remind anyone who hasn't. After wrap, day reports log pages shot, times, incidents and photos."),
            ("Reports", "Budget topsheet and detail, cost report, one-line and shooting schedules, DOOD, cast, crew and location lists, shot list, weekly cash flow and more, all as PDFs. Export production book writes every report into one dated folder."),
            ("Sending a project", "Send a copy packs the whole project into one .backlot file for Mail, Messages or AirDrop. When it comes back, Backlot saves your copy first, then offers to replace it."),
            ("AI, if you turn it on", 'Suggested breakdown elements and scene synopses. They run on a local Ollama model, your own Anthropic, OpenAI or Google key, or your ChatGPT plan. Importing, scheduling, budgeting and PDFs work without AI. Sign in with ChatGPT and Backlot\'s assists use your ChatGPT plan. Backlot itself is free. <a href="https://help.openai.com/en/articles/20001542">Learn more</a>'),
        ],
        "clips": [
            ("import", "Importing a tagged script"),
            ("schedule", "Building a shooting schedule"),
            ("call-sheets", "Drafting a call sheet"),
        ],
        "gallery": [
            ("budget", "The budget, with globals above the accounts."),
            ("breakdown", "One scene's breakdown: cast, props, sound, set and the other element categories."),
            ("call-sheets", "A call sheet draft beside its PDF preview."),
            ("dood", "Day out of days for cast and elements."),
        ],
        "extras": ("Two things need setting up first.", [
            "Gorilla workbook and Movie Magic budget and schedule XML export need an integration you configure yourself. Until then those formats are turned off. PDF and CSV export work without it.",
            "Email goes through your own Resend account or Google Workspace.",
        ]),
        "install_note": "Open the disk image and drag Backlot to Applications. Needs an Apple Silicon Mac with macOS 13 Ventura or later. Script import and PDF output are built in, so there is nothing else to install. Backlot doesn't update itself: install a newer version the same way, or with Homebrew.",
        "brew": "backlot",
        "brew_note": "Homebrew asks you to trust a third-party tap once, which is the second line. Update later with <code>brew upgrade --cask backlot</code>.",
        "guide": ("guides/backlot/index.html", "downloads/Backlot-user-guide.zip"),
        "faq": [
            ("Is Backlot free?", "Yes. It is free and open source under GPL-3.0, and it needs no account."),
            ("Where is my project stored?", "In a folder on your own disk: the project file with its attachments, issued PDFs, change history and backups. Keep the whole folder when you back it up. To send the project to someone, use Send a copy."),
            ("Can it read my script?", "Yes. It imports Final Draft and Fountain, reads breakdown tags from a tagged .fdx, takes drafts sent from Cold Open, and shows what changed when a revised draft comes in."),
        ],
    },
    "dumptruck": {
        "name": "Dumptruck",
        "stage": "On set",
        "color": "yellow", "tape": "var(--yellow)",
        "icon": "assets/dumptruck-512.png",
        "macos": "macOS 14 Sonoma or later", "license": "Apache-2.0",
        "category": "MultimediaApplication",
        "title": "Dumptruck: free camera card offload for Mac with verification",
        "description": "Dumptruck is a free, open-source Mac app for copying camera cards to backup drives, verifying files with checksums and writing ASC MHL manifests.",
        "what": "Free camera card offload and verification for Mac",
        "tagline": "Copy a camera card to several drives and check the backups.",
        "summary": "Dumptruck copies camera cards to backup drives and verifies the new copies with checksums in Full mode. Pick a folder or a few clips to copy just those files. Keep the card after a partial offload.",
        "shot": "dumptruck-copying",
        "shot_alt": "Dumptruck copying card A001 to two destinations: a truck on an orange bar at 62% copied, and a blue verified bar for each destination.",
        "lede": "Copy a camera card to several drives at once. In Full mode, Dumptruck reads back each new copy and checks it against the source. For a whole-card backup, select the card itself. If you choose a folder, the result covers only that folder.",
        "note": "SAFE TO CLEAR applies to the whole card at the time of the check. A drive can fail later. Dumptruck is still a beta, so keep your usual backup routine and check your copies before erasing a card. Dumptruck has no erase button.",
        "features": [
            ("Verification modes", "Full compares checksums for new copies. Fast compares file sizes only and never gives clearance to erase a card."),
            ("A day's cards", "Add cards in sequence, then check the names and destinations in Review Batch. Run ready jobs together or one at a time. If you shoot more footage on the same card, Dumptruck can add just the new clips."),
            ("Pause and resume", "Pause holds a transfer where it is, and Resume carries on with nothing copied twice. Pull the wrong card or lose power and the next run picks up what is already verified."),
            ("Folders and clips", "Choose a folder or drag in individual clips. A verified folder reads FOLDER VERIFIED · KEEP CARD. To copy the whole card, open the source menu and choose Use All of followed by the card name."),
            ("Presets and folders", "Save your destination drives and transfer settings as a preset for the next shoot day. A folder template such as {Project}/Raws lays out every drive the same way."),
            ("Reports and history", "Search Job History, export a CSV or build a wrap report for the day. View checksums opens the saved list without reading the footage again."),
            ("Check a drive later", "Use Verify Old Copies before handing a drive to post. It reads the files again and flags missing or changed copies. Keep the folder idle while the check runs."),
            ("Camera formats", "The optional camera helpers read R3D, BRAW and ARRIRAW metadata. The bundled ARRIRAW helper can render ALEXA Mini previews using the camera’s Rec.709 look. You can copy and verify files without enabling the helpers."),
        ],
        "clips": [
            ("two-destinations", "Copying one card to two destinations",
             "Dumptruck copies A001 to two destinations and verifies every file. The card and both destinations are disk images on one Mac, so it shows VERIFIED and tells you to keep the card."),
        ],
        "install_note": "Open the disk image and drag Dumptruck to Applications. If you have 0.6.8 or earlier, finish your transfers and quit the old version before replacing it. Requires an Apple Silicon Mac with macOS 14 Sonoma or later.",
        "brew": "dumptruck",
        "brew_note": "Same notarized build as the download. Update later with <code>brew upgrade --cask dumptruck</code>.",
        "clone": "https://github.com/MIM18-code/dumptruck.git",
        "repo": "https://github.com/MIM18-code/dumptruck",
        "faq": [
            ("How do I update Dumptruck?", "From 0.6.9 on, choose Check for Updates… in the Dumptruck menu. Click Download Update, then Install and Relaunch when the queue is empty and all checks and ejects have finished. The optional daily check never installs anything on its own."),
            ("How does it check a copy?", "With the Standard preset, Dumptruck hashes each new file as it reads the card. It reads each new copy back from the destination and compares the checksums. A second read of the source is optional."),
            ("When does a card show SAFE TO CLEAR?", "The job must cover the whole card, have at least two independent verified backups and pass all required checks. Two folders or partitions on one disk count as one drive. If you added footage after an earlier offload, recheck the earlier copies too."),
            ("What does it write besides the copies?", "Dumptruck saves a JSON receipt and writes checksum manifests in Full mode. You can add an HTML report with thumbnails and metadata. PDF reports require Chrome or Chromium."),
            ("Does it send anything over the internet?", "You can turn off the daily GitHub update check in Settings. The request includes the app version and no job details. Optional webhooks send the job label, results and counts to an address you choose. They are off by default."),
        ],
    },
    "lacquer": {
        "name": "Lacquer",
        "stage": "Delivery",
        "color": "red", "tape": "var(--red)",
        "icon": "assets/lacquer-512.png",
        "macos": "macOS 13 Ventura or later", "license": "GPL-3.0",
        "category": "MultimediaApplication",
        "title": "Lacquer: free Blu-ray authoring app for Mac, with menus",
        "description": "Lacquer is a free, open-source Blu-ray authoring app for Mac. Turn a ProRes or H.264 master into a Blu-ray disc, ISO or BDMV folder with menus.",
        "what": "Free Blu-ray authoring for Mac, with menus",
        "tagline": "Turns your finished film master into a Blu-ray.",
        "summary": "Lacquer takes the ProRes, DNxHR, H.264 or HEVC master you exported and makes a Blu-ray from it, with an on-screen menu, chapters and subtitles if you want them. It writes a BDMV folder to burn, a disc image for a duplicator, or an M2TS for Toast.",
        "shot_alt": "Lacquer's window: disc, video, audio and chapter settings on the left, and a queue of films on the right with one encoding and one waiting for a fix.",
        "lede": "Lacquer is for filmmakers who need a Blu-ray of the finished film for a festival, a buyer or a duplicator. Give it the ProRes, DNxHR, H.264 or HEVC master you exported and it makes the disc, with an on-screen menu if you want one. It writes a BDMV folder to burn, a disc image you can upload to a duplicator, or an M2TS for Toast. It sets the bitrate to fill the disc and warns you before it starts if anything is off.",
        "note": "Menus are checked with libbluray, the library VLC uses to play Blu-ray menus, but players differ. Burn one disc and try it on your own player before sending a run to a duplicator.",
        "features": [
            ("Menus", "Pick a frame from the film or your poster, choose one of three styles, and name your scenes. The preview shows the menu as a TV will draw it, and you can drive it with the arrow keys. On the disc, Play, scene buttons, subtitles on and off, and Top Menu all work from the remote."),
            ("Frame rates", "Blu-ray has no 1080p at 25 or 29.97, so Lacquer carries those masters as 1080i without dropping a frame, and tells you when a format you picked would."),
            ("Audio", "A 5.1 track is used as is. Six separate mono tracks from Resolve or Premiere are combined into 5.1, in either common channel order. Audio is AC-3, which every Blu-ray player decodes."),
            ("Disc size", "Pick BD-25 or BD-50 and Lacquer sets the video bitrate from the running time. A film that can't fit is caught before encoding, not after."),
            ("Subtitles and chapters", "Add an .srt and viewers can turn the subtitles on and off. Chapter stops go every 5 or 10 minutes or wherever you list them, and each one lands on its exact frame."),
            ("HDR and older footage", "HDR masters are tonemapped to standard Rec.709, SD footage gets its color converted, and interlaced sources are deinterlaced before scaling."),
            ("Queue and job log", "Queue several films and leave them running: the Mac stays awake, you get a notification when they're done, and the queue is still there if you quit and come back. Stop asks before it deletes a half-made disc. Each job writes a log next to its output with every command it ran, so a problem disc can be traced. A headless mode runs the same encodes from Terminal."),
        ],
        "clips": [
            ("disc", "Adding a menu and starting the encode"),
        ],
        "gallery": [
            ("menu", "The menu designer with the Full Frame style, previewed the way a TV shows it."),
        ],
        "install_note": "Open the disk image and drag Lacquer to Applications. Needs an Apple Silicon Mac with macOS 13 Ventura or later. FFmpeg and tsMuxeR are built in, so there's nothing else to install.",
        "faq": [
            ("What can I give it?", "A ProRes, DNxHR, H.264 or HEVC master. A 5.1 track is used as is, and six mono tracks are combined into 5.1."),
            ("What does it make?", "A BDMV folder you can burn, a disc image you can upload to a duplicator, or an M2TS for Toast."),
            ("Do I need to install FFmpeg?", "No. FFmpeg and tsMuxeR are built in."),
        ],
    },
}

def esc(text):
    return html.escape(text, quote=True)


def head(*, title, description, path, root, image, extra_ld=None):
    url = SITE + path
    ld = [{
        "@context": "https://schema.org", "@type": "Organization",
        "name": "MindInMotion", "url": SITE + "/",
        "logo": SITE + "/assets/dumptruck-512.png",
    }]
    if extra_ld:
        ld.append(extra_ld)
    blocks = "\n".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + "</script>"
                       for x in ld)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="MindInMotion Software">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect x='2' y='3' width='28' height='6' fill='%234CC97A'/%3E%3Crect x='2' y='10' width='28' height='6' fill='%236FA0FF'/%3E%3Crect x='2' y='17' width='28' height='6' fill='%23F7BF34'/%3E%3Crect x='2' y='24' width='28' height='6' fill='%23F4705C'/%3E%3C/svg%3E">
<link rel="preload" href="{root}assets/fonts/libre-franklin-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css">
{blocks}
</head>
"""


def masthead(root, current=None):
    links = "".join(
        f'<a href="{root}{slug}/"{" aria-current=\"page\"" if slug == current else ""}>{esc(APPS[slug]["name"])}</a>'
        for slug in ORDER)
    home = "./" if root == "" else root
    return f"""<header class="masthead">
  <div class="wrap">
    <a class="wordmark" href="{home}"><img src="{root}assets/mindinmotion-logo.png" alt="" width="30" height="30">MindInMotion Software</a>
    <nav aria-label="Apps">{links}</nav>
  </div>
</header>"""


def shot(slug, root, *, lazy, wide=False, link=None):
    app = APPS[slug]
    from PIL import Image  # only for the real pixel sizes
    pic = app.get("shot", slug)
    w, h = Image.open(ROOT / f"assets/shots/{pic}-1600.webp").size
    loading = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    sizes = "(max-width: 1440px) 94vw, 1328px" if wide else "(max-width: 900px) 94vw, 620px"
    img = (f'<img src="{root}assets/shots/{pic}-1600.webp" '
           f'srcset="{root}assets/shots/{pic}-800.webp 800w, {root}assets/shots/{pic}-1600.webp {w}w" '
           f'sizes="{sizes}" width="{w}" height="{h}" alt="{esc(app["shot_alt"])}"{loading}>')
    if link:
        img = f'<a href="{link}" aria-label="More about {esc(app["name"])}">{img}</a>'
    return f'<figure class="shot">{img}</figure>'


def footer(root):
    links = "".join(f'<a href="{root}{slug}/">{esc(APPS[slug]["name"])}</a>' for slug in ORDER)
    return f"""<footer>
  <div class="wrap">
    <div>
      <p class="foot-h"><img src="{root}assets/mindinmotion-logo.png" alt="" width="24" height="24">MindInMotion</p>
      <p>MindInMotion is a film and video production company in Baltimore. See our work at <a href="https://mindinmotion.tv/">mindinmotion.tv</a>.</p>
      <p class="fine">Copyright MindInMotion LLC. Cold Open, Backlot and Lacquer are open source under GPL-3.0, and Dumptruck under Apache-2.0. Writers Block is free to use under the MIT license; its source code is not published. No warranty. Third-party components keep their own licenses, listed in each release.</p>
    </div>
    <nav aria-label="All apps"><p class="foot-h">Apps</p>{links}<a href="https://github.com/MIM18-code">GitHub</a></nav>
  </div>
</footer>
<script src="{root}assets/site.js" defer></script>
</body>
</html>
"""


def download_button(slug):
    rel = RELEASES[slug]
    return (f'<a class="button" data-app="{slug}" data-href="dmg" href="{rel["dmg"]}">Download '
            f'<small><span data-app="{slug}" data-field="size">{rel["size"]}</span></small></a>')


def build_index():
    parts = [head(
        title="Free Mac apps for filmmakers | MindInMotion Software",
        description="Free Mac apps for filmmakers from MindInMotion: write a script, dictate into Final Draft, budget and schedule the shoot, back up camera cards and make a Blu-ray.",
        path="/", root="", image="assets/og/index.png",
        extra_ld={"@context": "https://schema.org", "@type": "WebSite",
                  "name": "MindInMotion Software", "url": SITE + "/"})]
    strips = "".join(
        f'<li style="--tape: {APPS[slug]["tape"]}"><a href="#{slug}">'
        f'<span class="stage">{esc(APPS[slug]["stage"])}</span>'
        f'<b>{esc(APPS[slug]["name"])}</b>'
        f'<span class="line">{esc(APPS[slug]["tagline"])}</span></a></li>'
        for slug in ORDER)
    parts.append('<body>\n' + masthead("") + f"""
<main>
<section class="intro wrap">
  <h1>Free Mac apps for making a film</h1>
  <p>MindInMotion, an independent film company, makes five free apps for Apple Silicon Macs. Write the screenplay or dictate it into Final Draft, break it down, budget and schedule the shoot, back up the camera cards, and put the finished film on a Blu-ray. Four of the five are open source.</p>
  <ol class="strips" aria-label="The five apps">{strips}</ol>
</section>
""")
    first = True
    for slug in ORDER:
        app, rel = APPS[slug], RELEASES[slug]
        parts.append(f"""<section class="app wrap" id="{slug}" aria-labelledby="{slug}-title" style="--tape: {app["tape"]}">
  <div class="app-text">
    <div class="app-head">
      <img src="{app["icon"]}" alt="" width="64" height="64">
      <div>
        <p class="stage">{esc(app["stage"])}</p>
        <h2 id="{slug}-title"><a href="{slug}/">{esc(app["name"])}</a></h2>
      </div>
    </div>
    <div class="app-body">
      <p class="tagline">{esc(app["tagline"])}</p>
      <p class="summary">{esc(app["summary"])}</p>
      <div class="actions">
        {download_button(slug)}
        <a class="more" href="{slug}/">More about {esc(app["name"])}</a>
      </div>
      <p class="fineprint">Version <span data-app="{slug}" data-field="version">{rel["version"]}</span>. {esc(app["macos"])}, Apple Silicon. {app["license"]}.</p>
    </div>
  </div>
  {shot(slug, "", lazy=not first, wide=True, link=f"{slug}/")}
</section>
""")
        first = False
    parts.append("</main>\n" + footer(""))
    (ROOT / "index.html").write_text("".join(parts))


def media_size(path):
    from PIL import Image
    return Image.open(ROOT / path).size


def clips_section(slug, root):
    app = APPS[slug]
    if "clips" not in app:
        return ""
    figures = []
    for name, title, *caption in app["clips"]:
        w, h = media_size(f"assets/video/{slug}-{name}.webp")
        figures.append(
            f'<figure><video controls muted playsinline preload="none" width="{w}" height="{h}" '
            f'poster="{root}assets/video/{slug}-{name}.webp" aria-label="{esc(title)}">'
            f'<source src="{root}assets/video/{slug}-{name}.mp4" type="video/mp4"></video>'
            f"<figcaption>{esc(caption[0] if caption else title)}</figcaption></figure>")
    hint = ""
    if "guide" in app:
        guide = app["guide"][0].rsplit("/", 1)[0] + "/videos/index.html"
        hint = f'\n      <p class="hint"><a href="{root}{guide}">Full-length versions are in the user guide.</a></p>'
    return f"""<section aria-labelledby="clips-title">
      <h2 id="clips-title">See it work</h2>{hint}
      <div class="clips{" one" if len(figures) == 1 else ""}">
        {chr(10).join("        " + f for f in figures).strip()}
      </div>
    </section>
"""


def gallery_section(slug, root):
    app = APPS[slug]
    if "gallery" not in app:
        return ""
    figures = []
    for name, caption in app["gallery"]:
        w, h = media_size(f"assets/shots/{slug}-{name}-720.webp")
        figures.append(
            f'<figure><a href="{root}assets/shots/{slug}-{name}-1440.webp">'
            f'<img src="{root}assets/shots/{slug}-{name}-720.webp" width="{w}" height="{h}" '
            f'alt="{esc(app["name"])} screenshot" loading="lazy" decoding="async"></a>'
            f"<figcaption>{esc(caption)}</figcaption></figure>")
    title = "More screenshots" if len(figures) > 1 else "Another screenshot"
    return f"""<section aria-labelledby="gallery-title">
      <h2 id="gallery-title">{title}</h2>
      <div class="gallery{" one" if len(figures) == 1 else ""}">
        {chr(10).join("        " + f for f in figures).strip()}
      </div>
    </section>
"""


def install_section(slug, root):
    app, rel = APPS[slug], RELEASES[slug]
    out = [f"""<section id="install" aria-labelledby="install-title">
      <h2 id="install-title">Install</h2>
      <p>{esc(app["install_note"])}</p>
      <p class="actions">{download_button(slug)}</p>
"""]
    if "guide" in app:
        page, bundle = app["guide"]
        out.append(f"""      <p>The <a href="{root}{page}">{esc(app["name"])} user guide</a> has screenshots and captioned walkthroughs. You can also <a href="{root}{bundle}" download>download the whole guide</a> to read offline.</p>
""")
    tech = []
    if "brew" in app:
        tap = app["brew"]
        tech.append(f"""        <h3>Homebrew</h3>
        <div class="code">
          <pre id="brew-{slug}">brew tap MIM18-code/{tap}
brew trust MIM18-code/{tap}
brew install --cask {tap}</pre>
          <button class="copy" type="button" data-copy="brew-{slug}">Copy</button>
        </div>
        <p class="small">{app["brew_note"]}</p>
""")
    if "clone" in app:
        tech.append(f"""        <h3>Build from source</h3>
        <div class="code">
          <pre id="src-{slug}">git clone {app["clone"]}</pre>
          <button class="copy" type="button" data-copy="src-{slug}">Copy</button>
        </div>
        <p class="small">The README walks through the Python engine, FFmpeg and the SwiftUI app build.</p>
""")
    rows = []
    if "repo" in app:
        rows.append(f'<li><a href="{app["repo"]}">Source code</a><span class="aside">{app["license"]}, on GitHub</span></li>')
    if "source" in rel:
        label = "Source archive" if "repo" in app else "Source code"
        note = rel["source_note"] if "repo" in app else f'{app["license"]}, {rel["source_note"]}'
        rows.append(f'<li><a data-app="{slug}" data-href="source" href="{rel["source"]}">{label}</a><span class="aside">{note}</span></li>')
    if "sums" in rel:
        rows.append(f'<li><a data-app="{slug}" data-href="sums" href="{rel["sums"]}">SHA-256 checksums</a><span class="aside">App release files</span></li>')
    if "guide" in app:
        rows.append(f'<li><a href="{root}downloads/GUIDE-SHA256SUMS">Guide checksums</a><span class="aside">SHA-256 for the guide ZIPs</span></li>')
    rows.append(f'<li><a data-app="{slug}" data-href="release" href="{rel["release"]}">Release notes</a><span class="aside">On GitHub</span></li>')
    has_source = "repo" in app or "source" in rel
    if "brew" in app:
        summary = "Homebrew, source code and checksums"
    elif has_source:
        summary = "Source code and checksums"
    else:
        summary = "Checksums and release notes"
    out.append(f"""      <details class="tech">
        <summary>{summary}</summary>
{"".join(tech)}        <ul class="links">
          {chr(10).join("          " + r for r in rows).strip()}
        </ul>
        <p class="hash" data-app="{slug}" data-field="sha" data-file="{rel["dmg_file"]}">DMG SHA-256: {rel["sha256"]}</p>
      </details>
    </section>
""")
    return "".join(out)


def build_app(slug):
    app, rel = APPS[slug], RELEASES[slug]
    root = "../"
    ld = {
        "@context": "https://schema.org", "@type": "SoftwareApplication",
        "name": app["name"], "description": app["description"],
        "url": f"{SITE}/{slug}/",
        "applicationCategory": app["category"],
        "operatingSystem": app["macos"].replace("macOS", "macOS").split(" or later")[0] + " or later (Apple Silicon)",
        "softwareVersion": rel["version"],
        "downloadUrl": rel["dmg"],
        "license": "https://spdx.org/licenses/" + {"GPL-3.0": "GPL-3.0-only"}.get(app["license"], app["license"]) + ".html",
        "image": f"{SITE}/{app['icon']}",
        "screenshot": f"{SITE}/assets/shots/{app.get('shot', slug)}-1600.webp",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "author": {"@type": "Organization", "name": "MindInMotion", "url": SITE + "/"},
    }
    features = "".join(f"        <div><dt>{esc(label)}</dt><dd>{body}</dd></div>\n" for label, body in app["features"])
    note = f'<p class="note">{esc(app["note"])}</p>\n    ' if "note" in app else ""
    size_note = f' {esc(app["size_note"])}' if "size_note" in app else ""
    guide_link = f'<a class="more" href="{root}{app["guide"][0]}">User guide</a>' if "guide" in app else ""
    extras = ""
    if "extras" in app:
        intro, items = app["extras"]
        extras = ('<section aria-labelledby="extras-title">\n      <h2 id="extras-title">Optional extras</h2>\n'
                  f"      <p>{esc(intro)}</p>\n      <ul>" + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>\n    </section>\n    ")
    faq = "".join(f"      <h3>{esc(q)}</h3>\n      <p>{esc(a)}</p>\n" for q, a in app["faq"])
    others = "".join(
        f'<li style="--tape: {APPS[o]["tape"]}"><a href="{root}{o}/"><b>{esc(APPS[o]["name"])}</b><span>{esc(APPS[o]["tagline"])}</span></a></li>'
        for o in ORDER if o != slug)
    page = head(title=app["title"], description=app["description"], path=f"/{slug}/", root=root,
                image=f"assets/og/{slug}.png", extra_ld=ld)
    page += f"""<body style="--tape: {app["tape"]}">
{masthead(root, slug)}
<div class="wrap">
  <header class="app-top">
    <img class="app-icon" src="{root}{app["icon"]}" alt="" width="72" height="72">
    <p class="stage">{esc(app["stage"])}</p>
    <h1><span class="name">{esc(app["name"])}</span> <span class="what">{esc(app["what"])}</span></h1>
    <p class="lede">{esc(app["lede"])}</p>
    <div class="actions">
      {download_button(slug)}
      {guide_link}
    </div>
    <p class="fineprint">Version <span data-app="{slug}" data-field="version">{rel["version"]}</span>. {esc(app["macos"])}, Apple Silicon. Free, {app["license"]}.{size_note} <a href="#install">Other ways to install</a></p>
  </header>
  {shot(slug, root, lazy=False, wide=True)}
  <main class="page">
    {note}<section aria-labelledby="features-title">
      <h2 id="features-title">What it does</h2>
      <dl class="features">
{features}      </dl>
    </section>
    {clips_section(slug, root)}{gallery_section(slug, root)}{extras}<section class="faq" aria-labelledby="faq-title">
      <h2 id="faq-title">Questions</h2>
{faq}    </section>
    {install_section(slug, root)}  </main>
  <nav class="others" aria-label="The other apps">
    <h2>The other apps</h2>
    <ul>{others}</ul>
  </nav>
</div>
"""
    page += footer(root)
    out = ROOT / slug
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page)


def build_meta():
    urls = ["/"] + [f"/{slug}/" for slug in ORDER] + ["/guides/cold-open/", "/guides/backlot/"]
    body = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + body + "</urlset>\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    page = head(title="Page not found | MindInMotion Software",
                description="That page isn't here. The five MindInMotion apps are listed on the home page.",
                path="/404.html", root="/", image="assets/og/index.png")
    page = page.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    page += ('<body>\n' + masthead("/") + '<div class="wrap">' + """
<section class="intro">
  <h1>That page isn't here</h1>
  <p>It may have moved when each app got a page of its own. <a href="/">The five apps are listed on the home page.</a></p>
</section>
<div class="page-end"></div>
</div>
""" + footer("/"))
    (ROOT / "404.html").write_text(page)


def build_og():
    """Share images: the app's strip color, its name, and its screenshot."""
    from PIL import Image, ImageDraw, ImageFont
    colors = {"green": "#4CC97A", "teal": "#2CC0B2", "blue": "#6FA0FF", "yellow": "#F7BF34", "red": "#F4705C"}
    bold = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
    regular = "/System/Library/Fonts/Supplemental/Arial.ttf"
    out = ROOT / "assets/og"
    out.mkdir(exist_ok=True)
    for slug in ORDER:
        app = APPS[slug]
        im = Image.new("RGB", (1200, 630), colors[app["color"]])
        d = ImageDraw.Draw(im)
        d.text((60, 54), app["name"], font=ImageFont.truetype(bold, 86), fill="black")
        d.text((62, 160), app["what"], font=ImageFont.truetype(regular, 32), fill="black")
        s = Image.open(ROOT / f"assets/shots/{app.get('shot', slug)}-1600.webp").convert("RGB")
        s = s.resize((1080, round(s.height * 1080 / s.width)), Image.LANCZOS)
        frame = Image.new("RGB", (s.width + 6, s.height + 6), "black")
        frame.paste(s, (3, 3))
        im.paste(frame, (60, 236))
        im.save(out / f"{slug}.png", optimize=True)
    im = Image.new("RGB", (1200, 630), "black")
    d = ImageDraw.Draw(im)
    band = 630 // 6
    d.text((60, 22), "Free Mac apps for making a film", font=ImageFont.truetype(bold, 62), fill="white")
    for i, slug in enumerate(ORDER):
        app = APPS[slug]
        top = band * (i + 1)
        d.rectangle([0, top, 1200, top + band], fill=colors[app["color"]])
        d.text((60, top + 22), app["name"], font=ImageFont.truetype(bold, 54), fill="black")
        size = 26  # shrink a long tagline until it fits beside the name
        while d.textlength(app["tagline"], font=ImageFont.truetype(regular, size)) > 650 and size > 16:
            size -= 1
        d.text((490, top + 52), app["tagline"], font=ImageFont.truetype(regular, size), fill="black", anchor="lm")
    im.save(out / "index.png", optimize=True)


if __name__ == "__main__":
    build_index()
    for slug in ORDER:
        build_app(slug)
    build_meta()
    if pathlib.Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf").exists():
        build_og()
    else:
        print("skipped share images (macOS fonts not found)")
    print("built index.html,", ", ".join(f"{s}/index.html" for s in ORDER), "sitemap.xml, robots.txt, 404.html and share images")
