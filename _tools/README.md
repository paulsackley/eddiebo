# _tools (not part of the website — don't upload)

Scripts used to build and maintain parts of eddiebo.com.

- `build_disc.py` — regenerates `discography.html` (albums, singles, Tom Lawrie's notes and label scans) from `discography_source.html` + the data in the script, `sg.json` (Tom's notes, extracted from the Soul Generation archive) `trims.py` (buying/selling remarks removed from Tom's notes) and `tracklists.json` (album track lists, taken from the old pop-up pages before they were removed). Run `a11y_pages.py` afterwards.
- `extract_sg.py` — how `sg.json` was extracted from the archived Soul Generation pages (the archive itself has been removed). `disc/` holds plain-text copies of those pages.
- `a11y_pages.py` — site-wide accessibility fixes (language, titles, skip link, page regions, headings).
- `transcribe.py`, `format_transcripts.py`, `transcripts/` — Whisper transcription of the WFMU interviews.
- `shrink_audio.py` — re-encoded the homepage MP3s (originals are in the backup folder).
