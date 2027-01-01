/**
 * STWADD 全站搜索入口
 *
 * 做法：纯 JS 注入，不改动任何现有页面 HTML 结构。
 * - 自定义模板页（<nav class="nav">）：在导航右侧插入放大镜按钮
 * - 框架页（已有 unit-header-search）：不重复插入，但把跳转目标改为站内搜索
 * - 首页系（.header-main）：在语言切换旁插入按钮
 *
 * 跳转目标按当前页面语言推导：/search.html、/ru/search.html ...
 */
(function () {
  'use strict';

  var LANG_MAP = { en: '', ru: '/ru', es: '/es', pt: '/pt', ar: '/ar' };

  function detectLang() {
    // 优先看路径前缀
    var p = location.pathname;
    var m = p.match(/^\/(ru|es|pt|ar)\//);
    if (m) return m[1];
    // 否则看 html lang
    var el = document.documentElement;
    var l = (el.getAttribute('lang') || '').toLowerCase();
    if (l.indexOf('ru') === 0) return 'ru';
    if (l.indexOf('es') === 0) return 'es';
    if (l.indexOf('pt') === 0) return 'pt';
    if (l.indexOf('ar') === 0) return 'ar';
    return 'en';
  }

  var LANG = detectLang();
  var BASE = LANG_MAP[LANG] || '';
  var HREF = BASE + '/search.html';

  var TITLES = {
    en: 'Search', ru: 'Поиск', es: 'Buscar', pt: 'Buscar', ar: 'البحث'
  };
  var ARIA = TITLES[LANG] || TITLES.en;

  function addStyle() {
    if (document.getElementById('stwadd-search-entry-css')) return;
    var s = document.createElement('style');
    s.id = 'stwadd-search-entry-css';
    s.textContent = [
      '.stw-search-btn{display:inline-flex;align-items:center;justify-content:center;',
      'width:36px;height:36px;border-radius:8px;border:1px solid var(--line,#e6e8eb);',
      'background:#fff;color:var(--dark,#111418);cursor:pointer;text-decoration:none;',
      'flex:0 0 auto;transition:background .15s,border-color .15s;}',
      '.stw-search-btn:hover{background:#f6f7f9;border-color:var(--blue,#2f6fb0);}',
      '.stw-search-btn svg{width:17px;height:17px;display:block;}',
      '.stw-search-btn:focus-visible{outline:2px solid var(--blue,#2f6fb0);outline-offset:2px;}',
      '@media(max-width:880px){.stw-search-btn{width:34px;height:34px;}}'
    ].join('');
    document.head.appendChild(s);
  }

  var ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" ' +
    'stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle>' +
    '<line x1="20" y1="20" x2="16.5" y2="16.5"></line></svg>';

  function makeBtn() {
    var a = document.createElement('a');
    a.className = 'stw-search-btn';
    a.href = HREF;
    a.setAttribute('aria-label', ARIA);
    a.setAttribute('title', ARIA);
    a.innerHTML = ICON;
    return a;
  }

  function run() {
    addStyle();

    // 框架页：已有搜索框。
    // 框架的 toSearch 走 location.href = Server.getRinseHref('/search.html?keyword=...')，
    // getRinseHref 会按当前站点加语言前缀（/ru/search.html 等），
    // 而 search.html 同时支持 ?q= 和 ?keyword=，所以原生行为即可用，
    // 这里只做输入框本地化，不劫持跳转（劫持 location 在浏览器里不可靠）。
    var fwInput = document.querySelector('.unit-header-search__input');
    var fwModalInput = document.querySelector('.unit-header-search__modal-input');
    if (fwInput || fwModalInput) {
      [fwInput, fwModalInput].forEach(function (inp) {
        if (!inp) return;
        inp.setAttribute('placeholder', ARIA + '…');
        inp.setAttribute('aria-label', ARIA);
      });
    }

    // 自定义模板页：在 nav 后插入按钮
    var nav = document.querySelector('header .nav, .header-main .nav-links');
    if (nav && !nav.parentNode.querySelector('.stw-search-btn')) {
      var btn2 = makeBtn();
      var cta = nav.parentNode.querySelector('.cta, .lang-switch');
      if (cta && cta.parentNode === nav.parentNode) {
        nav.parentNode.insertBefore(btn2, cta);
      } else {
        nav.parentNode.appendChild(btn2);
      }
      return;
    }

    // 首页系：语言切换旁
    var ls = document.querySelector('.header-main .lang-switch');
    if (ls && !ls.parentNode.querySelector('.stw-search-btn')) {
      ls.parentNode.insertBefore(makeBtn(), ls);
      return;
    }

    // 无导航页（文章模板无 header/nav）：在 footer 里加一个搜索链接
    if (!document.querySelector('.stw-search-btn') && !document.querySelector('.stw-search-link')) {
      var ft = document.querySelector('footer');
      if (ft) {
        var a = document.createElement('a');
        a.className = 'stw-search-link';
        a.href = HREF;
        a.textContent = ARIA;
        a.style.cssText = 'display:inline-block;margin-top:10px;font-size:14px;' +
          'color:var(--blue,#2f6fb0);font-weight:600;text-decoration:none;';
        a.addEventListener('mouseenter', function () { this.style.textDecoration = 'underline'; });
        a.addEventListener('mouseleave', function () { this.style.textDecoration = 'none'; });
        ft.appendChild(document.createElement('br'));
        ft.appendChild(a);
      }
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', run);
  } else {
    run();
  }

  // 框架页的 header 可能在 DOM ready 之后才渲染，补一次
  setTimeout(run, 900);
})();
