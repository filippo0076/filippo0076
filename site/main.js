(function () {
  "use strict";

  // Toggle navigation drawer
  var menuBtn = document.getElementById("menu-toggle");
  var drawer = document.getElementById("nav-drawer");

  if (menuBtn && drawer) {
    menuBtn.addEventListener("click", function () {
      var willOpen = drawer.hidden;
      drawer.hidden = !willOpen;
      menuBtn.setAttribute("aria-expanded", willOpen ? "true" : "false");
    });

    drawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        drawer.hidden = true;
        menuBtn.setAttribute("aria-expanded", "false");
      });
    });

    document.addEventListener("keydown", function (ev) {
      if (ev.key === "Escape" && !drawer.hidden) {
        drawer.hidden = true;
        menuBtn.setAttribute("aria-expanded", "false");
        menuBtn.focus();
      }
    });
  }

  // Expand / collapse technical details on /0.1 - /0.4 rows
  document.querySelectorAll(".row-trigger").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var targetId = btn.getAttribute("aria-controls");
      var panel = targetId ? document.getElementById(targetId) : null;
      var sign = btn.querySelector(".expand-sign");
      if (!panel) return;

      var isOpen = !panel.hidden;
      panel.hidden = isOpen;
      btn.setAttribute("aria-expanded", isOpen ? "false" : "true");
      if (sign) {
        sign.textContent = isOpen ? "+" : "−";
      }
    });
  });
})();
