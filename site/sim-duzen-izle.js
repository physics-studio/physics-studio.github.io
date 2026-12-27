/* Lab dışı simülasyonlar (izle.html): lab düzeni. Sahne önce, Başlat/Sıfırla ve ayarlar sahnenin altında; düğme yazıları lablarla aynı. Fizik koduna dokunmaz. */
(function(){
var KEYS=["ozkutle", "kilcallik", "duzgun", "limithiz", "nehir", "duzlem", "scd", "hidrostatik", "birlesik", "isenerji", "enerjibic", "hooke", "esneklik", "surtunmeis", "makara", "basitmakine", "cembersel", "eylemsizlik", "kutlemerkezi", "kutlecekim", "kutlepotansiyel", "kepler3d", "icenerji", "ozisi", "iletimhizi", "genlesme", "izdenge", "hissedilen", "bhh", "yayilma", "emdalga", "dalgakirilma", "giris3d", "aydinlanma", "yansima", "kureselayna", "gorunur", "young", "isikrenk", "faraday", "miknatis", "telmakara", "telkuvvet", "manyetikaki", "ozinduksiyon", "direncbag", "uretec", "coulomb", "alan3d", "siyahcisim", "gorelilik", "debroglie", "baglanma", "nukleer", "kutleenerji", "jiroskop3d", "carnot", "manyetik3d", "bernoulli2", "iletim2", "vektor2", "fotokinetik", "hubble", "tekyarik", "restitusyon", "wienstefan", "galton", "chladni", "karadelik", "sapan", "tunel", "altinaci", "esayisi", "euler", "lissajous", "venus", "sikloid", "lorenz", "sdalga"];
var set={};KEYS.forEach(function(k){set[k]=1});
var $=function(i){return document.getElementById(i)};
var st=$('stage'),sb=$('startBtn'),rb=$('resetBtn'),sp=$('speed'),so=$('soundOn');
if(!st||!sb||!rb||!sp||!so)return;
var spL=sp.closest('label'),soL=so.closest('label');
var ctl=document.createElement('div');ctl.id='ps-ctl';ctl.className='ps-ctl';
var homes=[];[sb,rb,spL,soL].forEach(function(n){var c=document.createComment('ps');n.parentNode.insertBefore(c,n);homes.push([n,c])});
var on=false,basladi=false,key='';
function cur(){try{return new URLSearchParams(location.search).get('konu')||''}catch(e){return ''}}
function S(){try{return st.contentWindow.SIM||null}catch(e){return null}}
function dur(){var m=S();if(m)return !!m.isRunning();try{return !!st.contentWindow.eval('running')}catch(e){return false}}
/* yeni şablon sayfalar (window.SIM): kabuğun düğmeleri sayfanın kendi düğmelerini sürer (önceden toggleRun bulunamadığı için başlatmıyordu) */
function ic(id){try{return st.contentDocument.getElementById(id)}catch(e){return null}}
sb.addEventListener('click',function(e){if(!on||!S())return;e.stopImmediatePropagation();var b=ic('btnGo');if(b)b.click();setTimeout(lab,30)},true);
rb.addEventListener('click',function(e){if(!on||!S())return;e.stopImmediatePropagation();basladi=false;var b=ic('btnReset');if(b)b.click();setTimeout(lab,30)},true);
sp.addEventListener('input',function(){if(!on||!S())return;var r=ic('rSpeed');if(!r)return;var v=Math.max(+r.min,Math.min(+r.max,Math.round(sp.value/25)/4));r.value=v;r.dispatchEvent(new Event('input',{bubbles:true}))});
function lab(){
 if(!on)return;
 var r=dur();if(r)basladi=true;
 var t=r?'⏸ Durdur':(basladi?'▶ Devam':'▶ Başlat');
 if(sb.textContent!==t)sb.textContent=t;
 if(rb.textContent!=='↺ Sıfırla')rb.textContent='↺ Sıfırla';
 sb.setAttribute('aria-label',t.replace(/^\S+\s/,''));
}
function ac(v){
 if(v===on)return;on=v;document.body.classList.toggle('ps-labdizen',v);
 if(v){st.parentNode.insertBefore(ctl,st.nextSibling);[sb,rb,spL,soL].forEach(function(n){ctl.appendChild(n)});}
 else{homes.forEach(function(h){h[1].parentNode.insertBefore(h[0],h[1].nextSibling)});if(ctl.parentNode)ctl.remove();sb.textContent='▶ BAŞLAT';rb.textContent='SIFIRLA';}
}
function sim(){try{return !!st.contentWindow.SIM}catch(e){return false}}
function yenile(){var k=cur();if(k!==key){key=k;basladi=false}if(set[k]&&!st.classList.contains('interactive'))st.classList.add('interactive');document.body.classList.toggle('ps-nosound',!!set[k]&&sim());document.body.classList.toggle('ps-inctl',!!set[k]&&innerWidth<=1180);ac(!!set[k]);lab();}
st.addEventListener('load',function(){basladi=false;yenile()});
rb.addEventListener('click',function(){basladi=false;setTimeout(lab,30)});
sb.addEventListener('click',function(){setTimeout(lab,30)});
setInterval(yenile,300);yenile();
})();
