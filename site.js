// ---------- Sécurité : le site ne peut pas être affiché dans une fenêtre d'un autre site ----------
(function(){if(window.top!==window.self){try{void window.top.location.href}catch(e){window.top.location=window.self.location.href}}})();

// ---------- En-tête ----------
const header=document.querySelector('header');
const onScroll=()=>header.classList.toggle('solid',scrollY>80);
addEventListener('scroll',onScroll,{passive:true});onScroll();

// ---------- Menu mobile ----------
const mnav=document.querySelector('.mobile-nav');
document.querySelector('.burger')?.addEventListener('click',()=>mnav.classList.add('open'));
mnav?.querySelector('.x').addEventListener('click',()=>mnav.classList.remove('open'));
mnav?.querySelectorAll('a,button').forEach(a=>a.addEventListener('click',()=>mnav.classList.remove('open')));

// ---------- Réservation en ligne (Barestho, le système déjà utilisé par le restaurant) ----------
const RESA_URL='https://lebamboischezgeorgette.reservation.barestho.com/?view=popup&primary-color=%23b08a50&secondary-color=%23171513&text-color=%23FFFFFF&barestho-logo=%23252332&barestho-alternate=false';
const resa=document.createElement('div');resa.className='resa-panel';
resa.innerHTML=`<div class="resa-box" role="dialog" aria-modal="true" aria-labelledby="resa-titre">
  <div class="resa-head"><div><p class="label">Le Bambois – Chez Georgette</p><h2 id="resa-titre">Réserver une table</h2></div><button class="resa-x" aria-label="Fermer">×</button></div>
  <div class="resa-frame">
    <div class="resa-consent">
      <p class="serif">Réservation en ligne</p>
      <p>La réservation est assurée par notre partenaire <strong>Barestho</strong>. Son module utilise des cookies, dont des cookies de mesure d'audience Google et de sécurité des paiements.</p>
      <div class="resa-choix"><button class="btn btn-or" data-ok>Continuer vers la réservation</button><a class="btn btn-ligne" href="tel:+3271186982">Réserver par téléphone</a></div>
      <p class="petit">Votre choix est mémorisé sur cet appareil. <a href="/mentions-legales/">En savoir plus</a></p>
    </div>
  </div>
  <p class="resa-foot">Un groupe de plus de 10 personnes ? Appelez-nous au <a href="tel:+3271186982">071 18 69 82</a></p>
</div>`;
document.body.appendChild(resa);
let resaLoaded=false,lastFocus=null;
const CLE='bambois-resa-ok';
const accord=()=>{try{return localStorage.getItem(CLE)==='1'}catch(e){return false}};
const loadResa=()=>{if(resaLoaded)return;resaLoaded=true;const fr=resa.querySelector('.resa-frame');fr.innerHTML='<div class="resa-load">Chargement des disponibilités…</div>';
  const f=document.createElement('iframe');f.src=RESA_URL;f.title='Réservation en ligne Barestho';f.onload=()=>fr.querySelector('.resa-load')?.remove();fr.appendChild(f);};
resa.querySelector('[data-ok]').addEventListener('click',()=>{try{localStorage.setItem(CLE,'1')}catch(e){}loadResa();});
const openResa=()=>{lastFocus=document.activeElement;if(accord())loadResa();
  resa.classList.add('open');document.body.style.overflow='hidden';setTimeout(()=>(resa.querySelector('[data-ok]:not([hidden])')||resa.querySelector('.resa-x')).focus(),50);};
