import sys,re; D=sys.argv[1]; OUT=sys.argv[2]
css=open(D+'/style.css',encoding='utf-8').read()
css+='''.prompt { position:relative; white-space:pre-wrap; background:var(--card); border:1px dashed var(--accent); border-radius:10px; padding:12px 92px 12px 14px; margin:0 0 10px; font-size:15px; line-height:1.6; }
.copy { position:absolute; top:10px; right:10px; font:inherit; font-size:13px; font-weight:700; padding:5px 12px; border-radius:999px; border:none; background:var(--accent); color:#fff; cursor:pointer; }
.copy.ok { background:var(--ok); }
.copy.demo { position:static; display:inline-block; padding:1px 8px; font-size:12px; cursor:default; }
code { font-size:13px; background:var(--line); padding:1px 5px; border-radius:4px; overflow-wrap:anywhere; user-select:all; -webkit-user-select:all; }
.warn { background:#fdf0d5; color:#5a4210; border:1px solid #e9c46a; border-radius:10px; padding:12px 14px; font-size:15px; margin:16px 0; }
.warn a { color:#8a5a00; font-weight:600; }
@media (prefers-color-scheme: dark) { .warn { background:#3d3218; color:#f3e2b3; border-color:#7a6224; } .warn a { color:#f3c766; } }
.tip { background:var(--accent-soft); border-radius:10px; padding:10px 14px; font-size:15px; margin:16px 0 0; }
ul.plain { display:block; list-style:disc; padding-left:22px; margin:0 0 12px; }
ul.plain li { background:none; border:none; padding:3px 0; }
ol.rules { padding-left:22px; margin:0 0 20px; display:grid; gap:10px; }
ol.rules li { padding-right:14px; }
li > span a { color:var(--accent); }
.goals { display:grid; grid-template-columns:repeat(auto-fill, minmax(200px, 1fr)); gap:10px; margin:0 0 12px; }
.goal { font:inherit; font-size:16px; font-weight:700; text-align:left; display:flex; align-items:center; gap:10px; padding:14px 16px; border-radius:12px; border:2px solid var(--line); background:var(--card); color:var(--ink); cursor:pointer; transition:border-color .15s, transform .15s; }
.goal:hover { border-color:var(--accent); transform:translateY(-2px); }
.goal[aria-pressed="true"] { border-color:var(--accent); background:var(--accent-soft); }
.gi { font-size:26px; }
.route { background:var(--card); border:1px solid var(--accent); border-radius:12px; padding:14px 18px; margin:0 0 20px; }
.route ol { margin:8px 0 0; padding-left:22px; display:grid; gap:6px; }
.route li { background:none; border:none; padding:0; }
.route a { font-weight:700; text-decoration:none; }
.pr { background:#e9c46a !important; color:#3d2e00 !important; font-weight:700 !important; }
#pr-note { max-width:920px; margin:0 auto; padding:4px 16px 0; font-size:12px; color:var(--sub); }
.cta { background:var(--accent-soft); border-radius:12px; padding:16px; margin:20px 0 0; }
.cta-btn { display:inline-block; margin-top:10px; background:var(--accent); color:#fff !important; font-weight:700; text-decoration:none; padding:8px 18px; border-radius:999px; }
footer a { color:var(--sub); }
.pt { display:block; font-size:14px; color:var(--accent); margin-bottom:4px; }
:root { --accent:#a84d2c; }
@media (prefers-color-scheme: dark) { :root { --accent:#e08a63; } .copy, .cta-btn, .tab[aria-current="page"] .n, .ph .n, .card b { color:#1f1e1d !important; } }
.sr { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
.unofficial { font-size:11px; color:var(--sub); font-weight:400; margin-left:6px; white-space:nowrap; }
.pr-line { display:block; font-size:12px; color:var(--sub); margin-top:2px; }
#pr-note { font-size:13px !important; }
.signup { white-space:nowrap; font-weight:700; }
'''
js=open(D+'/app-en.js',encoding='utf-8').read()
def rep(a,b):
    global js
    assert js.count(a)==1, a[:70]
    js=js.replace(a,b)
