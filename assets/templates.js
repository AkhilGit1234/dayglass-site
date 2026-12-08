/* Dayglass template pages: let the user type a studio name that appears in the
   printed form header. Stays in the browser only (localStorage, best-effort).
   No network, no tracking, no cookies. */
(function () {
  "use strict";
  var KEY = "dg_studio_name";
  var input = document.getElementById("studio");
  var outs = document.querySelectorAll("[data-studio-out]");
  var blanks = document.querySelectorAll("[data-studio-blank]");

  function apply(value) {
    var v = (value || "").trim();
    for (var i = 0; i < outs.length; i++) {
      outs[i].textContent = v;
      outs[i].style.display = v ? "" : "none";
    }
    for (var j = 0; j < blanks.length; j++) {
      blanks[j].style.display = v ? "none" : "";
    }
  }

  var saved = "";
  try { saved = localStorage.getItem(KEY) || ""; } catch (e) {}
  if (input) input.value = saved;
  apply(saved);

  if (input) {
    input.addEventListener("input", function () {
      apply(input.value);
      try { localStorage.setItem(KEY, input.value); } catch (e) {}
    });
  }
})();
