// Croquis animés des plats : le dessin se trace, puis les ingrédients s'annotent.
// Chaque croquis : traits (s), lavis de couleur (w), annotations [x,y, xTexte,yTexte, texte].
const CROQUIS={
entrecote:{
  titre:"Entrecôte sélection du jour",d:"350 g, salade et frites",prix:"39 €",
  w:[
    ['#8a4a2c','M168 214c18-30 74-46 128-40 50 6 82 28 80 56-2 30-50 52-110 52-62 0-110-26-98-68z'],
    ['#d9a441','M372 150l14 60 16-2-10-62zM394 142l8 66 15-1-4-66zM414 148l4 60 15 2 2-60zM360 168l22 44 13-6-20-44z'],
    ['#7c9a4f','M120 262c10-18 30-24 46-14-6 16-26 26-46 14zM132 284c16-10 36-6 44 8-14 10-34 8-44-8z'],
    ['#b8793a','M448 262a26 12 0 1 0 52 0a26 12 0 1 0 -52 0z']
  ],
  s:[
    'M70 240c0-62 104-112 232-112s232 50 232 112-104 112-232 112S70 302 70 240z',
    'M104 240c0-48 88-88 198-88s198 40 198 88-88 88-198 88-198-40-198-88z',
    'M168 214c18-30 74-46 128-40 50 6 82 28 80 56-2 30-50 52-110 52-62 0-110-26-98-68z',
    'M178 226c24 6 40 26 34 52',
    'M220 190l-30 40M256 184l-40 56M292 184l-44 64M326 192l-40 62M352 206l-28 46',
    'M372 150l14 60 16-2-10-62zM394 142l8 66 15-1-4-66zM414 148l4 60 15 2 2-60zM360 168l22 44 13-6-20-44z',
    'M120 262c10-18 30-24 46-14-6 16-26 26-46 14zM132 284c16-10 36-6 44 8-14 10-34 8-44-8zM128 262c12-2 24-6 34-12',
    'M448 262a26 12 0 1 0 52 0a26 12 0 1 0 -52 0zM448 262v10c0 8 12 13 26 13s26-5 26-13v-10'
  ],
  a:[[300,226,230,64,'entrecôte maturée, saisie au grill'],[400,170,580,120,'frites maison, double cuisson'],[140,272,60,370,'salade du moment'],[474,270,540,370,'sauce au choix']]
},
brioche:{
  titre:"Brioche perdue à l'ananas confit",d:"Caramel beurre salé, la glace préférée de Laure",prix:"12 €",
  w:[
    ['#d29a4a','M190 176c6-26 40-40 92-40s88 14 94 40l-10 92c-4 10-40 18-84 18s-80-8-86-18z'],
    ['#e8c45a','M392 214l26-10 22 12-26 12zM414 240l24-8 20 12-24 10z'],
    ['#efe2c8','M324 112c26-16 70-14 86 6 10 16-12 30-44 30-34 0-56-20-42-36z'],
    ['#a8642a','M150 300c40-10 70 12 110 4s70-20 110-8 60 18 90 6']
  ],
  s:[
    'M70 246c0-60 104-108 232-108s232 48 232 108-104 108-232 108S70 306 70 246z',
    'M106 246c0-46 88-84 196-84s196 38 196 84-88 84-196 84-196-38-196-84z',
    'M190 176c6-26 40-40 92-40s88 14 94 40l-10 92c-4 10-40 18-84 18s-80-8-86-18z',
    'M190 176c10 14 46 22 92 22s80-8 94-22',
    'M208 196l-6 70M236 202l-4 76M266 204l-2 80M300 204v80M330 200l4 78M356 194l6 70',
    'M392 214l26-10 22 12-26 12zM392 214v10l22 14v-10M414 240l24-8 20 12-24 10zM414 240v10l20 12v-10',
    'M324 112c26-16 70-14 86 6 10 16-12 30-44 30-34 0-56-20-42-36zM334 120c20 4 44 6 66 2',
    'M150 300c40-10 70 12 110 4s70-20 110-8 60 18 90 6'
  ],
  a:[[282,150,150,70,'brioche dorée au beurre'],[420,224,540,170,'ananas confit'],[368,124,470,52,'la glace préférée de Laure'],[250,304,200,384,'caramel beurre salé']]
},
homard:{
  titre:"Ravioles de homard",d:"Sauce bisquée et gambas",prix:"29 €",
  w:[
    ['#c8643c','M150 250c10-44 80-70 152-70s150 26 156 68c4 42-70 70-156 70s-160-26-152-68z'],
    ['#f1dfb8','M190 232c4-30 30-48 58-44 22 4 30 26 22 48-24 10-56 10-80-4zM286 214c8-28 36-42 62-34 20 8 24 30 12 48-26 6-54 2-74-14zM236 280c6-28 34-44 60-38 22 6 28 28 18 46-26 8-56 6-78-8z'],
    ['#e07a52','M380 262c30-14 62-4 70 20 4 14-8 24-20 22M384 276c24-6 44 2 50 16']
  ],
  s:[
    'M60 250c0-66 108-120 242-120s242 54 242 120-108 120-242 120S60 316 60 250z',
    'M118 250c0-42 82-76 184-76s184 34 184 76-82 76-184 76-184-34-184-76z',
    'M190 232c4-30 30-48 58-44 22 4 30 26 22 48-24 10-56 10-80-4z',
    'M196 236c3 4 8 4 10 0s7-4 10 0 8 4 10 0 7-4 10 0 8 4 10 0 7-4 10 0 8 4 10 0',
    'M286 214c8-28 36-42 62-34 20 8 24 30 12 48-26 6-54 2-74-14z',
    'M236 280c6-28 34-44 60-38 22 6 28 28 18 46-26 8-56 6-78-8z',
    'M380 262c30-14 62-4 70 20 4 14-8 24-20 22-8-12-24-18-40-14M392 258l6 14M408 256l2 16M424 262l-2 14M450 282l18 10-4 14-14-6',
    'M170 200c-6-10-2-20 8-22M176 200c4-12 14-16 22-12M340 296c-4-10 2-18 12-18M346 296c6-10 16-12 22-6'
  ],
  a:[[248,210,200,70,'ravioles maison, farce au homard'],[420,270,590,190,'gambas snackées'],[200,300,170,390,'sauce bisquée'],[350,290,480,392,'herbes fraîches']]
}};