rep("var KEY = 'cce-done-v1';","var KEY = 'aih-done-v1';\n  var SITE = window.SITE || {};")
rep("' (saving failed on this device, so ticks may disappear)'","'（保存に失敗したため、閉じると消える場合があります）'")
rep("' (this browser can\\'t save it, so ticks disappear when you close the page)'","'（このブラウザでは保存できないため、閉じると消えます）'")
rep("""  document.documentElement.classList.add('js');""","""  document.documentElement.classList.add('js');

  // Affiliate links: only switch (and label "PR") when an ID/URL is configured
  var affs = SITE.affiliates || {}, anyPR = false;
  document.querySelectorAll('a[data-aff]').forEach(function (a) {
    var url = affs[a.dataset.aff];
    if (!url) return;
    a.href = url; a.rel = 'sponsored noopener'; anyPR = true;
    var t = document.createElement('span'); t.className = 'tag pr'; t.textContent = 'PR';
    a.insertAdjacentElement('afterend', t);
  });
  if (anyPR) document.getElementById('pr-note').hidden = false;
  // Optional calls to action and operator details
  ['consult', 'product'].forEach(function (k) {
    if (!SITE[k]) return;
    document.querySelectorAll('.if-' + k).forEach(function (el) { el.hidden = false; });
    document.querySelectorAll('[data-link="' + k + '"]').forEach(function (a) { a.href = SITE[k]; a.target = '_blank'; a.rel = 'noopener'; });
  });
  var monetized = anyPR || !!SITE.consult || !!SITE.product;
  document.querySelectorAll('.if-free').forEach(function (el) { el.hidden = monetized; });
  document.querySelectorAll('.if-monetized').forEach(function (el) { el.hidden = !monetized; });
  if (SITE.operator) document.querySelectorAll('.op-name').forEach(function (el) { el.textContent = SITE.operator; });
  if (SITE.contact) document.querySelectorAll('.op-contact').forEach(function (el) {
    var a = document.createElement('a'); a.href = SITE.contact; a.textContent = 'お問い合わせ'; a.rel = 'noopener';
    el.textContent = '（'; el.appendChild(a); el.appendChild(document.createTextNode('）'));
  });""")
rep("""  var order = panels.map(function (p) { return p.dataset.panel; });""","""  var order = panels.map(function (p) { return p.dataset.panel; });
  var seq = panels.filter(function (p) { return !p.dataset.extra; }).map(function (p) { return p.dataset.panel; });""")
rep("on ? 'Mark as not done' : 'Mark as done'","on ? '見た印を外す' : '見た印をつける'")
rep("(c[0] === c[1] ? '✓ Done' : c[0] + ' of ' + c[1] + ' done')","(c[0] === c[1] ? '✓ 完了' : c[0] + ' / ' + c[1] + ' 件')")
rep("'Progress ' + fin + ' / ' + total + ' (' + pct + '%)'","'進み具合 ' + fin + ' / ' + total + '（' + pct + '%）'")
rep("b.type = 'button'; b.className = 'copy'; b.textContent = 'Copy';","b.type = 'button'; b.className = 'copy'; b.textContent = 'コピー';")
rep("b.setAttribute('aria-label', 'Copy this instruction');","b.setAttribute('aria-label', 'この文をコピー');")
rep("function ok() { b.textContent = 'Copied ✓'; b.classList.add('ok'); setTimeout(function () { b.textContent = 'Copy'; b.classList.remove('ok'); }, 1800); }","function ok() { b.textContent = 'コピーしました ✓'; b.classList.add('ok'); setTimeout(function () { b.textContent = 'コピー'; b.classList.remove('ok'); }, 1800); }")
rep("b.textContent = 'Selected — now copy';","b.textContent = '選択しました。コピーしてください';")
rep("'Text selected. Use Copy from your device menu, or Command+C / Ctrl+C'","'文を選択しました。メニューの「コピー」か Command+C / Ctrl+C でコピーできます'")
rep("""  panels.forEach(function (p, i) {
    var nav = p.querySelector('.pager');
    if (!nav) return;
    var prev = order[i - 1], next = order[i + 1];""","""  panels.forEach(function (p) {
    var nav = p.querySelector('.pager');
    if (!nav) return;
    var i = seq.indexOf(p.dataset.panel);
    if (i < 0) { nav.insertAdjacentHTML('beforeend', '<a class="prev" href="#home"><small>← もどる</small>はじめに</a>'); return; }
    var prev = seq[i - 1], next = seq[i + 1];""")
