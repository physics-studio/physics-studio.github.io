/* PDF'ler sayfası: PDF.js ile sayfa içi önizleme. PDF.js (Apache-2.0) site içinden, ilk tıklamada yüklenir. */
(function(){
'use strict';
var root=document.getElementById('onz');if(!root||!window.HTMLCanvasElement)return;
var $=function(i){return document.getElementById(i)};
var cv=$('onz-c'),box=$('onz-cv'),bas=$('onz-baslik'),bos=$('onz-bos'),gov=$('onz-govde'),hata=$('onz-hata'),sy=$('onz-sy'),on=$('onz-on'),sn=$('onz-sn'),ac=$('onz-ac'),ind=$('onz-in'),hl=$('onz-hl'),kapat=$('onz-kapat');
var zoom=1,libP=null,doc=null,url=null,sayfa=1,adet=0,tokA=0,tokC=0,task=null,tetik=null,baslik='',secili=null;
var mq=window.matchMedia('(min-width:1000px)');
function yukle(){if(!libP){libP=import('./pdfjs/pdf.min.mjs').then(function(m){m.GlobalWorkerOptions.workerSrc=new URL('pdfjs/pdf.worker.min.mjs',document.baseURI).href;return m;});}return libP;}
function hatayaz(){gov.hidden=true;bos.hidden=true;hata.hidden=false;}
function etiket(){cv.setAttribute('aria-label',baslik+', sayfa '+sayfa+' / '+adet);sy.textContent=sayfa+' / '+adet;on.disabled=sayfa<=1;sn.disabled=sayfa>=adet;}
function ciz(){
 if(!doc)return;var my=++tokC,d=doc;
 d.getPage(sayfa).then(function(p){
  if(my!==tokC)return;
  var w=Math.max(box.clientWidth-20,200)*zoom,v1=p.getViewport({scale:1}),dpr=Math.min(window.devicePixelRatio||1,zoom>2?1.5:2.5),sc=w/v1.width,v=p.getViewport({scale:sc*dpr});
  if(task){try{task.cancel()}catch(e){}}
  cv.width=Math.floor(v.width);cv.height=Math.floor(v.height);cv.style.width=Math.floor(v.width/dpr)+'px';cv.style.height=Math.floor(v.height/dpr)+'px';cv.style.maxWidth='none';
  task=p.render({canvasContext:cv.getContext('2d'),viewport:v});
  return task.promise.then(function(){if(my===tokC){etiket();}},function(e){if(!e||e.name!=='RenderingCancelledException')throw e;});
 }).catch(hatayaz);
}
function zset(z,keep){z=Math.min(Math.max(z,1),4);if(z===zoom)return;var r=z/zoom,cx=box.scrollLeft+box.clientWidth/2,cy=box.scrollTop+box.clientHeight/2;zoom=z;ciz();var go=function(){box.scrollLeft=cx*r-box.clientWidth/2;box.scrollTop=cy*r-box.clientHeight/2};setTimeout(go,60);setTimeout(go,250);}
$('onz-zb').addEventListener('click',function(){zset(zoom*1.25)});$('onz-zk').addEventListener('click',function(){zset(zoom/1.25)});$('onz-zs').addEventListener('click',function(){zset(1)});
var p0=0,z0=1,pt=0;function dist(e){var a=e.touches[0],b=e.touches[1];return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)}
box.addEventListener('touchstart',function(e){if(e.touches.length===2){p0=dist(e);z0=zoom;}},{passive:true});
box.addEventListener('touchmove',function(e){if(e.touches.length===2&&p0){e.preventDefault();var z=Math.min(Math.max(z0*dist(e)/p0,1),4),r=z/zoom;cv.style.width=(parseFloat(cv.style.width)*r)+'px';cv.style.height=(parseFloat(cv.style.height)*r)+'px';zoom=z;clearTimeout(pt);pt=setTimeout(ciz,180);}},{passive:false});
box.addEventListener('touchend',function(e){if(e.touches.length<2)p0=0;},{passive:true});
function git(k){var y=Math.min(Math.max(sayfa+k,1),adet);if(y===sayfa)return;sayfa=y;box.scrollTop=0;box.scrollLeft=0;etiket();ciz();}
function ac_(href,b,el){
 tetik=el;url=href;baslik=b;bas.textContent=b;ac.href=href;ind.href=href;hl.href=href;
 bos.hidden=true;gov.hidden=false;hata.hidden=true;root.classList.add('var');
 if(!mq.matches){root.classList.add('acik');document.documentElement.classList.add('onz-kilit');kapat.focus();}
 if(secili)secili.classList.remove('sec');secili=el.closest('.pc');if(secili)secili.classList.add('sec');
 zoom=1;var my=++tokA;sayfa=1;adet=0;sy.textContent='…';on.disabled=sn.disabled=true;
 yukle().then(function(l){return l.getDocument({url:href}).promise;}).then(function(d){
  if(my!==tokA){d.destroy();return;}
  if(doc){try{(doc.loadingTask||doc).destroy()}catch(e){}}
  doc=d;adet=d.numPages;sayfa=1;etiket();ciz();
 }).catch(function(){if(my===tokA)hatayaz();});
}
function kapa(){
 tokA++;tokC++;root.classList.remove('var','acik');document.documentElement.classList.remove('onz-kilit');
 gov.hidden=true;hata.hidden=true;bos.hidden=false;if(secili){secili.classList.remove('sec');secili=null;}
 if(doc){try{(doc.loadingTask||doc).destroy()}catch(e){}doc=null;}
 if(tetik&&tetik.focus)tetik.focus();
}
document.addEventListener('click',function(e){
 var a=e.target.closest&&e.target.closest('.pc a.pbtn');if(!a||e.defaultPrevented||e.button||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
 e.preventDefault();var k=a.closest('.pc');
 ac_(a.getAttribute('href'),(k?k.querySelector('h4').textContent:'PDF')+' – '+(a.classList.contains('alt')?'Cevap anahtarı':'Konu anlatımı'),a);
});
kapat.addEventListener('click',kapa);
on.addEventListener('click',function(){git(-1)});sn.addEventListener('click',function(){git(1)});
box.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();git(1);}else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();git(-1);}});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&root.classList.contains('var')){kapa();}});
var zt=0;window.addEventListener('resize',function(){clearTimeout(zt);zt=setTimeout(function(){if(root.classList.contains('var')&&doc)ciz();},200);});
})();
