/* ===========================================================
   PlinkyPenny — SINGLE SOURCE OF TRUTH for all songs.
   To add a new song, add ONE entry to the list below, then
   create its /songs/<slug>/ page and /games/<slug>/ page.
   The home grid, every footer, and the song count update
   themselves — you never edit the other pages again.

   Fields:
     slug      folder name under /songs/ and /games/
     song      name shown in footer pills (the song's title)
     card      heading shown on the home grid card
     eyebrow   small label above the card heading
     color     card header colour (hex)
     emoji     icon shown on the card header
     printable filename of the PDF inside /songs/<slug>/
   =========================================================== */
window.PP_SONGS = [
  {
    slug: "saving-jar",
    song: "The Saving Jar",
    card: "Penny in the Jar",
    eyebrow: "Saving",
    color: "#E8A93B",
    emoji: "🪙",
    printable: "plinkypenny-saving-printable.pdf",
  },
  {
    slug: "needs-or-wants",
    song: "Needs or Wants",
    card: "Needs Come First",
    eyebrow: "Needs vs Wants",
    color: "#1FA98C",
    emoji: "🧺",
    printable: "plinkypenny-needs-printable.pdf",
  },
  {
    slug: "earn",
    song: "It Doesn't Grow on Trees",
    card: "It Doesn't Grow on Trees",
    eyebrow: "Earning",
    color: "#E8565D",
    emoji: "💪",
    printable: "plinkypenny-printable-helping-chart.pdf",
  },
  {
    slug: "tick-tock",
    song: "Tick Tock",
    card: "Tick Tock",
    eyebrow: "Patience",
    color: "#6A4CC4",
    emoji: "⏳",
    printable: "plinkypenny-ticktock-printable.pdf",
  },
  {
    slug: "give",
    song: "Save a Little, Give a Little",
    card: "Save a Little, Give a Little",
    eyebrow: "Spend · Save · Give",
    color: "#3F8FD6",
    emoji: "🤝",
    printable: "plinkypenny-give-printable.pdf",
  },
  {
    slug: "this-one-or-that-one",
    song: "This One or That One",
    card: "This One or That One",
    eyebrow: "Making Choices",
    color: "#8A6BE0",
    emoji: "🧸",
    printable: "plinkypenny-thisorthat-printable.pdf",
  },
  {
    slug: "little-by-little",
    song: "Little by Little",
    card: "Little by Little",
    eyebrow: "Saving Over Time",
    color: "#1FA98C",
    emoji: "🪙",
    printable: "plinkypenny-littlebylittle-printable.pdf",
  },
];