rep("<small>← Back</small>","<small>← 前へ</small>")
rep("<small>Next →</small>","<small>次へ →</small>")
rep("""    var i = order.indexOf(current), to = null;
    if (e.key === 'ArrowRight' && i < order.length - 1) to = order[i + 1];
    if (e.key === 'ArrowLeft' && i > 0) to = order[i - 1];""","""    var i = seq.indexOf(current), to = null;
    if (i < 0) return;
    if (e.key === 'ArrowRight' && i < seq.length - 1) to = seq[i + 1];
    if (e.key === 'ArrowLeft' && i > 0) to = seq[i - 1];""")
rep("""  render();
  route();
})();""","""  // Goal chooser on the start page
  var ROUTES = {
    photo: ['start', 'photo', 'site', 'safe'],
    video: ['start', 'photo', 'video', 'safe'],
    site: ['start', 'photo', 'site', 'safe'],
    agent: ['start', 'work', 'agent', 'safe']
  };
  var GKEY = 'aih-goal';
  function pickGoal(g, scroll) {
    var steps = ROUTES[g]; if (!steps) return;
    document.querySelectorAll('.goal').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.goal === g ? 'true' : 'false'); });
    var box = document.getElementById('route');
    box.innerHTML = '<b>あなたのおすすめルート</b><ol>' + steps.map(function (k) {
      return '<li><a href="#' + k + '">' + names[k] + '</a></li>';
    }).join('') + '</ol>';
    box.hidden = false;
    if (scroll) box.scrollIntoView({ block: 'nearest' });
    if (canSave) { try { localStorage.setItem(GKEY, g); } catch (e) {} }
  }
  document.querySelectorAll('.goal').forEach(function (b) {
    b.setAttribute('aria-pressed', 'false');
    b.addEventListener('click', function () { pickGoal(b.dataset.goal, true); });
  });
  if (canSave) { try { var g0 = localStorage.getItem(GKEY); if (g0) pickGoal(g0, false); } catch (e) {} }

  render();
  route();
})();""")

# --- review fixes (JS) ---
rep("""    var t = document.createElement('span'); t.className = 'tag pr'; t.textContent = 'PR';
    a.insertAdjacentElement('afterend', t);""","""    var t = document.createElement('span'); t.className = 'pr-line';
    t.innerHTML = '<span class="tag pr">PR</span> 広告：このリンクから申し込むと、運営者に報酬が入る場合があります。';
    a.insertAdjacentElement('afterend', t);""")
rep("""function ok() { b.textContent = 'コピーしました ✓';""","""function ok() { say('コピーしました'); b.textContent = 'コピーしました ✓';""")
rep("""  document.documentElement.classList.add('js');""","""  document.documentElement.classList.add('js');
  function say(msg) { var s = document.getElementById('sr-status'); if (s) { s.textContent = ''; setTimeout(function () { s.textContent = msg; }, 30); } }""")
# focus heading when switching panels
rep("""    if (target) { target.scrollIntoView(); }
    else if (current !== null && current !== key) { window.scrollTo(0, 0); }""","""    if (target) { target.scrollIntoView(); }
    else if (current !== null && current !== key) {
      window.scrollTo(0, 0);
      var head = document.querySelector('.panel.active h1, .panel.active .hero');
      if (head) { if (!head.hasAttribute('tabindex')) head.setAttribute('tabindex', '-1'); try { head.focus({ preventScroll: true }); } catch (e) { head.focus(); } }
    }""")
