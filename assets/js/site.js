/* RetroMan site scripts: LED dot-matrix marquee + gallery lightbox. No dependencies. */
(function () {
  "use strict";
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- LED marquee ---------- */
  // 5x7 bitmap font, one string per row.
  var F = {
    A:"01110 10001 10001 11111 10001 10001 10001", B:"11110 10001 10001 11110 10001 10001 11110",
    C:"01110 10001 10000 10000 10000 10001 01110", D:"11110 10001 10001 10001 10001 10001 11110",
    E:"11111 10000 10000 11110 10000 10000 11111", F:"11111 10000 10000 11110 10000 10000 10000",
    G:"01110 10001 10000 10111 10001 10001 01111", H:"10001 10001 10001 11111 10001 10001 10001",
    I:"01110 00100 00100 00100 00100 00100 01110", J:"00111 00010 00010 00010 00010 10010 01100",
    K:"10001 10010 10100 11000 10100 10010 10001", L:"10000 10000 10000 10000 10000 10000 11111",
    M:"10001 11011 10101 10101 10001 10001 10001", N:"10001 10001 11001 10101 10011 10001 10001",
    O:"01110 10001 10001 10001 10001 10001 01110", P:"11110 10001 10001 11110 10000 10000 10000",
    Q:"01110 10001 10001 10001 10101 10010 01101", R:"11110 10001 10001 11110 10100 10010 10001",
    S:"01111 10000 10000 01110 00001 00001 11110", T:"11111 00100 00100 00100 00100 00100 00100",
    U:"10001 10001 10001 10001 10001 10001 01110", V:"10001 10001 10001 10001 10001 01010 00100",
    W:"10001 10001 10001 10101 10101 10101 01010", X:"10001 10001 01010 00100 01010 10001 10001",
    Y:"10001 10001 01010 00100 00100 00100 00100", Z:"11111 00001 00010 00100 01000 10000 11111",
    "0":"01110 10001 10011 10101 11001 10001 01110", "1":"00100 01100 00100 00100 00100 00100 01110",
    "2":"01110 10001 00001 00010 00100 01000 11111", "3":"11111 00010 00100 00010 00001 10001 01110",
    "4":"00010 00110 01010 10010 11111 00010 00010", "5":"11111 10000 11110 00001 00001 10001 01110",
    "6":"00110 01000 10000 11110 10001 10001 01110", "7":"11111 00001 00010 00100 01000 01000 01000",
    "8":"01110 10001 10001 01110 10001 10001 01110", "9":"01110 10001 10001 01111 00001 00010 01100",
    " ":"00000 00000 00000 00000 00000 00000 00000", "!":"00100 00100 00100 00100 00100 00000 00100",
    "-":"00000 00000 00000 11111 00000 00000 00000", ".":"00000 00000 00000 00000 00000 00000 00100",
    ":":"00000 00100 00000 00000 00000 00100 00000", "+":"00000 00100 00100 11111 00100 00100 00000",
    ",":"00000 00000 00000 00000 00100 00100 01000"
  };
  var COLORS = ["#ffe03d", "#ff4fd8", "#2de2e6", "#ff9f1c", "#4dff7a"];

  // Turn a message into columns of 7-bit pixels, each tagged with a color.
  function columns(msg, colorIndex) {
    var cols = [];
    msg.toUpperCase().split("").forEach(function (ch, i) {
      var g = (F[ch] || F[" "]).split(" ");
      var color = COLORS[(colorIndex + i) % COLORS.length];
      for (var x = 0; x < 5; x++) {
        var col = [];
        for (var y = 0; y < 7; y++) col.push(g[y][x] === "1");
        cols.push({ on: col, color: color });
      }
      cols.push({ on: [0,0,0,0,0,0,0], color: color }); // letter gap
    });
    return cols;
  }

  document.querySelectorAll(".marquee__canvas").forEach(function (canvas) {
    var msgs = (canvas.dataset.messages || "RETROMAN").split("|");
    var ctx = canvas.getContext("2d");
    var rows = 9, dot, w, h, nCols, tape = [], offset = 0;

    function build() {
      tape = [];
      msgs.forEach(function (m, i) {
        tape = tape.concat(columns(m, i), columns("   +   ", 0).map(function (c) { c.color = "#ffcfa1"; return c; }));
      });
    }
    function resize() {
      var r = canvas.getBoundingClientRect();
      var dpr = window.devicePixelRatio || 1;
      h = r.height; w = r.width;
      dot = h / rows;
      nCols = Math.ceil(w / dot) + 1;
      canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function draw() {
      ctx.clearRect(0, 0, w, h);
      var rad = dot * 0.36;
      for (var c = 0; c < nCols; c++) {
        var col = tape[(c + offset) % tape.length];
        for (var y = 0; y < rows; y++) {
          var lit = y > 0 && y < 8 && col.on[y - 1];
          ctx.beginPath();
          ctx.arc(c * dot + dot / 2, y * dot + dot / 2, rad, 0, Math.PI * 2);
          if (lit) {
            ctx.fillStyle = col.color; ctx.shadowColor = col.color; ctx.shadowBlur = dot * 0.8;
          } else {
            ctx.fillStyle = "#16163a"; ctx.shadowBlur = 0;
          }
          ctx.fill();
        }
      }
      ctx.shadowBlur = 0;
    }
    build(); resize(); draw();
    window.addEventListener("resize", function () { resize(); draw(); });
    if (!reduced) {
      var last = 0;
      (function tick(t) {
        if (t - last > 70) { offset = (offset + 1) % tape.length; draw(); last = t; }
        requestAnimationFrame(tick);
      })(0);
    }
  });

  /* ---------- Lightbox ---------- */
  var box = document.querySelector(".lightbox");
  if (box) {
    var img = box.querySelector("img"), cap = box.querySelector("figcaption");
    var links = Array.prototype.slice.call(document.querySelectorAll("[data-lightbox]"));
    var idx = 0, lastFocus = null;
    function show(i) {
      idx = (i + links.length) % links.length;
      var a = links[idx];
      img.src = a.getAttribute("href");
      img.alt = a.querySelector("img").alt;
      cap.textContent = (a.dataset.caption || "") + "  " + (idx + 1) + "/" + links.length;
    }
    function open(i) { lastFocus = document.activeElement; show(i); box.hidden = false; box.querySelector(".lightbox__close").focus(); document.body.style.overflow = "hidden"; }
    function close() { box.hidden = true; document.body.style.overflow = ""; if (lastFocus) lastFocus.focus(); }
    links.forEach(function (a, i) { a.addEventListener("click", function (e) { e.preventDefault(); open(i); }); });
    box.querySelector(".lightbox__close").addEventListener("click", close);
    box.querySelector(".lightbox__prev").addEventListener("click", function () { show(idx - 1); });
    box.querySelector(".lightbox__next").addEventListener("click", function () { show(idx + 1); });
    box.addEventListener("click", function (e) { if (e.target === box) close(); });
    document.addEventListener("keydown", function (e) {
      if (box.hidden) return;
      if (e.key === "Escape") close();
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
  }

  /* ---------- 404 continue countdown ---------- */
  var count = document.querySelector("[data-countdown]");
  if (count) {
    var n = 9;
    var timer = setInterval(function () {
      n -= 1; count.textContent = n;
      if (n <= 0) { clearInterval(timer); window.location.href = count.dataset.countdown; }
    }, 1000);
  }
})();
