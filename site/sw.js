/* Physics.Studio servis çalışanı: önce ağ, çevrimdışıyken kayıtlı kopya. Reklam/izleyici yok. */
var SURUM='ps-v28',SAYFA=SURUM+'-sayfa',OFFLINE='/offline.html',SINIR=150,KORU=[OFFLINE,'/img/favicon.png'];
/* Önbellek en çok SINIR kayıt tutar; aşınca en eski kayıtlar silinir (çevrimdışı sayfa ve ikon korunur). */
function buda(c){return c.keys().then(function(k){var f=k.length-SINIR,i=0,d=[];for(;f>0&&i<k.length;i++){var p=new URL(k[i].url).pathname;if(KORU.indexOf(p)<0){d.push(c.delete(k[i]));f--}}return Promise.all(d)})}
self.addEventListener('install',function(e){e.waitUntil(caches.open(SAYFA).then(function(c){return c.addAll(KORU)}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(n){return n.indexOf('ps-')===0&&n!==SAYFA}).map(function(n){return caches.delete(n)}))}).then(function(){return self.clients.claim()}))});
/* .json isteklerindeki ?v=zaman parametresi önbellek anahtarına katılmaz: aynı dosya tek kayıt olur */
function anahtar(r,u){if(u.pathname.slice(-5)==='.json'&&u.searchParams.has('v')){var a=new URL(u.href);a.search='';return new Request(a.href)}return r}
self.addEventListener('fetch',function(e){
 var r=e.request,u=new URL(r.url),K=anahtar(r,u);
 if(r.method!=='GET'||u.origin!==location.origin||r.headers.has('range'))return;
 if(/^\/(admin\.html|konupdf\/|calisma\/|pdfjs\/)/.test(u.pathname))return; /* büyük/yönetim dosyaları doğrudan ağdan */
 e.respondWith(fetch(r).then(function(res){
  if(res&&res.ok&&res.type==='basic'){var k=res.clone();e.waitUntil(caches.open(SAYFA).then(function(c){return c.put(K,k).then(function(){return buda(c)})}).catch(function(){}))}
  return res;
 }).catch(function(){
  return caches.match(K).then(function(m){
   /* izle.html?konu=… : daha önce açılmamış konu için de önbellekteki izle.html kabuğu kullanılır */
   if(!m&&r.mode==='navigate'&&u.pathname==='/izle.html')return caches.match(K,{ignoreSearch:true});
   return m;
  }).then(function(m){return m||(r.mode==='navigate'?caches.match(OFFLINE):Response.error())});
 }));
});
