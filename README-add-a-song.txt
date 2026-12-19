HOW TO ADD A NEW SONG  (you now touch only ONE shared file)
============================================================

1) Open  songs.js  and add ONE entry to the list
   (copy an existing line and change the fields). That's the only
   file that controls the home grid, every footer, and the song count.

2) Create the new song's two folders (copy an existing one as a start):
   - /songs/<slug>/index.html     your song page. Change: the <title>,
     the hero heading + tagline, the YouTube embed id, and the two
     card blurbs. Drop the printable PDF in the same folder.
   - /games/<slug>/index.html     the game (copy an existing game, or
     ask for a new one).

That's it. The home grid, all footers, and the "N songs" count update
themselves from songs.js — you never edit the other song pages again.

Note: the grid + footers are rendered by /pp.js from /songs.js, so keep
both files at the site root, and keep this on a normal web server (they
load via "/songs.js", not as a file opened directly from disk).
