/* Servis çalışanını kaydet (yalnız güvenli bağlantıda) + ana sayfada "Uygulama olarak yükle" şeridi. */
if('serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost')){
 window.addEventListener('load',function(){navigator.serviceWorker.register('/sw.js',{scope:'/'}).catch(function(){})});
}
(function(){
 var ana=/^\/(index\.html)?$/.test(location.pathname),KEY='ps-yukle-gizle',olay=null,el=null,ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
 if(!ana)return;
 /* yükleme şeridi ilk ziyarette gösterilmez (ilk izlenimi kalabalıklaştırmasın) */
 var ilk=true;try{var Z='ps-ziyaret',n=+localStorage.getItem(Z)||0;if(!sessionStorage.getItem(Z)){n++;localStorage.setItem(Z,String(n));sessionStorage.setItem(Z,'1')}ilk=n<2}catch(e){}
 function gizliMi(){try{var t=+localStorage.getItem(KEY);return t&&Date.now()-t<14*864e5}catch(e){return false}}
 function kur(){
  if(ilk||(!olay&&!ios)||el||gizliMi()||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches))return;
  var yer=document.querySelector('main.wrap')||document.body;
  el=document.createElement('div');el.className='ps-yukle';el.setAttribute('role','region');el.setAttribute('aria-label','Uygulama olarak yükle');
  el.innerHTML=ios?'<p><b>Uygulama olarak ekle.</b> Safari\'de alttaki <b>Paylaş</b> simgesine dokun, sonra <b>Ana Ekrana Ekle</b>\'yi seç. Ücretsiz ve reklamsız.</p><div><button type="button" class="py-k" aria-label="Kapat">Anladım</button></div>':'<p><b>Uygulama olarak yükle.</b> Ana ekranından tek dokunuşla aç, ücretsiz ve reklamsız.</p><div><button type="button" class="py-y">Yükle</button><button type="button" class="py-k" aria-label="Kapat">Şimdi değil</button></div>';
  var st=document.createElement('style');st.textContent='.ps-yukle{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 18px;margin:16px 0 4px;padding:14px 18px;border:1px solid var(--ink,#16140f);background:var(--card,#fffdf7);color:var(--ink,#16140f)}.ps-yukle p{margin:0;font-size:15.5px;line-height:1.4}.ps-yukle div{display:flex;gap:8px}.ps-yukle button{font:700 13px "Public Sans",system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:11px 18px;min-height:44px;cursor:pointer;border:1px solid var(--ink,#16140f);background:var(--bg,#faf7ef);color:var(--ink,#16140f)}.ps-yukle .py-y{background:var(--ink,#16140f);color:var(--bg,#faf7ef)}.ps-yukle button:focus-visible{outline:3px solid var(--accent,#b3470f);outline-offset:2px}';
  document.head.appendChild(st);yer.insertBefore(el,yer.firstChild);
  var y=el.querySelector('.py-y');if(y)y.onclick=function(){var o=olay;olay=null;try{o.prompt();(o.userChoice||Promise.resolve()).then(function(){kapat(false)})}catch(e){kapat(false)}};
  el.querySelector('.py-k').onclick=function(){kapat(true)};
 }
 function kapat(hatirla){if(el){el.remove();el=null}if(hatirla){try{localStorage.setItem(KEY,String(Date.now()))}catch(e){}}}
 if(ios){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',kur);else kur()}
 window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();olay=e;if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',kur);else kur()});
 window.addEventListener('appinstalled',function(){olay=null;kapat(false)});
})();