const closeResa=()=>{if(!resa.classList.contains('open'))return;resa.classList.remove('open');document.body.style.overflow='';lastFocus?.focus?.();};
document.querySelectorAll('[data-resa]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();openResa();}));
resa.querySelector('.resa-x').onclick=closeResa;
resa.addEventListener('click',e=>{if(e.target===resa)closeResa();});
addEventListener('keydown',e=>{if(e.key==='Escape')closeResa();});
if(location.hash==='#reserver')openResa();
document.querySelectorAll('[data-reset-resa]').forEach(b=>b.addEventListener('click',()=>{try{localStorage.removeItem(CLE)}catch(e){}b.textContent='Choix réinitialisé';b.disabled=true;}));

// ---------- Horaires du jour ----------
const HORAIRES={0:[[11,23]],1:[],2:[[11,15],[18,23]],3:[[11,23]],4:[[11,15],[18,23]],5:[[11,15],[18,23]],6:[[11,23]]};
(function(){
  const now=new Date(),d=now.getDay(),h=now.getHours()+now.getMinutes()/60,slots=HORAIRES[d];
  document.querySelector(`.hours tr[data-g="${'bcabaab'[d]}"]`)?.classList.add('now');
  const cur=slots.find(([a,b])=>h>=a&&h<b);let txt;
  if(cur)txt=`Ouvert en ce moment, jusqu'à ${cur[1]}h`;
  else if(!slots.length)txt='Fermé aujourd’hui';
  else{const nx=slots.find(([a])=>h<a);txt=nx?`Fermé, réouverture à ${nx[0]}h`:'Fermé pour aujourd’hui';}
  document.querySelectorAll('.statut,.statut-mini').forEach(el=>{el.innerHTML='<i></i>'+txt;if(!cur)el.classList.add('ferme');});
})();

// ---------- Diaporama d'accueil ----------
const slides=[...document.querySelectorAll('.hero .slides img')],dots=[...document.querySelectorAll('.hero .dots i')];
if(slides.length>1){let s=0,timer=null;
  const step=()=>{slides[s].classList.remove('on');dots[s]?.classList.remove('on');s=(s+1)%slides.length;slides[s].classList.add('on');dots[s]?.classList.add('on');};
  const play=()=>{timer=setInterval(step,6000);},stop=()=>{clearInterval(timer);timer=null;};
  const pb=document.querySelector('.hero .pause');
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches)play();else pb?.setAttribute('aria-pressed','true');
  pb?.addEventListener('click',()=>{if(timer){stop();pb.setAttribute('aria-pressed','true');pb.setAttribute('aria-label','Relancer le diaporama');}else{play();pb.setAttribute('aria-pressed','false');pb.setAttribute('aria-label','Mettre le diaporama en pause');}});}

// ---------- Panneaux « esprit de la maison » ----------
const panels=document.querySelectorAll('.panel');
panels.forEach(p=>{const act=()=>{panels.forEach(x=>x.classList.remove('open'));p.classList.add('open');};p.addEventListener('mouseenter',act);p.addEventListener('click',act);p.addEventListener('focus',act);});

// ---------- Onglets de la carte ----------
const tabBtns=[...document.querySelectorAll('.tabs button')];
const selTab=b=>{tabBtns.forEach(x=>{const on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;});
  document.querySelectorAll('.tabp').forEach(p=>p.classList.toggle('on',p.id===b.dataset.tab));};
tabBtns.forEach((b,k)=>{b.addEventListener('click',()=>selTab(b));b.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const n=tabBtns[(k+(e.key==='ArrowRight'?1:-1)+tabBtns.length)%tabBtns.length];selTab(n);n.focus();}});});

