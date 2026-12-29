# The Red Puzzles

Website for the Red puzzle pages: the four puzzles, the emails sent by Red, documents, links, a timeline and what has been solved.

The finished site is in `docs/`. It is plain HTML, so any web host can serve that folder.

## Changing something
1. Edit a file in `content/`:
   - `emails.json`: Red's emails (screenshots go in `docs/img/emails/`)
   - `site.json`: links, timeline, and `discord` (paste an invite link there and it appears on the links page)
   - `status.md`: what is solved, open or ruled out
   - `findings/`: the write-ups; a new `.md` file becomes a page
2. Run `python build.py`. It only needs Python.
3. Commit and push.

The pages in `docs/*.html` are overwritten by the build. `docs/style.css` and `docs/rings.js` are edited directly.
New puzzle images: `python import_images.py ../images` (needs Pillow), then build.

## Before adding screenshots
Crop them to Red's message. Never publish a solver's email address or a private person's name.
