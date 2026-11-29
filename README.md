# eddiebo.com — The Official Eddie Bo Web Site

The website of Eddie Bo (Edwin Joseph Bocage, 1929–2009), the New Orleans pianist, singer, songwriter and producer.

Paul Sackley built the original site working with Eddie, and is updating it with Veronica Randolph, Eddie's partner. This 2026 update makes the site work on phones, meets accessibility standards (WCAG 2.1 AA), and adds an expanded discography, a combined homepage feed, embedded videos and transcripts.

## What's in this repository (and what isn't)

This public repository holds the site's **pages, styles, scripts and build tools**. The text on the pages is the text of the public website.

**Included, with permission:** the site's photographs (banner by Chris Ryan; home page photo provided by Veronica Randolph; biography and gallery photos), album covers, the collage, Tom Lawrie's discography notes and record-label scans (*Soul Generation*, used with his permission), and the recordings played on the home page.

**Not included:** the WFMU interview recordings and their transcripts (awaiting permission from WFMU), press clippings and full copies of articles (the site links to the originals instead), and photos in the folder that the site doesn't use. These are listed in `.gitignore` and kept separately by the site's maintainers, so the WFMU players and transcript links won't work in a copy of this repository.

Please don't reuse the site's text, images or recordings elsewhere without permission. Questions about Eddie Bo's music and licensing: see the Licensing and Publishing contact on the site.

---

## Previewing the site on your computer

The site is plain HTML, CSS and a little JavaScript. There is nothing to install or build.

1. Open Terminal and go to this folder.
2. Start a small local web server:
   ```
   python3 -m http.server 8765
   ```
3. Open <http://localhost:8765/> in a browser.

To see it on a phone on the same Wi-Fi network, use your computer's local address instead of `localhost`, e.g. `http://192.168.1.153:8765/`. (On a Mac: System Settings → Wi-Fi → Details → IP address.)

Opening the HTML files directly (double-clicking them) works too, but some browsers won't load the styles that way.

---

## What's where

| Path | What it is |
|---|---|
| `index.html` | Home page: memorial, then one feed of *Eddie's Corner* posts and *From the Vault* recordings |
| `transcript_wfmu_part1.html`, `transcript_wfmu_part2.html` *(not in this repository)* | Transcripts of the 2006 WFMU interview, linked from the home page. Held out until WFMU gives permission |
| `bio.html` | Biography, *In the Press*, and the Eddie Bo Links list |
| `discography.html` | Albums, Eddie's singles by label, and records for other artists, with Tom Lawrie's notes and label scans. **Generated — see below.** |
| `merch.html` | CD shop (PayPal). Due to be replaced. |
| `video.html` | Embedded YouTube performances |
| `archive_corner.html`, `archive_vault.html` | Redirect old links to the home page feed |
| `album*.html` | Old photo galleries, currently not linked from the menu (kept for review) |
| `discography/` | Eddie's recording notes for two albums (linked from the discography) |
| `css/style.css` | The one stylesheet used by every page |
| `js/menu.js` | The phone "☰ Menu" button |
| `js/gallery.js`, `css/gallery.css` | Used only by the old photo galleries |
| `audio/` *(WFMU recordings not in this repository)* | MP3s played on the home page, plus a few unused recordings kept for later |
| `images/` *(press and unused photos not in this repository)* | Photos, album covers, `labels/` (record label scans), `icons/` (browser/phone icons), `og_eddie_bo.jpg` (link-sharing preview) |
| `docs/` *(only `condolences.pdf` is in this repository)* | PDFs. Only `condolences.pdf` is linked from the site; the others are press clippings kept for reference |
| `newyorktimes_1993-04-08.htm`, `timespicayune_2006-04-29.html` *(not in this repository)* | Full copies of two articles, kept for reference only (**don't upload** — the site links to the originals instead) |
| `_tools/` | Scripts used to build parts of the site (**don't upload**). The raw interview transcripts they read are kept out of this repository. See `_tools/README.md` |

---

## Making changes

- **Edit the HTML files directly.** Each page is self-contained; the banner, menu and footer are repeated on every page, so a change to those needs making on each page.
- **When you change `css/style.css`, bump its version number on every page.** Each page links to `css/style.css?v=21`. Change the number (to `v=22`, etc.) everywhere so phones and browsers fetch the new file instead of a stale saved copy. A find-and-replace across all `.html` files does it.
- **The Discography page is generated.** Don't hand-edit the album or singles lists in `discography.html` — they'd be overwritten. Change the data in `_tools/build_disc.py` instead and rebuild (instructions at the top of that file).
- **Keep it accessible.** Every image needs a meaningful `alt` description (or `alt=""` if it's purely decorative), headings should go in order (one `h1` per page), and text colours should keep at least 4.5:1 contrast. The site's text orange is `#C24E00` and the link/bar green is `#01703A`.
- **Links open in the same tab** (no `target="_blank"`).

---

## Publishing to eddiebo.com

The site is hosted at **HostGator**. The domain is registered at **GoDaddy** (privately, through Domains By Proxy) and **expires January 21, 2027** — make sure it renews.

Upload with HostGator's cPanel **File Manager** or an FTP app (e.g. Cyberduck or FileZilla) to the site's `public_html` folder.

**Upload:** all `.html` pages, `css/`, `js/`, `images/`, `audio/`, `discography/`, and `docs/condolences.pdf`.

**Don't upload:** `_tools/`, `_notes/`, `README.md`, `.gitignore`, the two full article copies (`newyorktimes_1993-04-08.htm`, `timespicayune_2006-04-29.html`), or the other PDFs in `docs/`.

**Delete from the server** any old files that are no longer part of the site — uploading only adds and replaces, it doesn't remove. These include `about_rss.html`, `feed.xml`, `images/rss.gif`, `discography_old.html`, `liveschedule.html`, `links.html`, `email.html`, `resources.html`, `loading.html`, the old track-list pages in `discography/` (`saints.html`, `we_come_to_party.html`, `nine_yards_of_funk.html`, `new_orleans_solo_piano.html`, `back_up_this_train.html`, `a_shoot_from_the_root.html`, `loading.html`), and the old scripts and styles (`js/common.js`, `js/popup.js`, `js/scroll_gallery.js`, `js/subModal.js`, `js/video.js`, `css/popup.css`, `css/left_right_click*.css`).

---

## Before going live

- [ ] Proofread the WFMU interview transcripts (the on-page disclaimer says they've been reviewed by hand).
- [ ] Replace or remove the PayPal shop (`merch.html`) and the 2009 mail-order details at the top of `discography.html`.
- [ ] Confirm the licensing contact, `eddie_bo@cox.net`, still works.
- [ ] Decide what to do with the photo galleries (`album*.html`).
- [ ] Check the year of the Jazz Fest recording on the home page (labelled 2005; a set list in `audio/` is from May 4, 2000).
- [ ] Permission for the WFMU interview recordings.

---

## Credits

- **Discography research, notes and label scans:** Tom Lawrie, *Soul Generation* — used with permission.
- **Photographs:** Chris Ryan (banner and galleries), Matthew of Baton Rouge (home page), Sonny & Helen Barksdale (Jazz Fest gallery), and the photographers credited in the press clippings.
- **Interview:** Rex Doane, *Fool's Paradise*, WFMU (March 25, 2006).
- **Web design:** Paul Sackley.

All music, writing and images remain the property of their respective owners. Eddie Bo's works are subject to copyright and publishing/licensing agreements with Eddie Bo / Eboville Publishing Company.