# 8 search: include safety text, notes, plain lists
rep("""  var searchables = items.concat(Array.prototype.slice.call(document.querySelectorAll('.prompt')));""","""  var searchables = items.concat(Array.prototype.slice.call(document.querySelectorAll('.prompt, .panel ol.rules > li, .panel ul.plain > li, .panel .warn, .panel p.note, .panel p.tip')));""")
rep("""    document.querySelectorAll('.prompt').forEach(function (p) { if (term && !p.classList.contains('hide')) any = true; });
    document.querySelectorAll('.panel ul:not(.plain)').forEach(function (list) {
      var vis = !term || list.querySelector(':scope > li:not(.hide)');
      list.classList.toggle('hide', !vis);
      if (term && vis) any = true;
      // hide the heading/note right before an emptied list
      var prev = list.previousElementSibling;
      while (prev && (prev.tagName === 'P' || prev.tagName === 'H3')) {
        prev.classList.toggle('hide', !vis);
        if (prev.tagName === 'H3') break;
        prev = prev.previousElementSibling;
      }
    });""","""    searchables.forEach(function (el) { if (term && !el.classList.contains('hide') && !el.closest('[data-panel="home"]')) any = true; });
    document.querySelectorAll('.panel ul, .panel ol.rules').forEach(function (list) {
      var vis = !term || list.querySelector(':scope > li:not(.hide)');
      list.classList.toggle('hide', !vis);
    });""")
rep("""      p.classList.toggle('hide', !!term && !p.querySelector('ul:not(.plain) > li:not(.hide), .prompt:not(.hide)'));""","""      p.classList.toggle('hide', !!term && !p.querySelector('[data-text]:not(.hide)'));""")
rep("""      var content = group.filter(function (g) { return g.classList.contains('prompt') || g.tagName === 'UL' || g.tagName === 'OL'; });
      var vis = !term || !content.length || content.some(function (g) { return !g.classList.contains('hide'); });
      h.classList.toggle('hide', !vis);
      group.forEach(function (g) { if (/^(P|DIV)$/.test(g.tagName) && !g.classList.contains('prompt')) g.classList.toggle('hide', !vis); });""","""      var vis = !term || group.some(function (g) { return !g.classList.contains('hide') && (g.dataset.text || g.querySelector('[data-text]:not(.hide)')); });
      h.classList.toggle('hide', !vis);""")
rep("""    document.querySelectorAll('.panel ol.rules').forEach(function (o) { o.classList.toggle('hide', !!term); });
""","")
rep("""    document.getElementById('noresult').hidden = !term || any;""","""    document.getElementById('noresult').hidden = !term || any;
    if (term) say(any ? '検索結果を表示しています' : '見つかりませんでした');""")
# 12 photo route shouldn't force site
rep("""    photo: ['start', 'photo', 'site', 'safe'],""","""    photo: ['start', 'photo', 'safe'],""")

rep("""    var text = box.textContent.trim();""","""    var body = box.querySelector('.pbody') || box;
    var text = body.textContent.trim();""")
rep("""    box.dataset.text = text.toLowerCase();""","""    box.dataset.text = box.textContent.trim().toLowerCase();""")
rep("""var r = document.createRange(); r.selectNodeContents(box.firstChild);""","""var r = document.createRange(); r.selectNodeContents(box.querySelector('.pbody') || box.firstChild);""")
rep("""    agent: ['start', 'work', 'agent', 'safe']""","""    agent: ['start', 'work', 'agent', 'prompts', 'safe']""")

rep("""function ok() { say('コピーしました'); b.textContent = 'コピーしました ✓';""","""function reset() { b.textContent = 'コピー'; b.classList.remove('ok'); b.setAttribute('aria-label', 'この文をコピー'); }
      function ok() { say('コピーしました'); b.setAttribute('aria-label', 'この文をコピー'); b.textContent = 'コピーしました ✓';""")
rep("""setTimeout(function () { b.textContent = 'コピー'; b.classList.remove('ok'); }, 1800); }""","""setTimeout(reset, 1800); }""")
rep("""        b.setAttribute('aria-label', '文を選択しました。メニューの「コピー」か Command+C / Ctrl+C でコピーできます');""","""        b.setAttribute('aria-label', '文を選択しました。メニューの「コピー」か Command+C / Ctrl+C でコピーできます');
        say('文を選択しました。メニューからコピーしてください');
        setTimeout(reset, 6000);""")
