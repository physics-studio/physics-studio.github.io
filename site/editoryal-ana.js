window.ED_KART=[["atis", "strobe", "Eğik Atış (İki Boyutta Sabit İvmeli Hareket)", "Mekanik · 11. sınıf", "Eğik atış hareketi: yatay ve düşey bileşenler, uçuş süresi, maksimum yükseklik ve menzil. Formüller ve sık yapılan hatalar."], ["kepler", "orbit", "Kepler Yasaları ve Kütle Çekim", "Astrofizik", "Kepler yasaları ve kütle çekim kuvveti: elips yörünge, alanlar yasası, periyotlar yasası. Formüller ve sık yapılan hatalar."], ["giris3d", "wave", "Su Yüzeyinde Girişim (3B)", "Dalgalar ve Optik · 12. sınıf", "İki kaynaklı su dalgalarında girişim: yol farkı, katar ve düğüm çizgileri. Üç boyutlu yüzey simülasyonu. Etkileşimli simülasyon, konu özeti ve çözümlü sorular."], ["miknatis", "dipole", "Mıknatıs ve Manyetik Alan", "Elektrik ve Manyetizma · 11. sınıf", "Mıknatıs kutupları, manyetik alan çizgileri, pusula ve Dünya'nın manyetik alanı. Formüller ve sık yapılan hatalar."], ["bohr", "spec", "Bohr Atom Modeli", "Modern Fizik ve Kuantum", "Bohr atom modeli (hidrojen): enerji seviyeleri, foton yayınlanması ve soğurulması, spektrum çizgileri. Formüller ve sık yapılan hatalar."], ["bhh", "liss", "Basit Harmonik Hareket (BHH)", "Dalgalar ve Optik", "Basit harmonik hareket (BHH): periyot nasıl bulunur, yay–kütle ve sarkaç formülleri, grafikten periyot okuma, çözümlü örnekler ve sık yapılan hatalar."]];
/* Ana sayfa: devam et, simülasyon mozaiği, açılır konu listesi (bağlantılar sayfa kaynağında durur) */
(function(){
 var $=function(s){return document.querySelector(s)},el=function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
 var kick=$('header.hero .kicker');
 function vurgu(){if(kick&&!kick.querySelector('em')&&/denenir\.\s*$/.test(kick.textContent)){var t=kick.textContent.replace(/denenir\.\s*$/,'');kick.textContent=t;kick.appendChild(el('em','','denenir.'));}}
 vurgu();if(kick)new MutationObserver(vurgu).observe(kick,{childList:true,characterData:true,subtree:true});
 var d=$('#tum-konular');if(!d)return;
 var acikti=false,suzuyor=false;
 function esitle(){var b=document.body,s=b.classList.contains('filtering')||b.classList.contains('unitview');
  if(s&&!suzuyor){suzuyor=true;acikti=d.open;d.open=true;}else if(!s&&suzuyor){suzuyor=false;d.open=acikti;}}
 new MutationObserver(esitle).observe(document.body,{attributes:true,attributeFilter:['class']});
 function kapat(){d.classList.remove('panel');d.style.top='';document.documentElement.classList.remove('ed-kilit');}
 d.addEventListener('toggle',function(){if(!d.open)kapat();});
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.classList.contains('panel')){d.open=false;kapat();var n=$('#nav-konular');if(n&&n.offsetParent)n.focus();}});
 function ac(){var acikti=d.open&&d.classList.contains('panel');if(acikti){d.open=false;kapat();return;}d.classList.add('panel');d.style.top=(bar&&window.innerWidth>700)?Math.round(bar.getBoundingClientRect().bottom)+'px':'';document.documentElement.classList.add('ed-kilit');d.open=true;d.scrollTop=0;var s=d.querySelector('summary');if(s)s.focus({preventScroll:true});}
 document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href="#tum-konular"]');if(a){e.preventDefault();var L=document.getElementById('unite-liste');if(L)L.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});else ac();}});
 var hh=(location.hash||'').slice(1);if(hh==='tum-konular'||hh==='uniteler'){setTimeout(function(){var L=document.getElementById('unite-liste');if(L)L.scrollIntoView();},80);}
 window.addEventListener('hashchange',function(){var x=(location.hash||'').slice(1);if(x==='tum-konular'||x==='uniteler'){var L=document.getElementById('unite-liste');if(L)L.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});else ac();}});

 var bar=$('#ed-top'),q1=$('#q'),q2=$('#q2');
 function kucult(){if(bar)bar.classList.toggle('kucuk',window.scrollY>(bar.classList.contains('kucuk')?8:120));}
 kucult();window.addEventListener('scroll',kucult,{passive:true});
 if(q1&&q2){
  q2.addEventListener('input',function(){q1.value=q2.value;q1.dispatchEvent(new Event('input',{bubbles:true}));if(q2.value.trim()&&window.scrollY>200)d.scrollIntoView({block:'start'});});
  q1.addEventListener('input',function(){if(q2.value!==q1.value)q2.value=q1.value;});
  q2.addEventListener('keydown',function(e){if(e.key==='Escape'){q2.value='';q1.value='';q1.dispatchEvent(new Event('input',{bubbles:true}));}});
 }
 var finder=$('.finder');if(!finder)return;
 var kutu=el('div','ed-ana');
 try{var son=JSON.parse(localStorage.getItem('ps-son')||'null');
  if(son&&/^konu\/[a-z0-9]+\.html$/.test(son.u)){var c=el('a','ed-cont');c.href=son.u;var i=el('div');i.appendChild(el('small','','Kaldığın yerden devam et'));i.appendChild(el('b','',son.ad));c.appendChild(i);c.appendChild(el('span','','Devam →'));kutu.appendChild(c);}
 }catch(e){}
 var IT=window.ED_KART||[];
 var sec=function(t,s){var x=el('div','ed-sec');x.appendChild(el('h2','',t));x.appendChild(el('small','',s));return x};
 var LB=$('#laboratuvarlar');if(LB)kutu.appendChild(LB);
 finder.parentNode.insertBefore(kutu,finder);
 var q=$('#q');
 function suz(){var l=$('.lvl.on'),k=$('.kind.on');kutu.hidden=!!(q&&q.value.trim())||!!(l&&l.getAttribute('data-l')!=='all')||!!(k&&k.getAttribute('data-k')!=='all');}
 document.addEventListener('input',suz);document.addEventListener('click',function(){setTimeout(suz,0)});
})();