(function(){
  const box=document.createElement('div');box.className='croquis';
  box.innerHTML=`<div class="cq-card" role="dialog" aria-modal="true">
    <button class="cq-x" aria-label="Fermer">×</button>
    <p class="label">Le croquis du chef</p>
    <h3 class="cq-t"></h3><p class="cq-d"></p>
    <svg viewBox="0 0 600 420" class="cq-svg">
      <defs><filter id="crayon"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="3.2"/></filter>
      <filter id="lavis"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="3" seed="8" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9"/><feGaussianBlur stdDeviation="1.6"/></filter></defs>
      <g class="cq-w" filter="url(#lavis)"></g><g class="cq-s" filter="url(#crayon)"></g><g class="cq-a"></g>
    </svg>
    <p class="cq-p"></p>
  </div>`;
  document.body.appendChild(box);
  const NS='http://www.w3.org/2000/svg',W=box.querySelector('.cq-w'),S=box.querySelector('.cq-s'),A=box.querySelector('.cq-a');
  const mk=(t,at)=>{const e=document.createElementNS(NS,t);for(const k in at)e.setAttribute(k,at[k]);return e;};
  function open(id){
    const c=CROQUIS[id];if(!c)return;
    box.querySelector('.cq-t').textContent=c.titre;box.querySelector('.cq-d').textContent=c.d;box.querySelector('.cq-p').textContent=c.prix;
    W.innerHTML=S.innerHTML=A.innerHTML='';
    box.classList.add('open');
    let delay=150;
    c.s.forEach(d=>{const p=mk('path',{d,class:'cq-trait'});S.appendChild(p);const L=p.getTotalLength();
      p.style.strokeDasharray=L;p.style.strokeDashoffset=L;const dur=Math.min(900,300+L*.9);
      p.animate([{strokeDashoffset:L},{strokeDashoffset:0}],{duration:dur,delay,fill:'forwards',easing:'ease-in-out'});delay+=dur*.55;});
    c.w.forEach(([col,d],i)=>{const p=mk('path',{d,fill:col,stroke:'none'});p.style.opacity=0;W.appendChild(p);
      p.animate([{opacity:0},{opacity:.42}],{duration:700,delay:delay*.55+i*120,fill:'forwards'});});
    delay+=200;
    c.a.forEach(([x,y,tx,ty,t],i)=>{const g=mk('g',{});
      const l=mk('path',{d:`M${x} ${y}Q${(x+tx)/2+18} ${(y+ty)/2-14} ${tx} ${ty+(ty<y?14:-22)}`,class:'cq-fil'});
      const dot=mk('circle',{cx:x,cy:y,r:3,class:'cq-dot'});
      const tx_=mk('text',{x:tx,y:ty,'text-anchor':tx<120?'start':tx>480?'end':'middle',class:'cq-txt'});tx_.textContent=t;
      g.append(l,dot,tx_);A.appendChild(g);g.style.opacity=0;
      const L=l.getTotalLength();l.style.strokeDasharray=L;l.style.strokeDashoffset=L;
      g.animate([{opacity:0},{opacity:1}],{duration:300,delay:delay+i*450,fill:'forwards'});
      l.animate([{strokeDashoffset:L},{strokeDashoffset:0}],{duration:450,delay:delay+i*450,fill:'forwards'});});
  }
  const close=()=>box.classList.remove('open');
  box.querySelector('.cq-x').onclick=close;box.addEventListener('click',e=>{if(e.target===box)close();});
  addEventListener('keydown',e=>{if(e.key==='Escape')close();});
  document.querySelectorAll('[data-croquis]').forEach(el=>{el.addEventListener('click',()=>open(el.dataset.croquis));
    el.setAttribute('role','button');el.tabIndex=0;el.addEventListener('keydown',e=>{if(e.key==='Enter')open(el.dataset.croquis);});});
})();