body=open(D+'/gen-body.html',encoding='utf-8').read()
steps=[('home','はじめに','0'),('start','準備','1'),('photo','写真・画像','2'),('video','動画','3'),('site','サイト','4'),('work','仕事をまかせる','5'),('agent','自分専用AI','6'),('prompts','プロンプト集','7'),('safe','安全に使う','8'),('more','もっと学ぶ','9')]
tabs=''.join('<a class="tab" href="#%s" data-tab="%s"><span class="n">%s</span>%s<span class="tc" data-count="%s"></span></a>'%(k,k,n,t,k) for k,t,n in steps)
# names for extra panel
html='''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>はじめてのAIエージェント ― パソコンが苦手でも、写真・動画・サイト・自分専用AIまで</title>
<meta name="description" content="パソコンが苦手な人のための Claude 入門ガイド。写真・画像、動画、カッコいいホームページ作り、仕事の自動化、自分専用AIエージェントまで、コピーして使える頼み方つきで順番に解説します。">
<meta property="og:type" content="website">
<meta property="og:title" content="はじめてのAIエージェント">
<meta property="og:description" content="パソコンが苦手でも、話しかけるだけで写真・動画・サイト・自分専用AIまで。コピーして使える頼み方つきガイド。">
<meta property="og:locale" content="ja_JP">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22%3E%3Ctext y=%22.9em%22 font-size=%2290%22%3E🤖%3C/text%3E%3C/svg%3E">
<style>
'''+css+'''</style>
<script>
/* ===== 収益化の設定（ここだけ書き換えればOK）=====
   ★いまは「無料公開」モード：下の値がすべて空なので、広告・PR表示・有料案内は一切表示されず、
     「このサイトについて」には「無料・広告なし」と表示されます。
     どれか1つでも入れると、自動で収益化モード（PR表示・広告ポリシー・特商法の案内）に切り替わります。
   affiliates: アフィリエイトのリンクURL。入れたリンクだけ自動で切り替わり「PR」表示が付きます。空のままなら通常リンク。
   consult: 相談・設定代行の申込みURL（Googleフォーム等）。入れると「もっと学ぶ」に案内が出ます。
   product: 有料プロンプト集などの販売ページURL。
   operator / contact: 運営者名と問い合わせ先URL（「このサイトについて」に表示）。 */
window.SITE = {
  affiliates: { canva: '', higgsfield: '', wix: '', freee: '' },
  consult: '',
  product: '',
  operator: '',
  contact: ''
};
</script>
</head>
<body>
<header class="top">
  <div class="bar">
    <a class="brand" href="#home">はじめてのAIエージェント<span class="unofficial">個人運営の非公式ガイド</span></a>
    <input id="q" type="search" placeholder="検索（例：メール、献立、動画）" aria-label="このガイドを検索">
  </div>
  <div class="progress"><div class="ptrack"><div class="pfill"></div></div><span class="ptext"></span></div>
  <nav class="tabs" aria-label="ステップ">'''+tabs+'''</nav>
  <p id="pr-note" hidden>当サイトはアフィリエイト広告を利用しています（該当リンクに「PR」と表示）。</p>
</header>
<main>
<div id="sr-status" class="sr" role="status" aria-live="polite"></div>
<div id="noresult" role="status" hidden>見つかりませんでした。別の言葉で探してみてください。</div>
'''+body+'''
<footer><a href="#about">このサイトについて（運営・免責・プライバシー）</a><br><span class="if-free">無料で公開している</span>非公式ガイドです。掲載サービスの各社とは関係ありません。2026年12月作成。</footer>
</main>
<script>
'''+js+'''</script>
</body>
</html>
'''
open(OUT,'w',encoding='utf-8').write(html)
print('ok', html.count('<li'), 'li', html.count('class="prompt"'), 'prompts')
