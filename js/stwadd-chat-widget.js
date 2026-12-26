/*!
 * STWADD AI Service Team — floating widget (iframe edition)
 * Embeds the WorkBuddy-hosted chat app on its own Origin so the cloud
 * backend's exact-Origin check passes. All chat / lead / AI / credit-cap
 * logic lives in the hosted app; this file only renders the button + frame.
 */
(function () {
  "use strict";
  var APP_URL = "https://stwadd-chat.app.workbuddy.host/?sharecode=KTPWQN42JH";
  var isZh = (document.documentElement.lang || "").toLowerCase().indexOf("zh") === 0;
  var CSS = [
    "#stwaddBubble{position:fixed;right:20px;bottom:20px;z-index:2147483000;width:58px;height:58px;border:0;border-radius:50%;background:#c41e3a;color:#fff;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center;transition:.15s}",
    "#stwaddBubble:hover{transform:scale(1.06)}",
    "#stwaddBubble svg{width:28px;height:28px;fill:#fff}",
    "#stwaddBubble .badge{position:absolute;top:-2px;right:-2px;background:#3ddc84;color:#06351a;font-size:10px;font-weight:700;border-radius:10px;padding:1px 5px;line-height:1.4;display:none}",
    "#stwaddPanel{position:fixed;right:20px;bottom:90px;z-index:2147483000;width:380px;max-width:calc(100vw - 32px);height:600px;max-height:calc(100vh - 110px);border-radius:14px;overflow:hidden;box-shadow:0 16px 48px rgba(0,0,0,.28);display:none;background:#fff}",
    "#stwaddPanel.open{display:block}",
    "#stwaddPanel iframe{width:100%;height:100%;border:0;display:block}",
    "@media (max-width:480px){#stwaddPanel{right:8px;left:8px;width:auto;bottom:84px}}"
  ].join("\n");
  var styleEl = document.createElement("style");
  styleEl.textContent = CSS;
  document.head.appendChild(styleEl);

  var bubble = document.createElement("button");
  bubble.id = "stwaddBubble";
  bubble.setAttribute("aria-label", isZh ? "与圣瓦达 AI 客服聊天" : "Chat with the STWADD AI service team");
  bubble.innerHTML = '<svg viewBox="0 0 24 24"><path d="M12 3C6.5 3 2 6.7 2 11c0 2.3 1.2 4.4 3.1 5.8L4 21l4.6-2.1c1 .3 2.1.4 3.4.4 5.5 0 10-3.7 10-8.3S17.5 3 12 3z"/></svg><span class="badge" id="stwaddBadge">AI</span>';
  document.body.appendChild(bubble);

  var panel = document.createElement("div");
  panel.id = "stwaddPanel";
  panel.innerHTML = '<iframe id="stwaddFrame" title="STWADD AI service" loading="lazy"></iframe>';
  document.body.appendChild(panel);

  var frame = document.getElementById("stwaddFrame");
  var started = false;
  function appUrl() {
    var u = APP_URL + "&p=" + encodeURIComponent(location.href);
    if (isZh) u += "&lang=zh";
    return u;
  }
  function openPanel() {
    panel.classList.add("open");
    document.getElementById("stwaddBadge").style.display = "none";
    if (!started) { started = true; frame.src = appUrl(); }
  }
  bubble.onclick = openPanel;
  window.addEventListener("message", function (e) {
    if (e && e.data && e.data.type === "stwadd-chat-close") panel.classList.remove("open");
  });
})();

/* =====================================================================
 * STWADD Newsletter Subscribe (site-wide)
 * Injects a compact subscribe box into the footer of every page that
 * loads this widget. Reuses the SAME Cloud SDK + stwadd_leads table as
 * the chat widget; newsletter rows are tagged product_interest =
 * "newsletter_subscribe" so they can be filtered/exported separately.
 * Offline / SDK failure -> falls back to a mailto link, never blocks.
 * ===================================================================== */