// ---------- Explorateur des salons ----------
const IMG='/img/lg/',IMGS='/img/sm/';
const SALONS={
  principale:['salle_principale5','salle_principale','salle_principale2','salle_principale3','salle_principale4','salle_principale6'],
  grande:['grande_salle2','grande_salle','grande_salle3','grande_salle4','grande_salle5'],
  petite:['petite_salle2','petite_salle'],
  deuxieme:['deuxieme_petite_salle','deuxieme_petite_salle2']
};
const stage=document.querySelector('.room-view .stage');
if(stage){
  const thumbs=document.querySelector('.thumbs'),count=document.querySelector('.rv-count');let room='principale',i=0;
  const render=()=>{
    const f=SALONS[room];
    const img=new Image();img.src=IMG+f[i]+'.webp';img.alt=document.querySelector('.room-item.on .serif')?.textContent+' — photo '+(i+1);img.className='in';
    stage.querySelectorAll('img').forEach(o=>{o.classList.add('out');setTimeout(()=>o.remove(),700);});
    stage.appendChild(img);
    count.textContent=`${i+1} / ${f.length}`;
    thumbs.querySelectorAll('button').forEach((t,k)=>t.classList.toggle('on',k===i));
  };
  const loadRoom=r=>{room=r;i=0;
    thumbs.innerHTML=SALONS[r].map((f,k)=>`<button aria-label="Voir la photo ${k+1}"><img src="${IMGS+f}.webp" alt="" loading="lazy" width="640" height="427"></button>`).join('');
    thumbs.querySelectorAll('button').forEach((t,k)=>t.addEventListener('click',()=>{i=k;render();}));
    document.querySelectorAll('.room-item').forEach(b=>b.classList.toggle('on',b.dataset.room===r));render();};
  document.querySelectorAll('.room-item').forEach(b=>b.addEventListener('click',()=>loadRoom(b.dataset.room)));
  document.querySelector('.rv-next').onclick=()=>{i=(i+1)%SALONS[room].length;render();};
  document.querySelector('.rv-prev').onclick=()=>{i=(i-1+SALONS[room].length)%SALONS[room].length;render();};
  loadRoom('principale');
}

// ---------- Catégories de la carte ----------
const catLinks=document.querySelectorAll('.cat-nav a');
if(catLinks.length){
  const so=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){catLinks.forEach(a=>a.classList.toggle('actif',a.getAttribute('href')==='#'+e.target.id));
    const l=document.querySelector('.cat-nav a.actif');if(l){const c=l.parentElement;c.scrollTo({left:l.offsetLeft-c.clientWidth/2+l.offsetWidth/2,behavior:'smooth'});}}}),{rootMargin:'-40% 0px -55% 0px'});
  document.querySelectorAll('.menu-full section').forEach(s=>so.observe(s));
}

// ---------- Apparition douce ----------
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.1});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

// La croix du module Barestho ferme aussi notre panneau
addEventListener('message',e=>{if(e.origin.includes('barestho.com')&&e.data&&e.data.type==='popup')closeResa();});

// ---------- Carnet du chef : le croquis du plat se dessine dans un panneau ----------
(function(){
  const btns=[...document.querySelectorAll('[data-carnet-open]')];if(!btns.length)return;
  const ids=btns.map(b=>b.dataset.carnetOpen);
  const p=document.createElement('div');p.className='carnet-panel';
  p.innerHTML=`<div class="carnet-box" role="dialog" aria-modal="true" aria-label="Croquis du plat"><button class="carnet-x" aria-label="Fermer">×</button><iframe title="Croquis du plat"></iframe>
  <div class="carnet-nav"><button class="cp">← Plat précédent</button><a href="/carnet/">Ouvrir le carnet du chef</a><button class="cn">Plat suivant →</button></div></div>`;
  document.body.appendChild(p);
  const f=p.querySelector('iframe');let i=0;
  const go=k=>{i=(k+ids.length)%ids.length;f.src='/carnet/?embed#'+ids[i];};
  const open=id=>{go(ids.indexOf(id));p.classList.add('open');document.body.style.overflow='hidden';p.querySelector('.carnet-x').focus();};
  const close=()=>{p.classList.remove('open');document.body.style.overflow='';f.src='about:blank';};
  btns.forEach(b=>b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();open(b.dataset.carnetOpen);}));
  document.querySelectorAll('[data-carnet]').forEach(r=>r.addEventListener('click',()=>open(r.dataset.carnet)));
  p.querySelector('.carnet-x').onclick=close;p.querySelector('.cp').onclick=()=>go(i-1);p.querySelector('.cn').onclick=()=>go(i+1);
  p.addEventListener('click',e=>{if(e.target===p)close();});
  addEventListener('keydown',e=>{if(!p.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')go(i+1);if(e.key==='ArrowLeft')go(i-1);});
})();
