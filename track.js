/* Gentle Bookshop click counter. Counts page views and Amazon button clicks per book.
   No cookies, no personal data: book slug, event kind, referrer host, and the time. */
(function () {
  var ENDPOINT = 'https://kvjientfaaewancbmzrr.supabase.co/rest/v1/events';
  var KEY = 'sb_publishable_AISP1QyNwBJJFrKDZNjIAA_zYdxWnFQ';
  var page = location.pathname.replace(/\/index\.html$/, '/');
  var m = page.match(/\/books\/([a-z0-9-]+)\.html$/);
  var book = m ? m[1] : 'home';
  /* Where they came from. Social in-app browsers strip document.referrer, so a ?src=
     tag on the links we post is the only reliable signal. Remember it for the session
     so it still shows on the book page they click through to. */
  var ref = '';
  try {
    var q = new URLSearchParams(location.search);
    var src = q.get('src') || q.get('utm_source');
    if (src) { try { sessionStorage.setItem('gb_src', src); } catch (e) {} }
    else { try { src = sessionStorage.getItem('gb_src'); } catch (e) {} }
    ref = src || (document.referrer ? new URL(document.referrer).host : '');
  } catch (e) {}
  /* Robots: automated browsers and crawlers that run scripts were about 95% of counted views
     (Nov 2026). Skip the ones that say what they are. */
  var ua = navigator.userAgent || '';
  var robot = navigator.webdriver || !(navigator.languages && navigator.languages.length) ||
    /bot|crawl|spider|slurp|headless|lighthouse|pagespeed|preview|monitor|uptime|scrape|fetch|python|curl|phantom|puppeteer|playwright/i.test(ua);
  /* Views with no link behind them carry a coarse browser tag (system + browser version, nothing
     personal) so a robot that hides can still be spotted as one repeating tag. */
  var tag = ((ua.match(/Windows|Macintosh|Android|iPhone|iPad|CrOS|Linux/) || ['other'])[0] + ' ' +
    (ua.match(/(?:Edg|OPR|Firefox|Chrome|Version)\/\d+/) || ['?'])[0]).slice(0, 40);
  function send(kind, extra) {
    if (KEY.indexOf('__') === 0 || robot) return;
    if (kind === 'view' && !ref) extra = tag;
    var body = JSON.stringify({ book: book, kind: kind, ref: ref, target: extra || null, ua_mobile: /Mobi|Android/i.test(navigator.userAgent) });
    try {
      fetch(ENDPOINT, { method: 'POST', keepalive: true, mode: 'cors',
        headers: { 'Content-Type': 'application/json', 'apikey': KEY, 'Authorization': 'Bearer ' + KEY, 'Prefer': 'return=minimal' },
        body: body });
    } catch (e) {}
  }
  send('view');
  function onClick(ev) {
    var a = ev.target.closest && ev.target.closest('a');
    if (!a || !a.href) return;
    if (a.href.indexOf('amazon.') !== -1) {
      var asin = (a.href.match(/\/dp\/([A-Z0-9]{10})/) || [])[1] || null;
      send('amazon', asin);
    } else if (a.classList.contains('peek') || a.classList.contains('cardlink')) {
      send('lookinside', (a.getAttribute('href') || '').replace(/^books\//, '').replace(/\.html$/, ''));
    }
  }
  document.addEventListener('click', onClick, true);
  /* The 3D packs live in a frame on the home page: count their Amazon clicks too. */
  var pf = document.getElementById('packsframe');
  if (pf) {
    var hook = function () { try { pf.contentDocument.addEventListener('click', onClick, true); } catch (e) {} };
    if (pf.contentDocument && pf.contentDocument.readyState === 'complete' && pf.contentWindow.location.href !== 'about:blank') hook();
    pf.addEventListener('load', hook);
  }
})();
