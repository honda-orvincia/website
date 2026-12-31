/* アクセス計測（Googleアナリティクス4・プロパティ「ORVINCIA会社サイト」571983099）
   数えるもの：ページの閲覧／相談ボタンのクリック（contact_click）／相談フォームの送信（contact_submit）／見本を開いたクリック（sample_click）
   フォームに書かれた内容は送らない。本番のドメイン以外では動かない（手元の確認を数えないため）。
   自分の閲覧を外すとき：そのブラウザで https://orvincia.com/?count=off を1回開く（戻すときは ?count=on） */
(function () {
  var ID = 'G-DB9G9733H9';
  var off = false;
  try {
    var m = /[?&]count=(on|off)\b/.exec(location.search);
    if (m) localStorage.setItem('orv_count', m[1]);
    off = localStorage.getItem('orv_count') === 'off';
  } catch (e) {}
  if (location.hostname !== 'orvincia.com' || off) return;

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);

  // ボタンがページのどこにあるか：header／footer／節の id（id が無い節は section）
  function place(el) {
    if (el.closest('header')) return 'header';
    if (el.closest('footer')) return 'footer';
    if (el.closest('.hero')) return 'hero';
    var sec = el.closest('section');
    return sec ? (sec.id || 'section') : 'other';
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var h = a.getAttribute('href');
    if (/#contact$/.test(h)) gtag('event', 'contact_click', { cta_position: place(a) });
    else if (/^\/fc-lp\/sample/.test(h)) gtag('event', 'sample_click', { sample_name: h });
  }, true);
  document.addEventListener('submit', function (e) {
    if (/formspree\.io/.test(e.target.action || '')) gtag('event', 'contact_submit', { transport_type: 'beacon' });
  }, true);
})();
