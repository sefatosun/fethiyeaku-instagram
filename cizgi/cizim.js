// ---------- yardımcılar
const INK='#2a1a17';let uid=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},ar=(t,a,b)=>sm((t-a)/(b-a));
const bk=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const mix=(a,b,k)=>a+(b-a)*k, S=Math.sin, PI=Math.PI;
function kar(h,k){const n=parseInt(h.slice(1),16);let r=n>>16,g=n>>8&255,b=n&255;const m=k<0?[40,15,35]:[255,240,205],q=Math.abs(k);
  return '#'+[r,g,b].map((v,i)=>Math.round(v+(m[i]-v)*q).toString(16).padStart(2,'0')).join('')}
// gölgeli, konturlu şekil
function P(d,f,o={}){const w=o.w??8,sx=o.sx??-12,sy=o.sy??-10,id='c'+(uid++);
  if(o.duz)return `<path d="${d}" fill="${f}" ${w?`stroke="${INK}" stroke-width="${w}"`:''} stroke-linejoin="round" stroke-linecap="round"/>`;
  return `<clipPath id="${id}"><path d="${d}"/></clipPath><g clip-path="url(#${id})"><path d="${d}" fill="${kar(f,o.g??-.24)}"/><path d="${d}" fill="${f}" transform="translate(${sx},${sy})" stroke="${f}" stroke-width="3"/>${o.ic||''}</g><path d="${d}" fill="none" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round"/>`}
const el=(x,y,a,b=a)=>`M${x-a},${y}a${a},${b} 0 1,0 ${2*a},0a${a},${b} 0 1,0 ${-2*a},0Z`;
const rr=(x,y,w,h,r)=>`M${x+r},${y}h${w-2*r}q${r},0 ${r},${r}v${h-2*r}q0,${r} ${-r},${r}h${-(w-2*r)}q${-r},0 ${-r},${-r}v${-(h-2*r)}q0,${-r} ${r},${-r}Z`;
const L=(d,c=INK,w=7,x='')=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const G=(tr,ic,x='')=>`<g transform="${tr}" ${x}>${ic}</g>`;
const R=(x,y,w,h,f,o=1)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${f}" opacity="${o}"/>`;
const T=(x,y,s,sz,f='#2a1a17',x2='')=>`<text x="${x}" y="${y}" font-family="Montserrat" font-weight="800" font-size="${sz}" fill="${f}" text-anchor="middle" ${x2}>${s}</text>`;
const uzuv=(d,f,w)=>L(d,INK,w+15)+L(d,kar(f,-.2),w)+L(d,f,w-16,'transform="translate(-4,-5)"');
const parla=(x,y,r,c,o)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="url(#pr_${c})" opacity="${o}"/>`;

// ---------- el
function el_(x,y,rot,f,tip='yumruk',s=1){let i;
  if(tip=='bas')i=P('M-34,30C-46,0 -36,-26 0,-30C36,-26 44,4 32,32C14,46 -18,46 -34,30Z',f,{w:7})+P('M-22,-22C-34,-50 -30,-86 -12,-88C8,-88 8,-50 6,-26Z',f,{w:7,sx:-6})+L('M8,-8h24M10,8h24M8,22h20',INK,5);
  else if(tip=='acik')i=[-38,-13,12,36].map((a,k)=>G(`rotate(${a})`,P('M-11,-24C-12,-60 -10,-82 0,-82C11,-82 13,-60 11,-24Z',f,{w:7,sx:-4}))).join('')+G('rotate(72)',P('M-11,-20C-12,-46 -9,-62 0,-62C10,-62 12,-46 11,-20Z',f,{w:7}))+`<path d="${el(0,0,33,34)}" fill="${f}"/>`+L('M-28,-18C-40,10 -26,34 0,34C26,34 36,10 30,-8',INK,7);
  else i=P('M-34,0C-36,-28 -18,-36 0,-35C24,-35 38,-22 36,2C34,28 18,36 0,36C-20,36 -33,24 -34,0Z',f,{w:7})+L('M-10,-31v20M8,-32v20M23,-24v15',INK,5);
  return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,i)}

// ---------- yüz
function goz(x,y,o,i){const a=34,b=40*(o.buyuk||1),id='g'+(uid++),kp=o.kirp??0;
  return `<clipPath id="${id}"><path d="${el(x,y,a,b)}"/></clipPath><path d="${el(x,y,a,b)}" fill="#fffaf0"/><g clip-path="url(#${id})">
  <circle cx="${x+(o.bx||0)}" cy="${y+(o.by||0)}" r="${o.kucuk?11:17}" fill="#1c1210"/><circle cx="${x+(o.bx||0)-5}" cy="${y+(o.by||0)-7}" r="5.5" fill="#fff"/>
  <rect x="${x-a-6}" y="${y-b-6}" width="${2*a+12}" height="${6+2*b*kp}" fill="${o.ten}" stroke="${INK}" stroke-width="6"/></g>${L(el(x,y,a,b),INK,6.5)}`}
function agiz(tip,a,y){
  if(tip=='konus'){const h=8+a*46,w=40-a*6,id='m'+(uid++),d=`M${-w},${y}Q0,${y-10-a*6} ${w},${y}Q${w*.8},${y+h} 0,${y+h}Q${-w*.8},${y+h} ${-w},${y}Z`;
    return `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#5d1a1d"/><g clip-path="url(#${id})"><rect x="-50" y="${y-20}" width="100" height="${22+a*8}" fill="#fff6e6"/><ellipse cx="0" cy="${y+h+6}" rx="28" ry="${a*24}" fill="#d9605c"/></g>`+L(d,INK,6.5)}
  if(tip=='gul'){const d=`M-54,${y-6}Q0,${y+8} 54,${y-6}Q44,${y+52} 0,${y+54}Q-44,${y+52} -54,${y-6}Z`,id='m'+(uid++);
    return `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="#5d1a1d"/><g clip-path="url(#${id})"><path d="M-60,${y-12}h120v26q-60,16 -120,0Z" fill="#fff6e6"/><ellipse cx="0" cy="${y+56}" rx="30" ry="18" fill="#d9605c"/></g>`+L(d,INK,6.5)}
  if(tip=='o')return P(el(0,y+16,18+a*6,24+a*10),'#5d1a1d',{duz:1,w:6.5});
  if(tip=='uzgun')return L(`M-36,${y+22}Q0,${y-10} 36,${y+22}`,INK,7);
  if(tip=='dis')return P(`M-46,${y}Q0,${y-8} 46,${y}L42,${y+30}Q0,${y+38} -42,${y+30}Z`,'#fff6e6',{duz:1,w:6.5})+L(`M-44,${y+15}Q0,${y+20} 44,${y+15}M-22,${y-2}v34M0,${y-3}v36M22,${y-2}v34`,INK,4);
  return L(`M-38,${y}Q0,${y+28} 38,${y}`,INK,7)}
