/* Konu sayfası: kaydırınca ince üst panel */
(function(){var p=document.querySelector('.phead');if(!p)return;function k(){p.classList.toggle('kucuk',window.scrollY>(p.classList.contains('kucuk')?8:120))}k();window.addEventListener('scroll',k,{passive:true})})();
