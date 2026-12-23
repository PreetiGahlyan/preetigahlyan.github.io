HOW TO ADD A NEW SONG
=====================

You edit ONE data file, then run ONE command. The home grid, every
footer, and the song count all update themselves — and they get baked
into the static HTML so Google and link-preview bots see them too.

STEPS
-----
1) Edit  songs.js  — add one entry to the list (copy an existing line
   and change the fields). This is the single source of truth.

2) Create the new song's two folders (copy an existing one to start):
   - /songs/<slug>/index.html     the song page. Change the <title>,
     the hero heading + tagline, the YouTube embed id, and the two
     card blurbs. Put the printable PDF in this same folder.
   - /games/<slug>/index.html     the game (copy an existing game).

3) Run the generator from the site root:

       python3 generate.py

   This bakes the grid, footers, and count into the HTML.

4) Commit the changed files.

HOW IT WORKS
------------
- songs.js      = the data (your source of truth).
- generate.py   = bakes that data into index.html + every /songs/*/
                  page as plain HTML, so search engines and the link
                  cards people see when they share plinkypenny.com are
                  correct WITHOUT needing JavaScript.
- pp.js         = still runs in the visitor's browser as a live fallback
                  and renders the exact same thing, so nothing looks
                  different on screen.

Keep songs.js, pp.js and generate.py at the site root. generate.py is
safe to run as many times as you like. If you ever forget to run it,
visitors in a browser still see the right songs (pp.js handles that) —
only crawlers/previews would be stale until you run it.

AUTOMATIC BUILD (GitHub Action)
-------------------------------
.github/workflows/build.yml runs generate.py automatically on every push
that touches songs.js, index.html or songs/, and commits the baked HTML
back. So you can even add a song by editing songs.js in GitHub's web
editor — the grid/footers rebuild themselves. Running generate.py locally
still works and just means the Action finds nothing to do.

One-time setup: in your repo, go to Settings > Actions > General >
"Workflow permissions" and choose "Read and write permissions" so the
Action can push its commit.