const kirpma=t=>{const k=((t+.7)%2.7);return k<.16?S(k/.16*PI):0};

// ---------- MÜŞTERİ (kıvırcık saç, gözlük, hardal kazak)
function musteri(o){const t=o.t,ten='#e9b48c',kz=o.renk||'#d9962c';
  const sac='M-128,20C-160,-10 -156,-60 -128,-74C-140,-118 -98,-152 -64,-140C-48,-178 4,-182 24,-154C58,-178 108,-156 108,-118C148,-108 160,-54 134,-26C146,-4 140,18 126,28L104,-20C96,-60 60,-84 0,-84C-60,-84 -98,-58 -104,-16Z';
  const kas=o.kas||[0,0];
  const bas=G(`rotate(${o.rot||0},0,130)`,
    P(el(-124,24,26,34),ten)+P(el(124,24,26,34),ten)+
    P('M-118,-30C-118,-110 -70,-132 0,-132C70,-132 118,-110 118,-30C122,60 104,150 0,156C-104,150 -122,60 -118,-30Z',ten,{sx:-16,ic:`<circle cx="-72" cy="70" r="46" fill="url(#yanak)"/><circle cx="72" cy="70" r="46" fill="url(#yanak)"/>`})+
    goz(-48,4,{...o,ten,kirp:Math.max(o.kapak||0,kirpma(t))})+goz(48,4,{...o,ten,kirp:Math.max(o.kapak||0,kirpma(t))})+
    L(el(-48,4,50,52),'#20303f',9)+L(el(48,4,50,52),'#20303f',9)+L('M-4,-4Q0,-10 4,-4M-98,-4L-118,-12M98,-4L118,-12','#20303f',9)+
    L('M-40,-40Q-60,-30 -72,-16','#ffffff',6,'opacity=".55"')+
    P('M-14,38C-22,62 -20,76 0,78C22,76 22,60 12,38','#e29b74',{w:6.5})+agiz(o.agiz,o.ac||0,100)+
    P(sac,'#7a3f22',{sx:-10,sy:-14,ic:L('M-90,-90q20,-26 44,-6M-20,-130q26,-14 40,12M50,-110q30,-10 38,18M-120,-30q8,-22 26,-18M96,-60q22,2 20,24','#4c2413',6)})+
    G(`translate(0,${kas[0]})`,L(`M-82,${-58+kas[1]}Q-50,${-74} -20,${-58-kas[1]}M82,${-58+kas[1]}Q50,-74 20,${-58-kas[1]}`,'#4c2413',14))+
    (o.bere?bere(0,-52,1.12,o.bere):'')+
    (o.ter?P(`M112,${-60+o.ter*50}q-16,28 0,34q16,-6 0,-34Z`,'#8fd3ec',{w:5}):''));
  const gv=P('M-42,120h84v80h-84Z','#d99c74')+P('M-70,176C-150,190 -206,226 -216,320L-228,760H228L216,320C206,226 150,190 70,176Q0,226 -70,176Z',kz,{sx:-22,
     ic:[0,1,2].map(i=>`<path d="M-240,${360+i*96}q30,-26 60,0t60,0t60,0t60,0t60,0t60,0t60,0t60,0" fill="none" stroke="#fff0cf" stroke-width="15" opacity=".8"/>`).join('')})+P('M-78,170Q0,236 78,170L70,204Q0,264 -70,204Z','#f3e6c8',{w:7});
  return (o.arka||'')+gv+(o.atki?atki(0,196,1,o.atki,t):'')+bas+(o.on||'')}

