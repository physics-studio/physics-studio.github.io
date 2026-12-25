/* İç sayfalar: ince sabit üst panel + telefonda alt menü (ana sayfadakiyle aynı) */
(function(){
 var $=function(s){return document.querySelector(s)},el=function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
 var ph=$('.phead');
 function k(){if(ph)ph.classList.toggle('kucuk',window.scrollY>(ph.classList.contains('kucuk')?8:120));}
 k();window.addEventListener('scroll',k,{passive:true});
 var br=$('.phead .brand'),base=br?br.getAttribute('href'):'./';
 if(!/\/$/.test(base))base=base.replace(/[^\/]*$/,'');
 var I={ana:'M12 3 3 10.5V21h6v-6h6v6h6V10.5z',sim:'M8 5v14l11-7z',konu:'M4 5h7v7H4zm9 0h7v7h-7zM4 14h7v6H4zm9 0h7v6h-7z',pdf:'M6 2h9l5 5v15H6zm8 1.5V8h4.5z',daha:'M3 12a2 2 0 104 0 2 2 0 10-4 0m7 0a2 2 0 104 0 2 2 0 10-4 0m7 0a2 2 0 104 0 2 2 0 10-4 0'};
 var nav=el('nav','ed-bn');nav.setAttribute('aria-label','Alt gezinme');
 var sheet=el('div','ed-sheet');sheet.hidden=true;
 [['Sorular','sorular.html'],['Test','test.html'],['Hakkında','hakkinda.html'],['SSS','sss.html'],['İş birliği','is-birligi.html'],['İletişim','iletisim.html']].forEach(function(x){var l=el('a','',x[0]);l.href=base+x[1];sheet.appendChild(l);});
 function oge(t,ikon,href){var e=el(href?'a':'button');if(href)e.href=href;else e.type='button';e.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+I[ikon]+'"/></svg>';e.appendChild(el('span','',t));nav.appendChild(e);return e;}
 var pdf=/pdf\.html$/.test(location.pathname);
 oge('Ana Sayfa','ana',base);oge('Simülasyon','sim',base+'izle.html');oge('Konular','konu',base+'#tum-konular');
 var p=oge("PDF'ler",'pdf',base+'pdf.html');if(pdf)p.setAttribute('aria-current','page');
 var d=oge('Daha fazla','daha');d.setAttribute('aria-haspopup','true');d.setAttribute('aria-expanded','false');
 d.onclick=function(){sheet.hidden=!sheet.hidden;d.setAttribute('aria-expanded',String(!sheet.hidden));};
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!sheet.hidden){sheet.hidden=true;d.setAttribute('aria-expanded','false');d.focus();}});
 document.addEventListener('click',function(e){if(!sheet.hidden&&!sheet.contains(e.target)&&!d.contains(e.target)){sheet.hidden=true;d.setAttribute('aria-expanded','false');}});
 document.body.appendChild(sheet);document.body.appendChild(nav);
})();
