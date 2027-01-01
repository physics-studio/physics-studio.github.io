(function(){
var TAGC={"YENİ":"t-yeni","SİTE":"t-site","SINAV":"t-sinav","FİZİK":"t-dunya"},AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
function esc(t){return String(t==null?"":t).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;")}
function tar(s,k){if(k==="duyurular"){var q=String(s).split("-");return q.length===3?q[2]+"."+q[1]+"."+q[0]:s}var p=String(s).split("-");return p.length===3&&AY[+p[1]-1]?(+p[2])+" "+AY[+p[1]-1]+" "+p[0]:s}
function safe(u){return /^https?:\/\//i.test(u||"")?u:""}
function rel(u){return /^[a-z0-9_\-\/]+(\.html)?(\?[a-z0-9_=&\-]*)?(#[a-z0-9_\-]*)?$/i.test(u||"")}
function pg(it){var a=it.sayfalar;if(!a||!a.length)return"";return '<span class="d hd-pg">Etkilenen sayfalar: '+a.filter(function(p){return rel(p.url)}).map(function(p){return'<a href="'+esc(p.url)+'">'+esc(p.ad)+"</a>"}).join(", ")+"</span>"}
function dl(it){var a=(it.sayfalar||[]).filter(function(p){return rel(p.url)}).map(function(p){return'<a href="'+esc(p.url)+'">'+esc(p.ad)+"</a>"}).join(", ");return '<dl class="hd-dl"><div><dt>Ne değişti</dt><dd>'+esc(it.degisen)+"</dd></div><div><dt>Sana etkisi</dt><dd>"+esc(it.etki||"")+"</dd></div><div><dt>Hangi sayfalar</dt><dd>"+(a||"Tüm site")+"</dd></div></dl>"}
function item(it,k){var m='<div class="hd-meta"><span class="hd-tag '+(TAGC[it.tag]||"t-site")+'">'+esc(it.tag)+'</span>'+esc(tar(it.date||"",k))+(it.tur?'<span class="hd-tur">'+esc(it.tur)+"</span>":"")+(it.source?" · "+esc(it.source):"")+"</div>";
 var b=m+"<b>"+esc(it.title)+"</b>"+(it.degisen?dl(it):(it.text?'<span class="d">'+esc(it.text)+"</span>":"")+pg(it)),u=safe(it.url);
 return u?'<a class="hd-item" href="'+esc(u)+'" target="_blank" rel="noopener nofollow">'+b+"</a>":'<div class="hd-item">'+b+"</div>"}
[].forEach.call(document.querySelectorAll("[data-hd]"),function(box){
 var f=box.getAttribute("data-hd"),lim=+box.getAttribute("data-limit")||0,emp=box.getAttribute("data-empty")||"";
 var RAW="https://raw.githubusercontent.com/physics-studio/physics-studio.github.io/main/icerik/";
 function show(a){function dl(x){return x.lang||(/^(Phys\.org|ScienceDaily)$/.test(x.source||"")?"en":"tr")}a.sort(function(p,q){var l=(dl(p)==="en"?1:0)-(dl(q)==="en"?1:0);return l||String(q.date).localeCompare(String(p.date))});var on=box.getAttribute("data-only"),ex=box.getAttribute("data-except");if(on)a=a.filter(function(x){return x[on]});if(ex)a=a.filter(function(x){return !x[ex]});if(lim)a=a.slice(0,lim);box.innerHTML=a.length?a.map(function(x){return item(x,f)}).join(""):'<p class="hd-empty">'+esc(emp)+"</p>"}
 function get(urls){if(!urls.length)return;var x=new XMLHttpRequest();x.open("GET",urls[0]+"?v="+Date.now());x.onload=function(){try{if(x.status!==200)throw 0;var a=JSON.parse(x.responseText);if(!Array.isArray(a))throw 0;show(a)}catch(e){get(urls.slice(1))}};x.onerror=function(){get(urls.slice(1))};x.send()}
 get(f==="haberler"?[RAW+f+".json","icerik/"+f+".json"]:["icerik/"+f+".json"]);});
})();