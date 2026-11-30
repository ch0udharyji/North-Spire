(function () {
  "use strict";

  var THEME_KEY = "northspireDocsTheme";
  var root = document.documentElement;

  /* ------------------------------------------------------------- */
  /* Disable Right Click Context Menu                              */
  /* ------------------------------------------------------------- */
  document.addEventListener("contextmenu", function (e) {
    e.preventDefault();
  });

  /* ------------------------------------------------------------- */
  /* Atomic Theme Switcher (Light / Dark)                          */
  /* ------------------------------------------------------------- */
  function getPreferredTheme() {
    try {
      var saved = localStorage.getItem(THEME_KEY);
      if (saved === "light" || saved === "dark") return saved;
    } catch (e) {}
    return window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches
      ? "light"
      : "dark";
  }

  function applyTheme(theme) {
    root.classList.add("theme-switching");
    root.setAttribute("data-theme", theme);
    try { localStorage.setItem(THEME_KEY, theme); } catch (e) {}
    var sun = document.getElementById("icon-sun");
    var moon = document.getElementById("icon-moon");
    if (sun && moon) {
      sun.style.display = theme === "dark" ? "block" : "none";
      moon.style.display = theme === "light" ? "block" : "none";
    }
    void root.offsetHeight;
    root.classList.remove("theme-switching");
  }

  applyTheme(getPreferredTheme());

  var themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var current = root.getAttribute("data-theme") === "dark" ? "dark" : "light";
      applyTheme(current === "dark" ? "light" : "dark");
    });
  }

  /* ------------------------------------------------------------- */
  /* Mobile Sidebar Drawer                                         */
  /* ------------------------------------------------------------- */
  var sidebar = document.getElementById("sidebar");
  var menuBtn = document.getElementById("menu-toggle");
  if (menuBtn && sidebar) {
    menuBtn.addEventListener("click", function () {
      sidebar.classList.toggle("open");
    });
    sidebar.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        sidebar.classList.remove("open");
      });
    });
  }

  /* ------------------------------------------------------------- */
  /* Smooth Anchor Scrolling + Single Sidebar Scroll-Spy           */
  /* ------------------------------------------------------------- */
  document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
    anchor.addEventListener("click", function (e) {
      var href = anchor.getAttribute("href");
      if (!href || href === "#") return;
      var target = document.querySelector(href);
      if (!target) return;
      e.preventDefault();
      var top = target.getBoundingClientRect().top + window.scrollY - 82;
      window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
      if (history && history.replaceState) {
        try { history.replaceState(null, "", href); } catch (err) {}
      }
    });
  });

  var sections = Array.prototype.slice.call(document.querySelectorAll("section[data-sec]"));
  var sideLinks = Array.prototype.slice.call(document.querySelectorAll(".side-link[href^='#']"));

  function setActiveNav(id) {
    sideLinks.forEach(function (a) {
      a.classList.toggle("active", a.getAttribute("href") === "#" + id);
    });
  }

  if (sections.length) {
    var onScroll = function () {
      var y = window.scrollY + 125;
      var activeId = sections[0].id;
      for (var i = 0; i < sections.length; i++) {
        if (sections[i].offsetTop <= y) activeId = sections[i].id;
      }
      setActiveNav(activeId);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ------------------------------------------------------------- */
  /* Tabbed Code & CLI Showcase Panels                             */
  /* ------------------------------------------------------------- */
  document.querySelectorAll(".tabs").forEach(function (tabGroup) {
    var buttons = tabGroup.querySelectorAll(".tab-btn");
    var panels = tabGroup.querySelectorAll(".tab-panel");
    buttons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var target = btn.getAttribute("data-tab");
        buttons.forEach(function (b) { b.classList.toggle("active", b === btn); });
        panels.forEach(function (p) {
          p.classList.toggle("active", p.getAttribute("data-panel") === target);
        });
      });
    });
  });

  /* ------------------------------------------------------------- */
  /* Copy to Clipboard                                             */
  /* ------------------------------------------------------------- */
  function copyText(text, btn) {
    var done = function () {
      var orig = btn.textContent;
      btn.textContent = "Copied";
      btn.classList.add("copied");
      setTimeout(function () {
        btn.textContent = orig;
        btn.classList.remove("copied");
      }, 1500);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () {
        fallbackCopy(text, done);
      });
    } else {
      fallbackCopy(text, done);
    }
  }

  function fallbackCopy(text, cb) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
    cb();
  }

  document.querySelectorAll(".copy-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var wrap = btn.closest(".code-wrap");
      if (!wrap) return;
      var codeEl = wrap.querySelector("pre");
      if (codeEl) copyText(codeEl.innerText, btn);
    });
  });

  /* ------------------------------------------------------------- */
  /* Module Accordions                                             */
  /* ------------------------------------------------------------- */
  document.querySelectorAll(".mod-head").forEach(function (head) {
    head.addEventListener("click", function () {
      var item = head.closest(".mod-item");
      if (item) item.classList.toggle("open");
    });
  });

  /* ------------------------------------------------------------- */
  /* Command Palette Search (Ctrl+K / /)                           */
  /* ------------------------------------------------------------- */
  var modal = document.getElementById("search-modal");
  var openSearchBtn = document.getElementById("open-search");
  var searchInput = document.getElementById("search-input");
  var searchResults = document.getElementById("search-results");

  var searchIndex = [];
  sections.forEach(function (sec) {
    var h = sec.querySelector("h2, h1");
    var p = sec.querySelector("p");
    searchIndex.push({
      id: sec.id,
      title: h ? h.textContent.trim() : sec.id,
      snippet: p ? p.textContent.trim().slice(0, 110) : "",
      keywords: sec.textContent.toLowerCase()
    });
  });
  document.querySelectorAll(".mod-item").forEach(function (mod) {
    var sec = mod.closest("section");
    var titleEl = mod.querySelector("strong");
    var ownerEl = mod.querySelector(".mod-owner");
    if (sec && titleEl) {
      searchIndex.push({
        id: sec.id,
        title: titleEl.textContent.trim() + " (" + (ownerEl ? ownerEl.textContent.trim() : "Module") + ")",
        snippet: mod.querySelector(".mod-body") ? mod.querySelector(".mod-body").textContent.trim().slice(0, 100) : "",
        keywords: mod.textContent.toLowerCase(),
        modEl: mod
      });
    }
  });

  function renderSearch(query) {
    if (!searchResults) return;
    var q = (query || "").trim().toLowerCase();
    var hits = searchIndex.filter(function (item) {
      return !q || item.title.toLowerCase().indexOf(q) !== -1 || item.keywords.indexOf(q) !== -1;
    }).slice(0, 8);

    searchResults.innerHTML = "";
    if (!hits.length) {
      var empty = document.createElement("div");
      empty.className = "search-item";
      empty.innerHTML = "<strong>No matching documentation sections</strong><span>Try searching for matching.py, quiz, lock_apart, or validation</span>";
      searchResults.appendChild(empty);
      return;
    }

    hits.forEach(function (item) {
      var row = document.createElement("a");
      row.className = "search-item";
      row.href = "#" + item.id;
      var t = document.createElement("strong");
      t.textContent = item.title;
      var s = document.createElement("span");
      s.textContent = item.snippet;
      row.appendChild(t);
      row.appendChild(s);
      row.addEventListener("click", function (e) {
        e.preventDefault();
        if (item.modEl) item.modEl.classList.add("open");
        closeSearch();
        var target = document.getElementById(item.id);
        if (target) {
          var top = target.getBoundingClientRect().top + window.scrollY - 82;
          window.scrollTo({ top: Math.max(0, top), behavior: "smooth" });
        }
      });
      searchResults.appendChild(row);
    });
  }

  function openSearch() {
    if (!modal) return;
    modal.classList.add("open");
    renderSearch("");
    if (searchInput) {
      searchInput.value = "";
      setTimeout(function () { searchInput.focus(); }, 20);
    }
  }

  function closeSearch() {
    if (modal) modal.classList.remove("open");
  }

  if (openSearchBtn) openSearchBtn.addEventListener("click", openSearch);
  if (modal) {
    modal.addEventListener("click", function (e) {
      if (e.target === modal) closeSearch();
    });
  }
  if (searchInput) {
    searchInput.addEventListener("input", function () {
      renderSearch(searchInput.value);
    });
  }

  /* ------------------------------------------------------------- */
  /* Custom Dropdown Menus (.cselect)                              */
  /* ------------------------------------------------------------- */
  function closeAllSelects(except) {
    document.querySelectorAll(".cselect.open").forEach(function (sel) {
      if (sel !== except) {
        sel.classList.remove("open");
        var btn = sel.querySelector(".cselect-btn");
        if (btn) btn.setAttribute("aria-expanded", "false");
      }
    });
  }

  document.querySelectorAll(".cselect").forEach(function (sel) {
    var btn = sel.querySelector(".cselect-btn");
    var labelEl = sel.querySelector(".cselect-label");
    var opts = sel.querySelectorAll(".cselect-opt");

    if (btn) {
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        var wasOpen = sel.classList.contains("open");
        closeAllSelects(sel);
        sel.classList.toggle("open", !wasOpen);
        btn.setAttribute("aria-expanded", String(!wasOpen));
      });
    }

    opts.forEach(function (opt) {
      opt.addEventListener("click", function (e) {
        e.stopPropagation();
        var val = opt.getAttribute("data-value");
        var text = opt.querySelector("span").textContent;
        sel.setAttribute("data-value", val);
        if (labelEl) labelEl.textContent = text;
        opts.forEach(function (o) { o.classList.toggle("selected", o === opt); });
        sel.classList.remove("open");
        if (btn) btn.setAttribute("aria-expanded", "false");
        sel.dispatchEvent(new CustomEvent("cselect:change", { bubbles: true, detail: { value: val } }));
      });
    });
  });

  document.addEventListener("click", function () {
    closeAllSelects(null);
  });

  document.addEventListener("keydown", function (e) {
    var tag = document.activeElement ? document.activeElement.tagName : "";
    var typing = tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT";
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openSearch();
    } else if (!typing && e.key === "/") {
      e.preventDefault();
      openSearch();
    } else if (e.key === "Escape") {
      closeSearch();
      closeAllSelects(null);
    }
  });

  /* ------------------------------------------------------------- */
  /* Interactive Team Compatibility Playground (matching.py logic) */
  /* ------------------------------------------------------------- */
  var pgRoot = document.getElementById("compat-playground");
  if (pgRoot) {
    var ESSENTIAL = ["Frontend Developer", "Backend Developer", "UI/UX Designer", "Presenter"];
    var selectedRoles = new Set(["Frontend Developer", "Backend Developer", "UI/UX Designer", "Presenter"]);

    function val(id) {
      var el = document.getElementById(id);
      return el ? parseFloat(el.value) : 0.7;
    }

    function selectVal(id) {
      var el = document.getElementById(id);
      return el ? (el.getAttribute("data-value") || "Hybrid") : "Hybrid";
    }

    function paintSlider(slider) {
      var min = parseFloat(slider.min || "0");
      var max = parseFloat(slider.max || "1");
      var cur = parseFloat(slider.value || "0.5");
      var pct = ((cur - min) / (max - min)) * 100;
      slider.style.setProperty("--pct", pct.toFixed(1) + "%");
    }

    function updatePlayground() {
      var traits = ["comm", "prob", "lead", "work", "coll"];
      var sumDiff = 0;
      traits.forEach(function (t) {
        var s1 = document.getElementById("m1-" + t);
        var s2 = document.getElementById("m2-" + t);
        if (s1) paintSlider(s1);
        if (s2) paintSlider(s2);
        var v1 = val("m1-" + t);
        var v2 = val("m2-" + t);
        var l1 = document.getElementById("m1-" + t + "-v");
        var l2 = document.getElementById("m2-" + t + "-v");
        if (l1) l1.textContent = v1.toFixed(2);
        if (l2) l2.textContent = v2.toFixed(2);
        sumDiff += Math.abs(v1 - v2);
      });

      var avgDiff = sumDiff / 5;
      var pairwise = 1.0 - avgDiff;

      var lead1 = val("m1-lead");
      var lead2 = val("m2-lead");
      var leaderClash = lead1 >= 0.8 && lead2 >= 0.8;
      if (leaderClash) pairwise -= 0.15;

      var pref1 = selectVal("m1-pref");
      var pref2 = selectVal("m2-pref");
      var prefMatch = pref1 === pref2;
      if (prefMatch) pairwise += 0.10;

      pairwise = Math.max(0.0, Math.min(1.0, pairwise));

      var exp1 = selectVal("m1-exp");
      var exp2 = selectVal("m2-exp");
      var covered = ESSENTIAL.filter(function (r) { return selectedRoles.has(r); });
      var gaps = ESSENTIAL.filter(function (r) { return !selectedRoles.has(r); });
      var coverageScore = covered.length / ESSENTIAL.length;
      var skillBalance = coverageScore + (exp1 !== exp2 ? 0.10 : 0.0);
      skillBalance = Math.max(0.0, Math.min(1.0, skillBalance));

      var composite = 0.60 * pairwise + 0.40 * skillBalance;

      document.getElementById("pg-pairwise").textContent = (pairwise * 100).toFixed(1) + "%";
      document.getElementById("pg-balance").textContent = (skillBalance * 100).toFixed(1) + "%";
      document.getElementById("pg-composite").textContent = (composite * 100).toFixed(1) + "%";
      document.getElementById("pg-gaps").textContent = gaps.length ? gaps.join(", ") : "None (100% Covered)";

      var noteParts = [];
      if (leaderClash) noteParts.push("Dual dominant leaders (>=0.80): -0.15 applied");
      if (prefMatch) noteParts.push("Shared work preference (" + pref1 + "): +0.10 applied");
      if (exp1 !== exp2) noteParts.push("Mixed experience levels: +0.10 skill balance bonus");
      document.getElementById("pg-notes").textContent = noteParts.length
        ? noteParts.join(" | ")
        : "No bonus or penalty modifiers triggered.";
    }

    pgRoot.querySelectorAll('input[type="range"]').forEach(function (ctrl) {
      ctrl.addEventListener("input", updatePlayground);
      ctrl.addEventListener("change", updatePlayground);
    });

    pgRoot.querySelectorAll(".cselect").forEach(function (sel) {
      sel.addEventListener("cselect:change", updatePlayground);
    });

    pgRoot.querySelectorAll(".role-pill").forEach(function (pill) {
      pill.addEventListener("click", function () {
        var role = pill.getAttribute("data-role");
        if (selectedRoles.has(role)) {
          selectedRoles.delete(role);
          pill.classList.remove("active");
        } else {
          selectedRoles.add(role);
          pill.classList.add("active");
        }
        updatePlayground();
      });
    });

    updatePlayground();
  }
})();
