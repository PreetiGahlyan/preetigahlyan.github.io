/* PlinkyPenny shared renderer — builds the home grid, every footer
   song list, and the song count from /songs.js. Do not edit per song. */
(function () {
  var S = window.PP_SONGS || [];
  function esc(t) {
    return String(t)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  // Footer song pills (on every song page)
  var f = document.getElementById("pp-song-footer");
  if (f) {
    f.innerHTML = S.map(function (s) {
      return (
        '<a class="sng" href="/songs/' + s.slug + '/">' + esc(s.song) + "</a>"
      );
    }).join("");
  }

  // Home grid cards
  var g = document.getElementById("pp-song-grid");
  if (g) {
    g.innerHTML = S.map(function (s) {
      return (
        '<div class="song">' +
        '<div class="st" style="background:' +
        s.color +
        ';"><span class="emo">' +
        s.emoji +
        "</span></div>" +
        '<div class="sb">' +
        '<div class="eyebrow" style="color:' +
        s.color +
        ';">' +
        esc(s.eyebrow) +
        "</div>" +
        "<h3>" +
        esc(s.card) +
        "</h3>" +
        '<div class="links">' +
        '<a href="/songs/' +
        s.slug +
        '/#watch">▶ Song</a>' +
        '<a href="/games/' +
        s.slug +
        '/">🎮 Game</a>' +
        '<a href="/songs/' +
        s.slug +
        "/" +
        s.printable +
        '" download>🖨️ Printable</a>' +
        "</div>" +
        "</div></div>"
      );
    }).join("");
  }

  // Song count (anywhere with data-pp-count)
  var c = document.querySelectorAll("[data-pp-count]");
  for (var i = 0; i < c.length; i++) c[i].textContent = S.length;
})();
