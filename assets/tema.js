// Palette dei colori (27/12/2026): la scelta sta nel cookie «palette» (12 mesi, solo questo sito) e si applica prima di disegnare la pagina.
(function(){
  var PALETTE = ['notte','nero','blu','verde','viola','chiaro'];
  function leggi(){ var m = document.cookie.match(/(?:^|; )palette=([a-z]+)/); return m && PALETTE.indexOf(m[1]) > 0 ? m[1] : 'notte'; }
  function applica(p){ if (p === 'notte') document.documentElement.removeAttribute('data-palette'); else document.documentElement.setAttribute('data-palette', p); }
  applica(leggi());
  function menu(){
    document.querySelectorAll('.temasel').forEach(function(s){
      s.value = leggi();
      s.addEventListener('change', function(){
        document.cookie = 'palette=' + s.value + '; max-age=31536000; path=/; samesite=lax' + (location.protocol === 'https:' ? '; secure' : '');
        applica(s.value);
      });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', menu); else menu();
  window.addEventListener('pageshow', function(e){ if (e.persisted) { applica(leggi()); document.querySelectorAll('.temasel').forEach(function(s){ s.value = leggi(); }); } });
})();
