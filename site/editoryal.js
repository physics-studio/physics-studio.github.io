/* Konu sayfası: simülasyon üstte açık, yan sütun, alt menü, son konu */
(function(){
 var $=function(s){return document.querySelector(s)},el=function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
 var bag=$('.cta-big'),a=bag&&bag.querySelector('a[href^="../izle.html?konu="]'),h1=$('h1');
 var ad=((h1&&h1.firstChild&&h1.firstChild.textContent)||'Konu').trim();
 var slug=(location.pathname.match(/([a-z0-9]+)\.html$/)||[])[1];
 if(slug)try{localStorage.setItem('ps-son',JSON.stringify({u:'konu/'+slug+'.html',ad:ad}))}catch(e){}
 if(a){
  var url=a.getAttribute('href'),f=el('figure','ed-sim'),k=el('div','ed-inst'),cap=el('figcaption','',ad+' simülasyonu. '),tam=el('a','','Tam sayfada aç');
  tam.href=url;cap.appendChild(tam);f.appendChild(k);f.appendChild(cap);bag.parentNode.insertBefore(f,bag);a.hidden=true;
  var i=el('iframe');i.title=ad+' simülasyonu';i.setAttribute('allow','fullscreen; autoplay');i.src=url;
  i.addEventListener('load',function(){
   try{
    var d=i.contentDocument,s=d.createElement('style');
    s.textContent='body{padding:8px 6px!important;min-height:0!important}#ozet2,#ps-tgl,.bar a,.bar select,.bar [class*="tsel"],footer,.bnav,.ed-bn{display:none!important}';
    d.head.appendChild(s);
    var gizle=function(){[].forEach.call(d.querySelectorAll('a,button'),function(x){if(x.textContent.trim()==='Çerez ayarları')x.style.display='none';});};
    var boy=function(){var h=Math.ceil(d.body.getBoundingClientRect().height);if(h>200&&Math.abs(h-i.clientHeight)>2)i.style.height=h+'px';};
    new i.contentWindow.ResizeObserver(boy).observe(d.body);gizle();setTimeout(gizle,800);boy();
   }catch(x){}
  });
  k.appendChild(i);
 }
 var chips=[].slice.call(document.querySelectorAll('.tocc .chips a')),sonraki=$('.pn .pn-n');
 if(chips.length){
  var y=el('aside','ed-side');var hb=el('h4','','Bu sayfada');hb.setAttribute('aria-level','2');y.appendChild(hb);
  chips.forEach(function(c){var l=el('a','',c.textContent);l.href=c.getAttribute('href');l.onclick=function(e){e.preventDefault();c.click()};y.appendChild(l);});
  if(sonraki){var hs=el('h4','nx','Sıradaki');hs.setAttribute('aria-level','2');y.appendChild(hs);var n=el('a','',(sonraki.lastChild&&sonraki.lastChild.textContent||'').trim()+' →');n.href=sonraki.getAttribute('href');y.appendChild(n);}
  document.body.appendChild(y);
  var ft=$('.pfooter');if(ft&&window.IntersectionObserver)new IntersectionObserver(function(en){y.style.visibility=en[0].isIntersecting?'hidden':''}).observe(ft);
 }
 var I={ana:'M12 3 3 10.5V21h6v-6h6v6h6V10.5z',sim:'M8 5v14l11-7z',konu:'M4 5h7v7H4zm9 0h7v7h-7zM4 14h7v6H4zm9 0h7v6h-7z',pdf:'M6 2h9l5 5v15H6zm8 1.5V8h4.5z',daha:'M3 12a2 2 0 104 0 2 2 0 10-4 0m7 0a2 2 0 104 0 2 2 0 10-4 0m7 0a2 2 0 104 0 2 2 0 10-4 0'};
 var nav=el('nav','ed-bn');nav.setAttribute('aria-label','Alt gezinme');
 var sheet=el('div','ed-sheet');sheet.hidden=true;
 [['Sorular','../sorular.html'],['Test','../test.html'],['Hakkında','../hakkinda.html'],['SSS','../sss.html'],['İletişim','../iletisim.html']].forEach(function(x){var l=el('a','',x[0]);l.href=x[1];sheet.appendChild(l);});
 function oge(t,ikon,href){var e=el(href?'a':'button');if(href)e.href=href;else e.type='button';e.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+I[ikon]+'"/></svg>';e.appendChild(el('span','',t));nav.appendChild(e);return e;}
 oge('Ana Sayfa','ana','../');
 var sm=oge('Simülasyon','sim',a?a.getAttribute('href'):'../#konular');
 if(a)sm.onclick=function(e){var f=$('.ed-sim');if(f){e.preventDefault();f.scrollIntoView();}};
 oge('Konular','konu','../#tum-konular');oge('PDF\'ler','pdf','../pdf.html');
 var d=oge('Daha fazla','daha');d.setAttribute('aria-expanded','false');d.onclick=function(){sheet.hidden=!sheet.hidden;d.setAttribute('aria-expanded',String(!sheet.hidden));};
 document.body.appendChild(sheet);document.body.appendChild(nav);
})();