// ---------- USTA (kasket, kır sakal, lacivert tulum)
function usta(o){const t=o.t,ten='#d79a70';const kas=o.kas||[0,0];
  const bas=G(`rotate(${o.rot||0},0,130)`,
    P(el(-122,20,25,33),ten)+P(el(122,20,25,33),ten)+
    P('M-116,-30C-116,-100 -70,-120 0,-120C70,-120 116,-100 116,-30C120,60 100,130 0,140C-100,130 -120,60 -116,-30Z',ten,{sx:-16})+
    P('M-120,18C-104,40 -96,62 -66,66C-40,60 -24,58 0,64C24,58 40,60 66,66C96,62 104,40 120,18C140,96 112,196 0,212C-112,196 -140,96 -120,18Z',(o.sakal||'#ddd8cf'),{sx:-14,ic:L('M-84,110q8,34 30,50M-40,150q12,26 28,32M84,110q-8,34 -30,50M40,150q-8,24 -22,30','#a59f97',6)})+
    agiz(o.agiz,o.ac||0,100)+
    P('M0,72C-22,62 -58,62 -78,92C-50,104 -20,100 0,88C20,100 50,104 78,92C58,62 22,62 0,72Z',o.sakal?kar(o.sakal,.12):'#f1ede4',{w:7,sx:-4,sy:-6})+
    goz(-46,2,{...o,ten,kirp:Math.max(o.kapak||0,kirpma(t+1))})+goz(46,2,{...o,ten,kirp:Math.max(o.kapak||0,kirpma(t+1))})+
    P('M-18,28C-34,52 -28,76 0,78C28,76 34,52 18,28','#cb7f58',{w:6.5})+
    G(`translate(0,${kas[0]})`,P(`M-88,${-46+kas[1]}C-70,-70 -36,-66 -14,${-48-kas[1]}C-34,-42 -64,-36 -88,${-46+kas[1]}Z`,(o.sakal||'#ddd8cf'),{w:6,sx:-2,sy:-4})+P(`M88,${-46+kas[1]}C70,-70 36,-66 14,${-48-kas[1]}C34,-42 64,-36 88,${-46+kas[1]}Z`,(o.sakal||'#ddd8cf'),{w:6,sx:-2,sy:-4}))+
    P('M-128,-62C-136,-150 -70,-192 0,-192C70,-192 136,-150 128,-62C60,-86 -60,-86 -128,-62Z','#e2752a',{sx:-14,sy:-8,ic:L('M0,-196V-80','#b4521a',5)})+
    P('M-138,-58C-70,-96 70,-96 138,-58C150,-40 120,-36 100,-44C50,-62 -50,-62 -100,-44C-120,-36 -150,-40 -138,-58Z','#b4521a',{w:7})+
    P(el(0,-130,32),'#fff3da',{w:6,sx:-3,sy:-3})+P('M6,-152L-14,-126H-2L-6,-108L15,-134H3Z','#e2752a',{duz:1,w:0}));
  const gv=P('M-46,110h92v90h-92Z','#c58a60')+P('M-74,176C-160,190 -222,226 -232,320L-240,760H240L232,320C222,226 160,190 74,176Q0,236 -74,176Z','#efe0bd',{sx:-22,ic:[...Array(9)].map((_,i)=>`<path d="M${-220+i*55},160V800" stroke="#c9713a" stroke-width="7" opacity=".55"/>`).join('')+[...Array(9)].map((_,i)=>`<path d="M-240,${210+i*55}H240" stroke="#c9713a" stroke-width="7" opacity=".45"/>`).join('')})+
    P('M-130,350Q0,330 130,350L150,480L170,760H-170L-150,480Z','#2c4a6b',{sx:-18})+P('M-126,360L-150,190L-104,180L-80,356Z','#2c4a6b')+P('M126,360L150,190L104,180L80,356Z','#2c4a6b')+
    P(el(-102,364,14),'#e8b23c',{w:5})+P(el(102,364,14),'#e8b23c',{w:5})+P(rr(-70,430,140,100,16),'#35587e',{w:6})+T(0,476,'FETHİYE',27,'#f3e2b8')+T(0,512,'AKÜ',36,'#ffb35c');
  return (o.arka||'')+gv+bas+(o.on||'')}

