// Scelta sui cookie e Google Analytics (GA4).
// Prima di «Accetta» non si carica nulla da Google Analytics e non si scrive nessun suo cookie.
(function(){
  var ID = 'G-3HBQE147PH', HOST = 'ic8tem.github.io', KEY = 'consenso', GIORNI = 180;
  var box = document.getElementById('consenso'), partito = false, attivo = false;

  function leggi(){
    try{
      var s = JSON.parse(localStorage.getItem(KEY));
      if (s && (s.s === 'si' || s.s === 'no') && Date.now() - s.t < GIORNI * 864e5) return s.s;
    }catch(e){}
    return null;
  }
  function salva(v){ try{ localStorage.setItem(KEY, JSON.stringify({s: v, t: Date.now()})); }catch(e){} }

  function cancellaCookie(){
    document.cookie.split(';').forEach(function(c){
      var n = c.split('=')[0].trim();
      if (n !== '_ga' && n.indexOf('_ga_') !== 0) return;
      ['', '; domain=' + location.hostname, '; domain=.' + location.hostname].forEach(function(d){
        document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + d;
      });
    });
  }

  function gtag(){ window.dataLayer.push(arguments); }
  function avvia(){
    if (location.hostname !== HOST) return;  // copie di prova e pagine aperte dal disco non si contano
    window['ga-disable-' + ID] = false; attivo = true;
    if (partito) return;
    partito = true;
    window.dataLayer = window.dataLayer || [];
    gtag('consent', 'default', {ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'granted'});
    gtag('js', new Date());
    gtag('config', ID, {allow_google_signals: false, allow_ad_personalization_signals: false});
    var s = document.createElement('script');
    s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
    document.head.appendChild(s);
  }
  function ferma(){ window['ga-disable-' + ID] = true; attivo = false; cancellaCookie(); }

  // download: programma, versione, sistema e tipo ricavati dall'indirizzo del file su GitHub
  function sistema(f){
    var n = f.toLowerCase(), arm = /arm64|aarch64|apple-silicon|raspberry-pi-64/.test(n), arm32 = /armhf|armv7|linux-arm[-.]|raspberry-pi-32/.test(n);
    var bit = arm ? 'ARM64' : arm32 ? 'ARM 32 bit' : /x86(?!_64)|i[36]86|32bit/.test(n) ? '32 bit' : '64 bit';
    if (/sorgenti|source|gestori|manifest|sha256|\.sig$/.test(n)) return 'Altro';
    if (/\.apk$/.test(n)) return 'Android';
    if (/\.dmg$|mac|osx/.test(n)) return arm ? 'macOS Apple Silicon' : 'macOS Intel';
    if (/win(dows)?7/.test(n)) return 'Windows 7/8 ' + bit;
    if (/win|\.exe$|\.nbmpkg/.test(n)) return 'Windows ' + bit;
    if (/bsd/.test(n)) return 'BSD';
    if (/linux|alpine|raspberry|\.(deb|rpm|txz|appimage|flatpak|snap|zst)$|\.tar\.gz$/.test(n)) return 'Linux ' + bit;
    return 'Altro';
  }
  function tipo(f){
    var n = f.toLowerCase(), m;
    if (/setup[^/]*\.exe$/.test(n)) return 'setup';
    if (/-app\.zip$/.test(n)) return 'app.zip';
    m = n.match(/\.(tar\.gz|pkg\.tar\.zst|[a-z0-9]+)$/);
    return m ? m[1] : 'altro';
  }
  function clic(e){
    if (!attivo || (e.type === 'auxclick' && e.button !== 1)) return;
    var a = e.target.closest && e.target.closest('a[href]'); if (!a) return;
    var m = a.href.match(/^https:\/\/github\.com\/ic8tem\/([^\/]+)\/releases\/download\/([^\/]+)\/([^\/?#]+)/i); if (!m) return;
    var f = decodeURIComponent(m[3]);
    gtag('event', 'download_programma', {programma: m[1].toUpperCase(), versione: decodeURIComponent(m[2]).replace(/^v/, ''), sistema: sistema(f), tipo_file: tipo(f), nome_file: f});
  }
  document.addEventListener('click', clic, true);
  document.addEventListener('auxclick', clic, true);

  var ritorno = null;
  function chiudi(){ if (box) box.hidden = true; if (ritorno) { ritorno.focus(); ritorno = null; } }
  function scegli(v){ salva(v); if (v === 'si') avvia(); else ferma(); chiudi(); }
  if (box) {
    document.getElementById('consenso-no').onclick = function(){ scegli('no'); };
    document.getElementById('consenso-si').onclick = function(){ scegli('si'); };
  }
  document.querySelectorAll('.cambia-consenso').forEach(function(b){
    b.addEventListener('click', function(){ if (!box) return; ritorno = b; box.hidden = false; box.focus(); });
  });

  var scelta = leggi();
  if (scelta === 'si') avvia();
  else { cancellaCookie(); if (scelta === null && box) box.hidden = false; }
})();
