(function () {
  document.documentElement.classList.add("js");
  var t = document.querySelector(".menu-toggle"), n = document.querySelector(".nav");
  if (t) t.onclick = function () {
    n.classList.toggle("open");
    t.setAttribute("aria-expanded", n.classList.contains("open"));
  };
  document.querySelectorAll("[data-year]").forEach(function (e) { e.textContent = new Date().getFullYear(); });

  function mailAddr(el) {
    if (!el) return "";
    var u = el.getAttribute("data-u"), d = el.getAttribute("data-d");
    if (!u || !d) return "";
    return u + "@" + d;
  }
  document.querySelectorAll("a.mail-link[data-u][data-d]").forEach(function (a) {
    var addr = mailAddr(a);
    if (!addr) return;
    a.href = "mailto:" + addr;
    var slot = a.querySelector(".mail-slot");
    if (slot) slot.textContent = addr;
  });

  var f = document.querySelector("form.enquiry");
  if (f) {
    var map = {
      marble: "Marble & Stone Shop Drawings",
      stone: "Marble & Stone Shop Drawings",
      "shop-drawings": "Marble & Stone Shop Drawings",
      drafting: "Architectural Drafting",
      autocad: "Architectural Drafting",
      fitout: "Fit-Out & Joinery Drawings",
      "fit-out": "Fit-Out & Joinery Drawings",
      joinery: "Fit-Out & Joinery Drawings",
      "shop-drawing-approval": "3D Visualization",
      approval: "3D Visualization",
      "3d": "3D Visualization",
      rendering: "3D Visualization",
      visualization: "3D Visualization",
      design: "Other",
      estimation: "Estimation & BOQ",
      boq: "Estimation & BOQ",
      website: "Other",
      web: "Other",
      "رسومات الرخام والحجر التنفيذية": "رسومات الرخام والحجر التنفيذية",
      "الرسم المعماري التنفيذي": "الرسم المعماري التنفيذي",
      "التصميم المعماري": "التصميم المعماري",
      "حساب الكميات والتقدير": "حساب الكميات والتقدير",
      "تصميم ثلاثي الأبعاد / نمذجة": "تصميم ثلاثي الأبعاد / نمذجة",
      "تطوير وتصميم المواقع": "تطوير وتصميم المواقع"
    };
    var arMap = {
      marble: "رسومات الرخام والحجر التنفيذية",
      stone: "رسومات الرخام والحجر التنفيذية",
      "shop-drawings": "رسومات الرخام والحجر التنفيذية",
      drafting: "الرسم المعماري التنفيذي",
      autocad: "الرسم المعماري التنفيذي",
      "3d": "تصميم ثلاثي الأبعاد / نمذجة",
      rendering: "تصميم ثلاثي الأبعاد / نمذجة",
      approval: "تصميم ثلاثي الأبعاد / نمذجة",
      "shop-drawing-approval": "تصميم ثلاثي الأبعاد / نمذجة",
      design: "التصميم المعماري",
      estimation: "حساب الكميات والتقدير",
      website: "تطوير وتصميم المواقع",
      web: "تطوير وتصميم المواقع"
    };
    try {
      var q = new URLSearchParams(location.search).get("service");
      if (q) {
        var key = q.toLowerCase().trim(), sel = f.querySelector("[name=service]");
        var arabic = document.documentElement.lang.indexOf("ar") === 0;
        var label = (arabic ? arMap : map)[key];
        if (sel) {
          if (label) {
            for (var i = 0; i < sel.options.length; i++) {
              if (sel.options[i].text.replace(/&amp;/g, "&") === label || sel.options[i].value === label) {
                sel.selectedIndex = i;
                break;
              }
            }
          } else {
            for (var j = 0; j < sel.options.length; j++) {
              if (sel.options[j].text.toLowerCase().indexOf(key) !== -1) {
                sel.selectedIndex = j;
                break;
              }
            }
          }
        }
      }
    } catch (err) {}
    var cfg = window.D3DDD_CONFIG || {};
    var endpoint = String(cfg.ENQUIRY_ENDPOINT || "").trim();
    var direct = /^https:\/\//.test(endpoint);
    var AR = document.documentElement.lang.indexOf("ar") === 0;
    var MAX_FILES = 5, MAX_FILE = 10 * 1024 * 1024, MAX_TOTAL = 15 * 1024 * 1024;
    var OK_EXT = { pdf: 1, dwg: 1, jpg: 1, jpeg: 1, png: 1, webp: 1 };
    var startedAt = Date.now();
    var statusBox = f.querySelector(".form-status");
    var fileInput = f.querySelector("input[type=file]");
    var fileList = f.querySelector(".file-list");
    var submitBtn = f.querySelector("button[type=submit]");
    var TXT = AR ? {
      sending: "جارٍ الإرسال…",
      ok: "تم استلام استفسارك. سنرد عليك عبر البريد الإلكتروني.",
      err: "تعذّر الإرسال. حاول مرة أخرى، أو راسلنا مباشرة على ",
      fields: "يرجى تعبئة الحقول المطلوبة (*) بشكل صحيح.",
      tooMany: "يمكن إرفاق 5 ملفات كحد أقصى.",
      badType: "نوع ملف غير مدعوم: ",
      tooBig: "الملف أكبر من 10 ميغابايت: ",
      tooBigTotal: "حجم الملفات الإجمالي أكبر من 15 ميغابايت.",
      fast: "يرجى الانتظار لحظة ثم الإرسال مرة أخرى."
    } : {
      sending: "Sending…",
      ok: "Thank you. Your enquiry has been received. We will reply by email.",
      err: "The enquiry could not be sent. Please try again, or email us directly at ",
      fields: "Please fill in the required fields (*) correctly.",
      tooMany: "You can attach up to 5 files.",
      badType: "This file type is not accepted: ",
      tooBig: "This file is larger than 10 MB: ",
      tooBigTotal: "The files add up to more than 15 MB.",
      fast: "Please wait a moment, then send again."
    };
    f.querySelectorAll("[data-mode]").forEach(function (el) {
      el.hidden = el.getAttribute("data-mode") !== (direct ? "direct" : "mailto");
    });
    f.setAttribute("data-submit-mode", direct ? "direct" : "mailto");
    function showStatus(kind, msg, withMail) {
      if (!statusBox) return;
      statusBox.hidden = false;
      statusBox.className = "form-status " + kind;
      statusBox.textContent = msg;
      if (withMail) {
        var a = document.createElement("a");
        var addr = mailAddr(f);
        a.href = "mailto:" + addr;
        a.className = "mail-link";
        a.textContent = addr;
        statusBox.appendChild(a);
        statusBox.appendChild(document.createTextNode("."));
      }
      try { statusBox.focus({ preventScroll: false }); } catch (e2) {}
    }
    function ext(name) { var m = /\.([a-z0-9]+)$/i.exec(name || ""); return m ? m[1].toLowerCase() : ""; }
    function fileProblem(files) {
      if (files.length > MAX_FILES) return TXT.tooMany;
      var total = 0;
      for (var i = 0; i < files.length; i++) {
        if (!OK_EXT[ext(files[i].name)]) return TXT.badType + files[i].name;
        if (files[i].size > MAX_FILE) return TXT.tooBig + files[i].name;
        total += files[i].size;
      }
      if (total > MAX_TOTAL) return TXT.tooBigTotal;
      return "";
    }
    if (fileInput && fileList) {
      fileInput.addEventListener("change", function () {
        fileList.innerHTML = "";
        var files = fileInput.files || [];
        for (var i = 0; i < files.length; i++) {
          var li = document.createElement("li");
          li.textContent = files[i].name + " · " + (files[i].size / 1048576).toFixed(1) + " MB";
          fileList.appendChild(li);
        }
        var prob = fileProblem(files);
        if (prob) showStatus("err", prob); else if (statusBox && statusBox.classList.contains("err")) statusBox.hidden = true;
      });
    }
    function readFile(file) {
      return new Promise(function (resolve, reject) {
        var r = new FileReader();
        r.onload = function () { resolve({ name: file.name, type: file.type || "", size: file.size, data: String(r.result).split(",")[1] || "" }); };
        r.onerror = function () { reject(r.error); };
        r.readAsDataURL(file);
      });
    }
    var busy = false;
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      if (busy) return;
      var addr = mailAddr(f);
      var d = new FormData(f);
      if (d.get("company_website")) {
        // Honeypot filled: act as if sent, deliver nothing.
        if (direct) { showStatus("ok", TXT.ok); f.reset(); }
        return;
      }
      if (!f.checkValidity()) {
        showStatus("err", TXT.fields);
        if (f.reportValidity) f.reportValidity();
        return;
      }
      var svc = d.get("service") || "", emirate = d.get("location") || "";
      if (!direct) {
        if (!addr) return;
        var fields = [
          ["name", "Name", "الاسم"],
          ["company", "Company", "الشركة"],
          ["whatsapp", "WhatsApp", "واتساب"],
          ["email", "Email", "البريد"],
          ["service", "Service", "الخدمة"],
          ["location", "Location", "الموقع"]
        ];
        var lines = [];
        fields.forEach(function (row) {
          if (!f.elements[row[0]]) return;
          lines.push((AR ? row[2] : row[1]) + ": " + (d.get(row[0]) || ""));
        });
        lines.push("");
        lines.push((AR ? "التفاصيل" : "Details") + ":");
        lines.push(d.get("message") || "");
        track("enquiry_submit", { method: "email_app", service_type: svc, emirate: emirate });
        location.href = "mailto:" + addr + "?subject=" + encodeURIComponent((AR ? "استفسار من الموقع – " : "Website enquiry – ") + svc) + "&body=" + encodeURIComponent(lines.join("\n"));
        return;
      }
      var files = fileInput && fileInput.files ? fileInput.files : [];
      var prob = fileProblem(files);
      if (prob) { showStatus("err", prob); return; }
      var elapsed = Date.now() - startedAt;
      if (elapsed < 3000) { showStatus("err", TXT.fast); return; }
      busy = true;
      if (submitBtn) submitBtn.disabled = true;
      showStatus("pending", TXT.sending);
      var reads = [];
      for (var i = 0; i < files.length; i++) reads.push(readFile(files[i]));
      Promise.all(reads).then(function (attachments) {
        var payload = {
          name: d.get("name") || "", company: d.get("company") || "", email: d.get("email") || "",
          whatsapp: d.get("whatsapp") || "", service: svc, location: emirate, message: d.get("message") || "",
          lang: AR ? "ar" : "en", page: location.pathname, company_website: "", elapsed_ms: elapsed,
          files: attachments
        };
        // text/plain keeps this a CORS "simple request" (no preflight), which Apps Script web apps need.
        return fetch(endpoint, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(payload), redirect: "follow" });
      }).then(function (res) {
        return res.json().catch(function () { return { ok: false }; }).then(function (j) { return { http: res.ok, body: j || {} }; });
      }).then(function (r) {
        if (!r.http || !r.body.ok) throw new Error(r.body.error || "send_failed");
        track("enquiry_submit", { method: "form", service_type: svc, emirate: emirate, files: files.length });
        f.reset();
        if (fileList) fileList.innerHTML = "";
        startedAt = Date.now();
        showStatus("ok", TXT.ok);
      }).catch(function () {
        showStatus("err", TXT.err, true);
      }).then(function () {
        busy = false;
        if (submitBtn) submitBtn.disabled = false;
      });
    });
  }
  function pageService() {
    var p = location.pathname;
    var m = /\/services\/([^\/]+)\//.exec(p);
    if (m) return m[1];
    if (/marble/.test(p)) return "marble";
    if (/fitout/.test(p)) return "fitout";
    if (/website-design/.test(p)) return "website";
    return "";
  }
  function formContext() {
    var form = document.querySelector("form.enquiry");
    if (!form) return { service_type: pageService(), emirate: "" };
    return {
      service_type: (form.elements.service && form.elements.service.value) || pageService(),
      emirate: (form.elements.location && form.elements.location.value) || ""
    };
  }
  function track(name, params) {
    if (typeof window.gtag !== "function") return;
    var p = params || {};
    Object.keys(p).forEach(function (k) { if (p[k] === "" || p[k] == null) delete p[k]; });
    window.gtag("event", name, p);
  }
  window.D3DDD_track = track;
  document.addEventListener("click", function (ev) {
    if (typeof window.gtag !== "function" || !ev.target.closest) return;
    var el = ev.target.closest("a.mail-link, a.wa-contact, .wa-contact, a[href*='contact.html'], a[href*='contact/']");
    if (!el) return;
    var ctx = formContext();
    if (el.classList.contains("wa-contact")) { track("whatsapp_click", { service_type: ctx.service_type, emirate: ctx.emirate, link_location: location.pathname }); return; }
    var href = el.getAttribute("href") || "";
    if (el.classList.contains("mail-link") && href.indexOf("mailto:") === 0) { track("mailto_click", { service_type: ctx.service_type, emirate: ctx.emirate, link_location: location.pathname }); return; }
    if (el.closest(".nav") || el.closest("footer")) return;
    // Any in-page "quote" / enquiry button that leads to the contact form.
    var q = /[?&]service=([^&#]+)/.exec(href);
    track("quote_request", { service_type: q ? decodeURIComponent(q[1]) : pageService(), link_text: (el.textContent || "").trim().slice(0, 60), link_location: location.pathname });
  });
  document.querySelectorAll(".nav-drop").forEach(function (btn) {
    btn.addEventListener("click", function (ev) {
      ev.preventDefault();
      ev.stopPropagation();
      var group = btn.parentElement;
      var open = !group.classList.contains("open");
      document.querySelectorAll(".nav-group.open").forEach(function (other) {
        if (other === group) return;
        other.classList.remove("open");
        var otherBtn = other.querySelector(".nav-drop");
        if (otherBtn) otherBtn.setAttribute("aria-expanded", "false");
      });
      group.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  document.addEventListener("click", function () {
    document.querySelectorAll(".nav-group.open").forEach(function (group) {
      group.classList.remove("open");
      var btn = group.querySelector(".nav-drop");
      if (btn) btn.setAttribute("aria-expanded", "false");
    });
  });
  document.querySelectorAll("[data-cur]").forEach(function (sec) {
    function set(c) {
      sec.setAttribute("data-cur", c);
      sec.querySelectorAll("[data-set-cur]").forEach(function (b) {
        b.setAttribute("aria-pressed", b.dataset.setCur === c);
      });
    }
    set(sec.getAttribute("data-cur"));
    sec.querySelectorAll("[data-set-cur]").forEach(function (b) {
      b.onclick = function () { set(b.dataset.setCur); };
    });
  });
})();
