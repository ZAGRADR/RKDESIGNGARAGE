(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ---------- mobile menu ---------- */
  var menuBtn = $(".menu-btn");
  var nav = $("#site-nav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---------- lightbox ---------- */
  var dlg = $("#lb");
  if (dlg && typeof dlg.showModal === "function") {
    var img = $("img", dlg);
    var cap = $("figcaption", dlg);
    var links = [];
    var idx = 0;

    var show = function (i) {
      idx = (i + links.length) % links.length;
      var a = links[idx];
      var text = a.getAttribute("data-caption") || "";
      img.src = a.getAttribute("href");
      img.alt = text;
      cap.textContent = text;
      [idx + 1, idx - 1].forEach(function (n) {
        var l = links[(n + links.length) % links.length];
        if (l) { new Image().src = l.getAttribute("href"); }
      });
    };

    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[data-lb]");
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey) { return; }
      e.preventDefault();
      links = $$("a[data-lb]").filter(function (l) { return !l.closest("[hidden]"); });
      show(links.indexOf(a));
      dlg.showModal();
    });

    $(".lb-close", dlg).addEventListener("click", function () { dlg.close(); });
    $(".lb-prev", dlg).addEventListener("click", function () { show(idx - 1); });
    $(".lb-next", dlg).addEventListener("click", function () { show(idx + 1); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) { dlg.close(); } });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { show(idx - 1); }
      if (e.key === "ArrowRight") { show(idx + 1); }
    });
    dlg.addEventListener("close", function () { img.removeAttribute("src"); });

    var startX = null;
    dlg.addEventListener("touchstart", function (e) { startX = e.changedTouches[0].clientX; }, { passive: true });
    dlg.addEventListener("touchend", function (e) {
      if (startX === null) { return; }
      var dx = e.changedTouches[0].clientX - startX;
      startX = null;
      if (Math.abs(dx) > 50) { show(idx + (dx < 0 ? 1 : -1)); }
    }, { passive: true });
  }

  /* ---------- carousels (project photo sets) ---------- */
  $$("ul.carousel").forEach(function (track) {
    var slides = $$(":scope > li", track);
    if (slides.length < 2) { return; }
    var heading = track.closest("section") && $("h2", track.closest("section"));
    var name = heading ? heading.textContent : "Photos";
    var make = function (tag, cls, html) {
      var el = document.createElement(tag);
      if (cls) { el.className = cls; }
      if (html) { el.innerHTML = html; }
      return el;
    };

    var wrap = make("div", "carousel-wrap");
    wrap.setAttribute("role", "region");
    wrap.setAttribute("aria-roledescription", "carousel");
    wrap.setAttribute("aria-label", name);
    var stage = make("div", "carousel-stage");
    var prev = make("button", "car-btn car-prev", "&#8249;");
    var next = make("button", "car-btn car-next", "&#8250;");
    prev.type = next.type = "button";
    prev.setAttribute("aria-label", "Previous photo");
    next.setAttribute("aria-label", "Next photo");
    var bar = make("div", "car-bar");
    var count = make("p", "car-count");
    count.setAttribute("aria-live", "polite");
    var strip = make("ul", "car-thumbs");
    strip.setAttribute("aria-label", name + " thumbnails");

    track.parentNode.insertBefore(wrap, track);
    stage.appendChild(track);
    stage.appendChild(prev);
    stage.appendChild(next);
    bar.appendChild(count);
    bar.appendChild(strip);
    wrap.appendChild(stage);
    wrap.appendChild(bar);
    track.tabIndex = 0;

    var thumbs = slides.map(function (li, i) {
      li.setAttribute("aria-roledescription", "slide");
      li.setAttribute("aria-label", (i + 1) + " of " + slides.length);
      var src = $("img", li);
      var b = make("button");
      b.type = "button";
      b.setAttribute("aria-label", "Show photo " + (i + 1));
      var t = make("img");
      t.src = src ? src.getAttribute("src") : "";
      t.alt = "";
      t.loading = "lazy";
      t.decoding = "async";
      b.appendChild(t);
      b.addEventListener("click", function () { go(i); });
      var item = make("li");
      item.appendChild(b);
      strip.appendChild(item);
      return b;
    });

    var cur = -1;
    var mark = function (i) {
      if (i === cur) { return; }
      cur = i;
      count.textContent = (i + 1) + " / " + slides.length;
      prev.disabled = i === 0;
      next.disabled = i === slides.length - 1;
      thumbs.forEach(function (b, n) { b.setAttribute("aria-current", n === i ? "true" : "false"); });
      var b = thumbs[i];
      var left = b.offsetLeft - (strip.clientWidth - b.offsetWidth) / 2;
      strip.scrollTo({ left: Math.max(0, left), behavior: "smooth" });
      // start loading the neighbours so the next swipe shows a photo, not a blank
      [i - 1, i + 1].forEach(function (n) {
        var im = slides[n] && $("img", slides[n]);
        if (im) { im.loading = "eager"; }
      });
    };
    var go = function (i) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      // one step slides smoothly; a jump from a thumbnail goes straight there
      track.scrollTo({ left: i * track.clientWidth, behavior: Math.abs(i - cur) > 1 ? "instant" : "smooth" });
      mark(i);
    };

    prev.addEventListener("click", function () { go(cur - 1); });
    next.addEventListener("click", function () { go(cur + 1); });
    track.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); go(cur - 1); }
      if (e.key === "ArrowRight") { e.preventDefault(); go(cur + 1); }
    });
    var timer = null;
    track.addEventListener("scroll", function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        mark(Math.round(track.scrollLeft / Math.max(1, track.clientWidth)));
      }, 60);
    }, { passive: true });
    window.addEventListener("resize", function () { track.scrollLeft = cur * track.clientWidth; });
    mark(0);
  });

  /* ---------- gallery filters ---------- */
  var gallery = $("#gallery");
  if (gallery) {
    var items = $$(".item", gallery);
    var count = $("#count");
    var empty = $("#empty");
    var only = $("#only-avail");
    var state = { year: "all", type: "all", avail: false };

    var readHash = function () {
      var h = location.hash.replace("#", "");
      if (h === "available") { state.avail = true; state.year = "all"; }
      else if (/^\d{4}$/.test(h)) { state.year = h; }
      else if (h === "") { state.year = "all"; }
    };

    var apply = function () {
      var n = 0;
      items.forEach(function (li) {
        var ok = (state.year === "all" || li.dataset.year === state.year) &&
                 (state.type === "all" || li.dataset.type === state.type) &&
                 (!state.avail || li.dataset.status === "available");
        li.hidden = !ok;
        if (ok) { n += 1; }
      });
      count.textContent = n + (n === 1 ? " work" : " works");
      empty.hidden = n > 0;
      only.checked = state.avail;
      $$(".chip[data-year]").forEach(function (c) {
        c.setAttribute("aria-pressed", c.dataset.year === state.year ? "true" : "false");
      });
      $$(".chip[data-type]").forEach(function (c) {
        c.setAttribute("aria-pressed", c.dataset.type === state.type ? "true" : "false");
      });
    };

    $$(".chip[data-year]").forEach(function (c) {
      c.addEventListener("click", function () {
        state.year = c.dataset.year;
        history.replaceState(null, "", state.year === "all" ? location.pathname : "#" + state.year);
        apply();
      });
    });
    $$(".chip[data-type]").forEach(function (c) {
      c.addEventListener("click", function () { state.type = c.dataset.type; apply(); });
    });
    only.addEventListener("change", function () {
      state.avail = only.checked;
      if (state.avail) { history.replaceState(null, "", "#available"); }
      else { history.replaceState(null, "", state.year === "all" ? location.pathname : "#" + state.year); }
      apply();
    });
    window.addEventListener("hashchange", function () { readHash(); apply(); });

    readHash();
    apply();
  }
})();
