/**
 * STWADD 站内搜索
 * 静态索引 + 客户端打分排序，无后端依赖。
 * 索引文件：/search-index/{lang}.json
 */
(function () {
  'use strict';

  var config = window.STWADD_SEARCH || {};
  var LANG = config.lang || 'en';
  var INDEX_URL = config.index || ('/search-index/' + LANG + '.json');
  var LIMIT = config.limit || 30;

  var STRINGS = {
    en: {
      placeholder: 'Search products, guides, MOQ, materials…',
      loading: 'Loading index…',
      empty: 'Type at least 2 characters to search.',
      none: 'No results for',
      count: 'results',
      error: 'Search index unavailable. Please try again.',
      suggest: 'Try: insulated tumbler, MOQ, 316 steel, custom logo bottle',
      readMore: 'Read page'
    },
    ru: {
      placeholder: 'Поиск: продукция, каталог, MOQ, материалы…',
      loading: 'Загрузка индекса…',
      empty: 'Введите не менее 2 символов для поиска.',
      none: 'Ничего не найдено по запросу',
      count: 'результатов',
      error: 'Индекс поиска недоступен. Попробуйте ещё раз.',
      suggest: 'Попробуйте: термокружка, MOQ, сталь 316, бутылка с логотипом',
      readMore: 'Открыть'
    },
    es: {
      placeholder: 'Buscar productos, guías, MOQ, materiales…',
      loading: 'Cargando índice…',
      empty: 'Escribe al menos 2 caracteres para buscar.',
      none: 'Sin resultados para',
      count: 'resultados',
      error: 'El índice de búsqueda no está disponible. Inténtalo de nuevo.',
      suggest: 'Prueba: vaso térmico, MOQ, acero 316, botella con logo',
      readMore: 'Ver página'
    },
    pt: {
      placeholder: 'Buscar produtos, guias, MOQ, materiais…',
      loading: 'Carregando índice…',
      empty: 'Digite ao menos 2 caracteres para buscar.',
      none: 'Nenhum resultado para',
      count: 'resultados',
      error: 'O índice de busca não está disponível. Tente novamente.',
      suggest: 'Tente: copo térmico, MOQ, aço 316, garrafa com logotipo',
      readMore: 'Ver página'
    },
    ar: {
      placeholder: 'ابحث عن المنتجات والأدلة والكميات…',
      loading: 'جارٍ تحميل الفهرس…',
      empty: 'اكتب حرفين على الأقل للبحث.',
      none: 'لا توجد نتائج لـ',
      count: 'نتيجة',
      error: 'فهرس البحث غير متاح. يرجى المحاولة مرة أخرى.',
      suggest: 'جرّب: كوب حراري، الحد الأدنى للطلب، فولاذ 316، زجاجة بشعار',
      readMore: 'افتح الصفحة'
    }
  };
  var T = STRINGS[LANG] || STRINGS.en;

  // pending 保存加载中的回调队列。
  // 注意：早期版本在 state.loading 为 true 时直接 return，会把后来的回调丢掉，
  // 导致用户在索引下载完成前输入关键词时那次搜索永远不执行（页面卡在 Loading index…）。
  var state = { items: null, loading: false, failed: false, retried: false, pending: [] };
  function $(sel) { return document.querySelector(sel); }

  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  /** 去掉品牌后缀，让标题更像用户会搜的词 */
  function stripBrand(t) {
    return String(t || '').replace(/\s*\|\s*STWADD\s*$/i, '').trim();
  }

  /**
   * 去重音：西/葡/法等语言用户常不输入重音符号（vaso termico vs vaso térmico）。
   * NFD 分解后去掉组合记号，再把剩余的组合字符还原。
   */
  function deaccent(s) {
    if (!s) return s;
    try {
      return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    } catch (e) {
      return s;
    }
  }

  /** 分词：英文按空格，中文/俄文/阿语按字符与空格混合 */
  function tokenize(q) {
    var s = deaccent(String(q || '').toLowerCase().trim());
    if (!s) return [];
    var out = [];
    // 拉丁词
    var latin = s.match(/[a-z0-9]+(?:['’\-][a-z0-9]+)*/g) || [];
    out = out.concat(latin);
    // 非拉丁文字（西里尔/阿拉伯/中文）逐段切
    var rest = s.replace(/[a-z0-9]+(?:['’\-][a-z0-9]+)*/g, ' ');
    var chunks = rest.match(/[\u0400-\u04ff]+|[\u0600-\u06ff]+|[\u4e00-\u9fff]+|[\u3040-\u30ff]+/g) || [];
    for (var i = 0; i < chunks.length; i++) {
      var c = chunks[i];
      if (/^[\u4e00-\u9fff]+$/.test(c) || /^[\u3040-\u30ff]+$/.test(c)) {
        // CJK：单字 + 二元组合
        for (var j = 0; j < c.length; j++) {
          out.push(c[j]);
          if (j + 1 < c.length) out.push(c.substr(j, 2));
        }
      } else {
        out.push(c);
        // 俄语/阿语是屈折语，词形多变（сталь/стали/стальную/сталью）。
        // 取前 3 字符做词干前缀，兼顾召回与误匹配。
        if (c.length > 3) out.push(c.slice(0, 3));
      }
    }
    return out.filter(function (t) { return t.length > 0; });
  }

  function flushPending(items) {
    var list = state.pending;
    state.pending = [];
    for (var i = 0; i < list.length; i++) {
      try { list[i](items); } catch (e) { /* 单个回调出错不影响其他 */ }
    }
  }

  /** 索引就绪后，若输入框里已有内容，补跑一次搜索 */
  function rerunTypedQuery() {
    var input = $('#stwadd-search-input');
    if (!input) return;
    var v = input.value || '';
    if (v.trim().length >= 2) search(v);
  }

  function load(cb) {
    if (typeof cb === 'function') state.pending.push(cb);
    if (state.items) { flushPending(state.items); return; }
    if (state.loading) { return; } // 已在下载，等 flushPending 统一回调
    // 彻底失败过，允许用户再次输入时重新拉取索引，而不是永久不可用
    state.failed = false;
    state.loading = true;
    fetch(INDEX_URL, { credentials: 'same-origin' })
      .then(function (r) {
        if (!r.ok) throw new Error('HTTP ' + r.status);
        return r.json();
      })
      .then(function (data) {
        state.items = (data && data.items) || [];
        state.loading = false;
        var wasRetry = state.retried;
        flushPending(state.items);
        // 重试成功时，把用户已经输入的关键词补跑一次，
        // 否则之前那次失败会在结果区留下一个空错误提示。
        if (wasRetry) rerunTypedQuery();
      })
      .catch(function () {
        state.loading = false;
        // 第一次失败：网络/CDN 抖动，先自动重试一次，期间保留待执行的回调
        if (!state.retried) {
          state.retried = true;
          setTimeout(function () { load(); }, 1200);
          return;
        }
        state.failed = true;
        flushPending(null);
      });
  }

  /** 打分：标题权重最高，其次描述、关键词、正文摘要 */
  function score(item, tokens, rawQuery) {
    var t = deaccent(stripBrand(item.t).toLowerCase());
    var d = deaccent((item.d || '').toLowerCase());
    var k = deaccent((item.k || '').toLowerCase());
    var x = deaccent((item.x || '').toLowerCase());
    var u = deaccent((item.u || '').toLowerCase());
    var s = 0;
    var matchedAll = true;

    for (var i = 0; i < tokens.length; i++) {
      var tk = tokens[i];
      if (tk.length < 1) continue;
      var hit = 0;
      if (t.indexOf(tk) !== -1) hit += 40;
      if (k.indexOf(tk) !== -1) hit += 22;
      if (d.indexOf(tk) !== -1) hit += 14;
      if (u.indexOf(tk) !== -1) hit += 8;
      if (x.indexOf(tk) !== -1) hit += 6;
      // 词干前缀命中（屈折语变格），给较低权重
      if (!hit && tk.length >= 3 && tk.length <= 4) {
        if (t.indexOf(tk) !== -1) hit += 18;
        else if (d.indexOf(tk) !== -1) hit += 8;
        else if (x.indexOf(tk) !== -1) hit += 4;
      }
      if (!hit) { matchedAll = false; }
      s += hit;
    }
    if (!matchedAll) return 0;

    // 完整短语命中额外加分
    var q = deaccent(String(rawQuery || '').toLowerCase().trim());
    if (q) {
      if (t.indexOf(q) !== -1) s += 120;
      if (k.indexOf(q) !== -1) s += 40;
      if (d.indexOf(q) !== -1) s += 30;
      if (u.indexOf(q) !== -1) s += 25;
    }
    // 短标题命中更精准
    if (t.length < 45) s += 8;
    // 越老的通用词略微降权，偏向具体页面
    s -= Math.min(12, Math.floor(u.length / 90));
    return s;
  }

  /**
   * 高亮命中词。
   * token 是去重音后的形式，原文可能带重音（termico → térmico），
   * 所以按「字符位置」匹配：先在原文上按去重音后的等价形式定位，
   * 再对原文片段做 HTML 转义，避免二次转义。
   */
  function highlight(text, tokens) {
    var raw = String(text == null ? '' : text);
    if (!tokens.length) return esc(raw);

    // 构造「去重音原文 → 原文位置」的映射
    var map = [];
    for (var i = 0; i < raw.length; i++) {
      map.push({ ch: raw[i], idx: i });
    }
    var folded = deaccent(raw.toLowerCase());

    // 收集需要高亮的字符区间
    var marks = new Array(raw.length).fill(false);
    var sorted = tokens.slice().sort(function (a, b) { return b.length - a.length; });
    sorted.forEach(function (tk) {
      if (!tk || tk.length < 2) return;
      var from = 0;
      while (true) {
        var p = folded.indexOf(tk, from);
        if (p < 0) break;
        for (var j = p; j < p + tk.length && j < marks.length; j++) marks[j] = true;
        from = p + tk.length;
      }
    });

    // 输出 HTML
    var out = '';
    var inMark = false;
    for (var k = 0; k < raw.length; k++) {
      var ch = raw[k];
      if (marks[k] && !inMark) { out += '<mark>'; inMark = true; }
      else if (!marks[k] && inMark) { out += '</mark>'; inMark = false; }
      out += esc(ch);
    }
    if (inMark) out += '</mark>';
    return out;
  }

  function render(items, tokens, query) {
    var box = $('#stwadd-search-results');
    if (!box) return;
    if (!items) {
      box.innerHTML = '<div class="s-empty">' + esc(T.loading) + '</div>';
      return;
    }
    if (!tokens.length) {
      box.innerHTML = '<div class="s-empty">' + esc(T.empty) + '</div>' +
        '<div class="s-suggest">' + esc(T.suggest) + '</div>';
      $('#stwadd-search-count').textContent = '';
      return;
    }
    if (!items.length) {
      box.innerHTML = '<div class="s-empty">' + esc(T.none) + ' “' + esc(query) + '”</div>' +
        '<div class="s-suggest">' + esc(T.suggest) + '</div>';
      $('#stwadd-search-count').textContent = '0';
      return;
    }
    var html = '';
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      var title = stripBrand(it.t) || it.t;
      html += '<article class="s-item">' +
        '<h3 class="s-title"><a href="' + esc(it.u) + '">' + highlight(title, tokens) + '</a></h3>' +
        (it.d ? '<p class="s-desc">' + highlight(it.d.slice(0, 200), tokens) + '</p>' : '') +
        '<a class="s-more" href="' + esc(it.u) + '">' + esc(T.readMore) + ' →</a>' +
        '</article>';
    }
    box.innerHTML = html;
    var c = $('#stwadd-search-count');
    if (c) c.textContent = items.length + ' ' + T.count;
  }

  function search(query) {
    var tokens = tokenize(query);
    if (tokens.length === 0 || query.trim().length < 2) {
      render(state.items || [], [], query);
      return;
    }
    if (!state.items) {
      render(null, tokens, query);
      load(function (items) {
        if (!items) {
          var box = $('#stwadd-search-results');
          if (box) box.innerHTML = '<div class="s-empty">' + esc(T.error) + '</div>';
          return;
        }
        run(items, tokens, query);
      });
      return;
    }
    run(state.items, tokens, query);
  }

  function run(items, tokens, query) {
    var scored = [];
    for (var i = 0; i < items.length; i++) {
      var s = score(items[i], tokens, query);
      if (s > 0) scored.push({ it: items[i], s: s });
    }
    scored.sort(function (a, b) { return b.s - a.s; });
    var top = scored.slice(0, LIMIT).map(function (o) { return o.it; });
    render(top, tokens, query);
  }

  function init() {
    var input = $('#stwadd-search-input');
    var form = $('#stwadd-search-form');
    if (!input) return;

    // 预热索引。同时支持 ?q= 与框架使用的 ?keyword=
    load(function (items) {
      var sp = new URLSearchParams(location.search);
      var pre = sp.get('q') || sp.get('keyword');
      if (pre) {
        input.value = pre;
        search(pre);
        return;
      }
      // 索引已就绪但用户还没输入：把静态占位文案换成正确的空状态提示
      if (items) render(items, [], input.value);
    });

    // 用户还没输入时也预取索引，避免首次输入的等待。
    // 用 requestIdleCallback 让它不抢首屏渲染。
    var prefetch = function () { load(function () {}); };
    if (typeof window.requestIdleCallback === 'function') {
      window.requestIdleCallback(prefetch, { timeout: 2500 });
    } else {
      setTimeout(prefetch, 800);
    }

    var timer = null;
    input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { search(input.value); }, 180);
    });
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        search(input.value);
      });
    }
    // 支持 ?q= / ?keyword= 直达
    var sp0 = new URLSearchParams(location.search);
    var q0 = sp0.get('q') || sp0.get('keyword');
    if (q0) { input.value = q0; }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