// ---------- AKÜ
function aku(o){const t=o.t,k=o.guc??1,c=k<.35?'#59616e':'#3c4a63';const e=o.ez||0;
  const y=e*30;return G(`translate(0,${y}) scale(${1+e*.05},${1-e*.09}) rotate(${o.rot||0})`,
   (o.ayak===0?'':uzuv('M-80,170V232',c,24)+uzuv('M80,170V232',c,24)+P('M-126,250Q-120,220 -80,224Q-50,226 -52,252Z','#e2752a')+P('M52,252Q50,226 80,224Q120,220 126,250Z','#e2752a'))+
   (o.arka||'')+
   P(rr(-130,-222,64,50,10),'#c23a2e',{w:7})+P(rr(66,-222,64,50,10),'#2b2b33',{w:7})+T(-98,-184,'+',50,'#fff0d8')+T(98,-186,'−',50,'#fff0d8')+
   P(rr(-190,-180,380,56,16),kar(c,-.15))+P(rr(-176,-128,352,312,22),c,{sx:-20,ic:`<rect x="-180" y="96" width="360" height="52" fill="#e2752a"/>`+T(0,138,'12V',48,'#fff0d8')})+
   goz(-58,-44,{bx:o.bx||0,by:o.by||0,ten:kar(c,.08),kirp:Math.max(o.kapak||0,kirpma(t+.3)),kucuk:o.kucuk})+goz(58,-44,{bx:o.bx||0,by:o.by||0,ten:kar(c,.08),kirp:Math.max(o.kapak||0,kirpma(t+.3)),kucuk:o.kucuk})+
   `<circle cx="-112" cy="24" r="34" fill="url(#yanak)"/><circle cx="112" cy="24" r="34" fill="url(#yanak)"/>`+
   L(`M-90,${-100-(o.kas||0)}Q-58,${-112} -30,${-100+(o.kas||0)}M90,${-100-(o.kas||0)}Q58,-112 30,${-100+(o.kas||0)}`,INK,11)+agiz(o.agiz,o.ac||0,24)+(o.bere?bere(0,-150,1.02,o.bere):'')+(o.atki?atki(0,84,1.36,o.atki,t):'')+(o.on||''))}

// ---------- ARABA (sağa bakar)
function araba(o){const c=o.c;const tk=x=>G(`translate(${x},100)`,P(el(0,0,70),'#2f2a2d',{w:9})+P(el(0,0,40),'#d8cdb8',{w:7})+G(`rotate(${o.w||0})`,L('M0,-30V30M-30,0H30','#8d8272',9))+P(el(0,0,11),'#8d8272',{duz:1,w:5}));
  const id='d'+(uid++),fw='M5,-78L5,-180L55,-180C110,-175 145,-135 185,-78Z';
  return (o.kaput?P('M196,-84L150,-268Q160,-286 178,-274L240,-86Z',c):'')+
  P('M-380,60C-392,-20 -362,-52 -300,-62L-232,-72C-192,-172 -150,-208 -60,-210L60,-210C132,-206 172,-152 222,-82L322,-64C378,-52 394,-10 390,60L390,84Q390,102 370,102L-366,102Q-386,100 -380,60Z',c,{sx:-8,sy:-26,ic:`<path d="M-400,20H400" stroke="${kar(c,-.3)}" stroke-width="7"/><path d="M-160,-196Q-60,-204 40,-198" stroke="#fff" stroke-width="9" opacity=".35" stroke-linecap="round"/>`})+
  P('M-206,-78C-176,-150 -146,-178 -66,-180L-22,-180V-78Z',o.cam||'#a9d3d2',{w:7})+
  `<clipPath id="${id}"><path d="${fw}"/></clipPath><path d="${fw}" fill="${o.cam||'#a9d3d2'}"/><g clip-path="url(#${id})">${o.sofor?G('translate(66,-104) scale(.36)',o.sofor):''}<path d="M20,-60L90,-190H120L50,-60Z" fill="#fff" opacity=".25"/></g>`+L(fw,INK,7)+
  L('M-8,-76V84M-60,-44h34',INK,6)+P('M346,-44Q386,-36 386,6L350,2Q336,-20 346,-44Z',o.far?'#fff2a8':'#f3e9cf',{w:7})+P('M-376,-30h30v44h-36Z','#c23a2e',{w:6})+P(rr(-392,58,60,26,10),'#d8cdb8',{w:6})+P(rr(336,58,60,26,10),'#d8cdb8',{w:6})+tk(-236)+tk(236)}