(function () {
  "use strict";
  var CLOUD = {
    endpoint: "https://stwadd-chat.app.workbuddy.host",
    oauthRelayBaseUrl: "https://www.workbuddy.cn/v2/as/genie-baas/oauth",
    publishableKey: "wbpk_J6ky3EWeJsnmORWHsXGmDY_PLHjgvRuyhmQKeU6NLyw3btiPQ40q3cy",
    sdkUrl: "https://cdn.jsdelivr.net/npm/@tencent-ai/workbuddy-cloud-sdk@dev/lib/index.global.js"
  };
  var STORE_KEY = "stwadd_newsletter_email_v1";
  var box = null, input = null, btn = null, note = null;
  var cloudInst = null, sdkTries = 0, sending = false;

  function isNewsletter() {
    // 这些页面本身是订阅/活动页，不再重复注入页脚订阅框
    var p = location.pathname.toLowerCase();
    return p.indexOf("subscribe") !== -1;
  }

  function root() {
    var c = document.querySelector("footer.footer, footer#contact, #contact, .site-footer, footer");
    if (c) return c;
    // 兜底：页面无 footer 时挂在 body 末尾
    return document.body;
  }

  function ensureSDK(cb) {
    if (window.WorkBuddyCloud) return cb(true);
    if (sdkTries++ > 40) return cb(false);
    setTimeout(function () { ensureSDK(cb); }, 200);
  }

  function makeCloud() {
    if (cloudInst) return cloudInst;
    try {
      cloudInst = window.WorkBuddyCloud.createWorkBuddyCloud(CLOUD);
    } catch (e) { cloudInst = null; }
    return cloudInst;
  }

  function setNote(msg, bad) {
    if (!note) return;
    note.textContent = msg;
    note.style.color = bad ? "#ffb4a8" : "#9fe0bd";
  }

  function submit() {
    if (sending) return;
    var email = (input.value || "").trim();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setNote("Please enter a valid email address.", true); input.focus(); return;
    }
    sending = true; btn.disabled = true;
    setNote("Subscribing…", false);

    ensureSDK(function (ok) {
      var done = function (success) {
        sending = false; btn.disabled = false;
        if (success) {
          try { localStorage.setItem(STORE_KEY, email); } catch (e) {}
          input.value = "";
          setNote("✓ You're subscribed. We'll email you when we publish new models.", false);
        } else {
          setNote("Could not save right now — please email bob@stwadd.com", true);
        }
      };
      if (!ok) return done(false);
      var cloud = makeCloud();
      if (!cloud) return done(false);
      try {
        var row = {
          session_id: "newsletter_" + Date.now() + "_" + Math.random().toString(36).slice(2, 7),
          name: "Newsletter Subscriber",
          email: email,
          product_interest: "newsletter_subscribe",
          message: "Newsletter subscribe from " + location.href,
          page_url: location.href,
          lang: (document.documentElement.lang || "en").slice(0, 8)
        };
        cloud.database.from("stwadd_leads").insert(row).then(
          function () { done(true); },
          function () { done(false); }
        );
      } catch (e) { done(false); }
    });
  }

  function build() {
    if (isNewsletter() || document.getElementById("stwaddSubscribeBox")) return;
    var host = root();
    box = document.createElement("div");
    box.id = "stwaddSubscribeBox";
    box.style.cssText = "max-width:420px;margin:26px auto 0;padding:18px 20px;border:1px solid rgba(255,255,255,.16);border-radius:12px;background:rgba(255,255,255,.05);text-align:center;color:#fff;font-family:inherit";
    box.innerHTML =
      '<div style="font-size:15px;font-weight:800;margin-bottom:4px">Get new arrivals &amp; catalogue updates</div>' +
      '<div style="font-size:12px;opacity:.7;margin-bottom:12px">Subscribe once — we email you when new products or catalogues are published.</div>' +
      '<div style="display:flex;gap:8px;flex-wrap:wrap">' +
        '<input id="stwaddSubEmail" type="email" placeholder="Your work email" aria-label="Email address" style="flex:1;min-width:180px;padding:10px 12px;border-radius:8px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.08);color:#fff;font-size:14px">' +
        '<button id="stwaddSubBtn" type="button" style="padding:10px 18px;border:none;border-radius:8px;background:#c9a227;color:#1a1a1a;font-weight:800;font-size:14px;cursor:pointer">Subscribe</button>' +
      '</div>' +
      '<div id="stwaddSubNote" style="font-size:12px;margin-top:9px;min-height:16px;opacity:.9"></div>';
    host.appendChild(box);
    input = document.getElementById("stwaddSubEmail");
    btn = document.getElementById("stwaddSubBtn");
    note = document.getElementById("stwaddSubNote");
    btn.onclick = submit;
    input.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); submit(); } });

    // 已订阅过的浏览器显示状态，不阻止重新订阅（换邮箱）
    try {
      var saved = localStorage.getItem(STORE_KEY);
      if (saved) { input.value = saved; setNote("You subscribed before — enter a new email to add another.", false); }
    } catch (e) {}
  }

  function boot() {
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build);
    else build();
  }
  boot();
})();
