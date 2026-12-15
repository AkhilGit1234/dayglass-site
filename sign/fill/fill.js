/* Dayglass Sign: fill in a form ahead of an appointment.
   The form arrives inside the link (after "#", never sent to any server). The answers leave inside a new link,
   shown as a QR code for the studio to scan or shared by the client. Nothing is stored or sent by this page. */
(function () {
  "use strict";
  var ANSWERS_PAGE = "https://dayglassapps.com/sign/answers/#";
  var app = document.getElementById("app");

  function el(tag, attrs, text) {
    var node = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { node.setAttribute(k, attrs[k]); });
    if (text != null) node.textContent = text;
    return node;
  }

  function fromBase64url(s) {
    s = s.replace(/-/g, "+").replace(/_/g, "/");
    while (s.length % 4) s += "=";
    var bin = atob(s), bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    return bytes;
  }
  function toBase64url(bytes) {
    var bin = "";
    for (var i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
    return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function pipe(bytes, stream) {
    return new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer().then(function (b) { return new Uint8Array(b); });
  }
  function unpack(fragment) {
    return pipe(fromBase64url(fragment), new DecompressionStream("deflate-raw"))
      .then(function (bytes) { return JSON.parse(new TextDecoder().decode(bytes)); });
  }
  function pack(object) {
    return pipe(new TextEncoder().encode(JSON.stringify(object)), new CompressionStream("deflate-raw")).then(toBase64url);
  }

  function fail(message) {
    app.textContent = "";
    app.appendChild(el("h1", {}, "This link doesn’t work"));
    app.appendChild(el("p", {}, message));
  }

  var KINDS = { name: "text", text: "text", email: "email", phone: "tel" };

  function renderForm(form) {
    document.title = form.title + " – Dayglass Sign";
    app.textContent = "";
    if (form.studio) app.appendChild(el("p", { class: "studio" }, form.studio));
    app.appendChild(el("h1", {}, form.title));
    app.appendChild(el("p", { class: "muted" }, "Fill this in before your appointment. You’ll read the consent and sign at the studio."));

    var formEl = el("form", { novalidate: "" });
    var inputs = [];
    form.sections.forEach(function (section) {
      var sec = el("section");
      sec.appendChild(el("h2", {}, section.title));
      if (section.body) sec.appendChild(el("p", { class: "body" }, section.body));
      section.fields.forEach(function (field) {
        var wrap, get, input;
        var label = field.label + (field.req ? "" : " (optional)");
        if (field.kind === "yesno") {
          wrap = el("fieldset");
          wrap.appendChild(el("legend", {}, label));
          var choices = el("div", { class: "choices" });
          ["Yes", "No"].forEach(function (choice) {
            var l = el("label"), r = el("input", { type: "radio", name: field.id, value: choice });
            l.appendChild(r); l.appendChild(document.createTextNode(choice));
            choices.appendChild(l);
          });
          wrap.appendChild(choices);
          var detail = null;
          if (field.detail) {
            var dl = el("label", { class: "field", hidden: "" }, field.detail);
            detail = el("textarea", { name: field.id + "_detail" });
            dl.appendChild(detail);
            wrap.appendChild(dl);
            choices.addEventListener("change", function () {
              var checked = formEl.querySelector('input[name="' + field.id + '"]:checked');
              dl.hidden = !checked || checked.value !== "Yes";
            });
          }
          get = function () {
            var checked = formEl.querySelector('input[name="' + field.id + '"]:checked');
            if (!checked) return null;
            var yes = checked.value === "Yes";
            return { y: yes, d: yes && detail ? detail.value.trim() : "" };
          };
          inputs.push({ field: field, wrap: wrap, get: get, check: function (v) {
            if (!v) return field.req ? "Choose yes or no." : null;
            if (v.y && field.detail && !v.d) return "Please add the details.";
            return null;
          } });
        } else {
          wrap = el("label", { class: "field" }, label);
          if (field.hint) wrap.appendChild(el("small", {}, field.hint));
          if (field.kind === "long") input = el("textarea", { name: field.id });
          else if (field.kind === "dob") input = el("input", { type: "date", name: field.id, max: new Date().toISOString().slice(0, 10) });
          else input = el("input", { type: KINDS[field.kind] || "text", name: field.id });
          if (field.kind === "name") input.setAttribute("autocomplete", "name");
          if (field.kind === "email") input.setAttribute("autocomplete", "email");
          if (field.kind === "phone") input.setAttribute("autocomplete", "tel");
          if (field.kind === "dob") input.setAttribute("autocomplete", "bday");
          wrap.appendChild(input);
          get = (function (i) { return function () { var v = i.value.trim(); return v ? { s: v } : null; }; })(input);
          inputs.push({ field: field, wrap: wrap, get: get, check: function (v) {
            if (!v) return field.req ? "Required." : null;
            if (field.kind === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v.s)) return "Check the email address.";
            return null;
          } });
        }
        sec.appendChild(wrap);
      });
      formEl.appendChild(sec);
    });

    var actions = el("div", { class: "actions" });
    actions.appendChild(el("button", { type: "submit", class: "btn primary" }, "Done – show my code"));
    formEl.appendChild(actions);
    app.appendChild(formEl);

    formEl.addEventListener("submit", function (event) {
      event.preventDefault();
      var answers = {}, firstBad = null;
      inputs.forEach(function (item) {
        var old = item.wrap.querySelector(".error");
        if (old) old.remove();
        item.wrap.classList.remove("invalid");
        var value = item.get(), problem = item.check(value);
        if (problem) {
          item.wrap.classList.add("invalid");
          item.wrap.appendChild(el("div", { class: "error" }, problem));
          firstBad = firstBad || item.wrap;
        } else if (value) {
          answers[item.field.id] = value;
        }
      });
      if (firstBad) { firstBad.scrollIntoView({ behavior: "smooth", block: "center" }); return; }
      pack({ v: 1, id: form.id, ver: form.ver, a: answers }).then(function (fragment) {
        showCode(form, ANSWERS_PAGE + fragment, formEl);
      });
    });
  }

  function showCode(form, link, formEl) {
    var done = el("div");
    Array.prototype.forEach.call(app.children, function (child) { child.hidden = true; });
    app.appendChild(done);
    window.scrollTo(0, 0);
    var add = function (node) { done.appendChild(node); return node; };
    if (form.studio) add(el("p", { class: "studio" }, form.studio));
    add(el("h1", {}, "All done"));
    add(el("p", {}, "At the studio, show this code so staff can scan it with the iPad. Or send it to the studio now."));
    var qr = el("div", { class: "qr" });
    try { qr.innerHTML = window.DayglassQR.svg(link); } catch (e) { qr = el("p", { class: "muted" }, "Your answers are too long for a code. Send them as a link instead."); }
    add(qr);
    var actions = el("div", { class: "actions" });
    var send = el("button", { type: "button", class: "btn primary" }, navigator.share ? "Send to the studio" : "Copy link for the studio");
    send.addEventListener("click", function () {
      if (navigator.share) {
        navigator.share({ title: form.title, text: "My answers for " + form.title, url: link }).catch(function () {});
      } else if (navigator.clipboard) {
        navigator.clipboard.writeText(link).then(function () { send.textContent = "Copied"; });
      }
    });
    actions.appendChild(send);
    var back = el("button", { type: "button", class: "btn secondary" }, "Change my answers");
    back.addEventListener("click", function () {
      done.remove();
      Array.prototype.forEach.call(app.children, function (child) { child.hidden = false; });
    });
    actions.appendChild(back);
    add(actions);
    add(el("p", { class: "muted" }, "The code and link contain your answers, including health questions. Only give them to your studio."));
  }

  var fragment = location.hash.slice(1);
  if (!fragment) { fail("Ask your studio to send the form link again."); return; }
  if (!window.DecompressionStream) { fail("Your browser is too old for this form. You can fill it in at the studio instead."); return; }
  unpack(fragment).then(function (form) {
    if (!form || form.v !== 1 || !Array.isArray(form.sections)) throw new Error("bad form");
    renderForm(form);
  }).catch(function () { fail("The link looks incomplete. Ask your studio to send it again."); });
})();
