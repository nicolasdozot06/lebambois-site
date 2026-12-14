// En-tête : transparent sur la photo, plein au défilement
const header=document.querySelector('header');
const solidAlways=document.body.dataset.solid==='1';
const onScroll=()=>header.classList.toggle('solid',solidAlways||scrollY>80);
addEventListener('scroll',onScroll,{passive:true});onScroll();

// Menu mobile
const mnav=document.querySelector('.mobile-nav');
document.querySelector('.burger')?.addEventListener('click',()=>mnav.classList.add('open'));
mnav?.querySelector('.x').addEventListener('click',()=>mnav.classList.remove('open'));
mnav?.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>mnav.classList.remove('open')));

// Horaires du jour
const HORAIRES={0:[[11,23]],1:[],2:[[11,15],[18,23]],3:[[11,23]],4:[[11,15],[18,23]],5:[[11,15],[18,23]],6:[[11,23]]};
(function(){
  const now=new Date(),d=now.getDay(),h=now.getHours()+now.getMinutes()/60,slots=HORAIRES[d];
  document.querySelector(`.hours tr[data-g="${'bcabaab'[d]}"]`)?.classList.add('now');
  const el=document.querySelector('.statut');if(!el)return;
  const cur=slots.find(([a,b])=>h>=a&&h<b);let txt;
  if(cur)txt=`Ouvert en ce moment, jusqu'à ${cur[1]}h`;
  else if(!slots.length)txt='Fermé aujourd’hui';
  else{const nx=slots.find(([a])=>h<a);txt=nx?`Fermé, réouverture à ${nx[0]}h`:'Fermé pour aujourd’hui';}
  el.innerHTML='<i></i>'+txt;if(!cur)el.classList.add('ferme');
})();

// Galeries des salles
const IMG='https://lebambois.be/images/lebambois/';
const GAL={
  principale:{n:'La salle principale',f:['salle_principale5','salle_principale','salle_principale2','salle_principale3','salle_principale4','salle_principale6']},
  grande:{n:'La grande salle',f:['grande_salle','grande_salle2','grande_salle3','grande_salle4','grande_salle5']},
  petite:{n:'Le petit salon',f:['petite_salle2','petite_salle']},
  deuxieme:{n:'Le salon de la cheminée',f:['deuxieme_petite_salle','deuxieme_petite_salle2']}
};
const lb=document.querySelector('.lb');
if(lb){
  const li=lb.querySelector('img'),lc=lb.querySelector('.c');let cur,i=0;
  const show=()=>{li.src=IMG+GAL[cur].f[i]+'.webp';li.alt=GAL[cur].n;lc.textContent=`${GAL[cur].n} — ${i+1} / ${GAL[cur].f.length}`;};
  document.querySelectorAll('[data-room]').forEach(t=>t.addEventListener('click',()=>{cur=t.dataset.room;i=0;show();lb.classList.add('open');}));
  const nx=()=>{i=(i+1)%GAL[cur].f.length;show();},pv=()=>{i=(i-1+GAL[cur].f.length)%GAL[cur].f.length;show();};
  lb.querySelector('.next').onclick=nx;lb.querySelector('.prev').onclick=pv;
  const close=()=>lb.classList.remove('open');
  lb.querySelector('.close').onclick=close;
  lb.addEventListener('click',e=>{if(e.target===lb)close();});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')nx();if(e.key==='ArrowLeft')pv();});
}

// Catégories de la carte : surligner la section visible
const catLinks=document.querySelectorAll('.cat-nav a');
if(catLinks.length){
  const so=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){catLinks.forEach(a=>a.classList.toggle('actif',a.getAttribute('href')==='#'+e.target.id));
    const l=document.querySelector('.cat-nav a.actif');if(l){const c=l.parentElement;c.scrollTo({left:l.offsetLeft-c.clientWidth/2+l.offsetWidth/2,behavior:'smooth'});}}}),{rootMargin:'-40% 0px -55% 0px'});
  document.querySelectorAll('.menu-full section').forEach(s=>so.observe(s));
}

// Apparition douce
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.1});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
