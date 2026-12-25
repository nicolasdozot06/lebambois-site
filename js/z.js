// Affichage à 85 % sur ordinateur. Il n'est gardé que dans les navigateurs où ce réglage réduit tout de façon cohérente
// (hauteurs « vh » et contenu des cadres compris). Ailleurs (Safari), le site reste à 100 % : tout s'y affiche juste.
(function(){var r=document.documentElement,m=matchMedia('(min-width:1024px)');
function t(){if(!m.matches)return;r.classList.remove('sans-zoom');
var d=document.createElement('div'),f=document.createElement('iframe'),vh=false,cadre=true;
d.style.cssText='position:absolute;visibility:hidden;top:0;left:0;width:1px;height:100vh';
f.style.cssText='position:absolute;visibility:hidden;top:0;left:0;width:200px;height:10px;border:0';f.setAttribute('aria-hidden','true');f.tabIndex=-1;
r.appendChild(d);r.appendChild(f);
try{var h=d.getBoundingClientRect().height;vh=h>0&&innerHeight>0&&h/innerHeight<.93;}catch(e){}
try{var w=f.contentWindow.innerWidth;if(w>0)cadre=w>190;}catch(e){}
r.removeChild(d);r.removeChild(f);r.classList.toggle('sans-zoom',!(vh&&cadre));}
t();if(m.addEventListener)m.addEventListener('change',t);else m.addListener(t);})();