const maske=(x,y,s,a)=>G(`translate(${x},${y}) scale(${s})`,P('M8,-40L-24,6H-4L-12,42L26,-10H6Z','#ffd23f',{w:7}),`opacity="${a}"`);
function bulut(x,y,s,o=1){return G(`translate(${x},${y}) scale(${s})`,'<path d="M-120,30C-160,30 -160,-20 -118,-22C-112,-62 -56,-72 -36,-44C-10,-84 60,-74 66,-32C116,-40 132,28 90,30Z" fill="#fff6e2"/>',`opacity="${o}"`)}
function patla(x,y,r,k,c='#ffe08a'){let s='';for(let i=0;i<11;i++){const a=i/11*2*PI;s+=L(`M${x+Math.cos(a)*r*(.55+.4*k)},${y+S(a)*r*(.55+.4*k)}L${x+Math.cos(a)*r*(.75+.6*k)},${y+S(a)*r*(.75+.6*k)}`,c,13)}return `<g opacity="${1-k}">${s}</g>`}

function bere(x,y,s,c){return G(`translate(${x},${y}) scale(${s})`,P('M-122,0C-126,-100 -64,-134 0,-134C64,-134 126,-100 122,0Z',c,{sx:-14,ic:[-80,-40,0,40,80].map(i=>`<path d="M${i},-150Q${i*1.25},-60 ${i*1.3},20" fill="none" stroke="${kar(c,-.22)}" stroke-width="7"/>`).join('')})+P(rr(-136,-26,272,54,24),'#f3e6c8',{ic:[...Array(8)].map((_,i)=>`<path d="M${-110+i*32},-30v64" stroke="#cdb98d" stroke-width="6"/>`).join('')})+P(el(0,-146,34),'#f3e6c8'))}
function atki(x,y,s,c,t){return G(`translate(${x},${y}) scale(${s})`,P(`M50,10L${96+S(t*5)*8},150L${40+S(t*5)*8},160L14,20Z`,kar(c,-.1),{ic:`<path d="M0,84l120,-14M0,120l120,-14" stroke="#f3e6c8" stroke-width="12"/>`})+P('M-116,-28Q0,24 116,-28Q136,10 112,38Q0,84 -112,38Q-136,10 -116,-28Z',c,{ic:'<path d="M-70,-20v80M-20,-10v80M30,-10v80M80,-24v80" stroke="#f3e6c8" stroke-width="12"/>'}))}
function yagis(t,n,h,o=1){let s='';for(let i=0;i<n;i++){const v=260+(i*53)%260,x=((i*173+t*h*(1+(i%4)*.2))%1240+1240)%1240-80,y=(i*331+t*v)%2000-40;s+=`<circle cx="${x+S(t*2+i)*18}" cy="${y}" r="${5+(i*7)%9}" fill="#fffaf0"/>`}return `<g opacity="${o}">${s}</g>`}
const buhar=(x,y,t)=>[0,1,2].map(i=>{const k=(t*.8+i/3)%1;return `<circle cx="${x+k*110}" cy="${y-k*50}" r="${14+k*34}" fill="#fffaf0" opacity="${.55*(1-k)}"/>`}).join('');
const BY=(x,y,s,f='#fff8ec',z=110,k=1,rot=0)=>`<g transform="translate(${x},${y}) rotate(${rot}) scale(${k})"><text text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="${z}" fill="${f}" stroke="#2a1214" stroke-width="${z*.22}" paint-order="stroke" stroke-linejoin="round">${s}</text></g>`;

const kot=P('M-190,720H190L176,1300H30L0,860L-30,1300H-176Z','#38506b',{duz:1});
const kotU=kot.replace('#38506b','#2c4a6b');
