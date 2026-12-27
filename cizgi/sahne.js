let SURE=22.2,SORU=['Başına','geldi mi?'],SONT=19.8;
const AC=t=>{const v=window.ZARF||[];return cl(v[Math.floor(t*30)]||0)};
// ---- 1 gece sokak
function s1(t){const u=t/2;let y='';for(let i=0;i<26;i++)y+=`<circle cx="${(i*397)%1080}" cy="${(i*211)%620+40}" r="${2+i%3}" fill="#ffeebc" opacity="${.4+.5*Math.abs(S(t*2+i))}"/>`;
 const yx=mix(560,815,cl(u*1.05)),yur=S(t*11);
 const adam=G(`translate(${yx},${1030+Math.abs(yur)*-9}) scale(.52)`,
   uzuv(`M-40,690L${-40-yur*60},830L${-40-yur*95},950`,'#38506b',62)+uzuv(`M40,690L${40+yur*60},830L${40+yur*95},950`,'#38506b',62)+
   musteri({t,agiz:'o',ac:.1,bx:12,by:-4,kapak:.25,rot:S(t*5)*4,on:uzuv(`M200,290Q270,${430} ${230+yur*50},530`,'#d9962c',62)+el_(230+yur*50,560,0,'#e9b48c')+uzuv(`M-200,290Q-260,430 ${-220-yur*50},530`,'#d9962c',62)+el_(-220-yur*50,560,0,'#e9b48c')}));
 const nota=[0,1].map(i=>{const k=((t*.9+i*.5)%1);return T(yx+90+k*60,950-k*130,'♪',70,'#ffeebc',`opacity="${S(k*PI)}"`)}).join('');
 return R(0,0,1080,1920,'url(#gGece)')+y+parla(210,300,260,'ay',.7)+P(el(210,300,74),'#ffeebc',{w:0,ic:'<circle cx="190" cy="285" r="14" fill="#e6cd8c"/><circle cx="236" cy="322" r="10" fill="#e6cd8c"/>'})+
 '<path d="M0,900L130,760L260,880L380,720L560,900L700,790L1080,960V1300H0Z" fill="#1c2748"/>'+
 P('M560,1330V700L820,520L1100,700V1330Z','#7d5a6a',{sx:-20,ic:[...Array(8)].map((_,i)=>`<path d="M540,${760+i*74}H1100" stroke="#5f4256" stroke-width="5"/>`).join('')})+P('M520,730L820,500L1120,730L1120,670L820,430L520,670Z','#8f3a34')+
 parla(660,860,200,'sari',.6)+P(rr(600,790,130,150,10),'#ffd97a')+L('M665,790V940M600,865H730',INK,7)+
 P('M850,1330V880H1010V1330Z',t>1.75?'#5b3423':'#ffcf6b',{w:9})+(t>1.75?P(el(985,1110,9),'#e8b23c',{w:4}):'')+
 '<rect y="1320" width="1080" height="600" fill="#2b2f4e"/><rect y="1320" width="1080" height="26" fill="#454a70"/>'+[0,1,2,3].map(i=>R(i*330-40,1600,190,18,'#8c8fae',.6)).join('')+
 (t<1.75?adam+nota:'')+
 G('translate(330,1400) scale(.86)',araba({c:'#c5442f',far:1,cam:'#38466e'}))+
 `<path d="M665,1370L1180,1230V1640L665,1420Z" fill="url(#gFar)" opacity="${.75+.08*S(t*9)}"/>`+parla(662,1385,130,'sari',1)}
// ---- 2a kontak
function s2a(t){const lt=t-2,cv=lt>.35?(lt%.55<.16?1:.55):0,ti=(lt>.35&&lt%.55<.2)?1:0;
 const g=(x,r,a)=>P(el(x,560,r),'#f5e8cc',{w:10,sx:-8})+[...Array(9)].map((_,i)=>{const q=(-210+i*30)*PI/180;return L(`M${x+Math.cos(q)*r*.74},${560+S(q)*r*.74}L${x+Math.cos(q)*r*.88},${560+S(q)*r*.88}`,INK,6)}).join('')+L(`M${x},560L${x+Math.cos(a)*r*.68},${560+S(a)*r*.68}`,'#c5442f',12)+P(el(x,560,16),INK,{duz:1,w:0});
 return R(0,0,1080,1920,'#3f6f73')+P('M-20,250Q540,90 1100,250V1960H-20Z','#355d64',{sx:0,sy:-26})+P('M90,420Q540,240 990,420V760Q540,830 90,760Z','#27343f',{sx:0,sy:16})+
 g(310,150,-210*PI/180+ti*.35)+g(770,150,-210*PI/180+ti*.12)+
 G(`translate(540,${640})`,P(rr(-52,-40,104,76,10),ti?'#ff5a3c':'#6d2c26',{w:7})+T(0,18,'+  −',44,'#fff0d8')+P(rr(-40,-56,24,18,4),'#6d2c26',{w:5})+P(rr(16,-56,24,18,4),'#6d2c26',{w:5}))+(ti?parla(540,640,170,'kir',.8):'')+
 G('translate(540,1010)',P(el(0,0,170),'#9fb0a8',{sx:-14})+P(el(0,0,120),'#d8cdb8',{sx:-10})+T(-190,-110,'OFF',38,'#fff0d8')+T(190,-110,'ON',38,'#fff0d8')+
  G(`rotate(${cv*52+ti*S(t*90)*4})`,P(rr(-17,-70,34,140,8),'#7b8078')+P('M-70,60C-84,20 -40,-30 0,-30C40,-30 84,20 70,60C64,150 -64,150 -70,60Z','#26333d')+P(el(0,96,18),'#e2752a',{w:6})))+
 G(`rotate(${cv*30},540,1010)`,uzuv('M700,1700Q690,1420 630,1200','#d9962c',150)+el_(600,1120,-24,'#e9b48c','yumruk',2.5)+uzuv('M530,1130Q505,1070 512,1020','#e9b48c',46))+
 (ti?G(`rotate(-10,250,880) translate(${S(t*80)*5},0)`,T(250,900,'TIK!',150,'#ffd23f',`stroke="${INK}" stroke-width="20" paint-order="stroke" stroke-linejoin="round"`)):'')}
// ---- 2b şok
function s2b(t){const lt=t-3.15,k=ar(lt,.45,.62),sar=k?S(t*60)*4*(1-ar(lt,.7,1.2)):0;
 const z=1+.16*k;
 return G(`translate(540,900) scale(${z}) translate(-540,-900)`,R(-200,-200,1500,2300,'url(#gSabah)')+parla(840,420,330,'sari',.8)+P(el(840,430,66),'#fff0b0',{w:0})+bulut(260+lt*20,380,1.1)+'<path d="M-100,820Q200,640 500,800T1200,740V1300H-100Z" fill="#7fae7c"/>'+
 P('M-100,-160H1200V210Q540,120 -100,210Z','#5a3a36')+P('M-160,150L90,170L10,1300H-160Z','#5a3a36')+P('M1240,150L990,170L1070,1300H1240Z','#5a3a36')+
 P(rr(400,560,290,150,50),'#7b4a3c')+P(rr(330,690,430,760,90),'#7b4a3c')+
 P(rr(400,175,290,90,34),'#26333d')+P(rr(418,190,254,58,22),'#a9d3d2',{w:5})+
 G(`translate(${545+sar},880) scale(1.42)`,musteri({t,agiz:k?'dis':'uzgun',kapak:k?0:.45,buyuk:1+.22*k,kucuk:k>.5,by:k?0:8,kas:k?[-22,-6]:[0,6],rot:k?0:S(t*3)*3,ter:k?ar(lt,.6,1.5):0}))+
 P('M-100,1370Q540,1230 1200,1370V2200H-100Z','#355d64',{sy:14,sx:0})+L('M250,1560A300,250 0 0 1 830,1560',INK,72)+L('M250,1560A300,250 0 0 1 830,1560','#26333d',54)+
 el_(330,1400,-30+sar,'#e9b48c','yumruk',1.8)+el_(750,1400,30-sar,'#e9b48c','yumruk',1.8))+(k?patla(545,820,520,ar(lt,.45,1),'#fff0b0'):'')}
// ---- 3 usta
const duvar=()=>R(0,0,1080,1920,'#d9a85a')+R(0,860,1080,1100,'#4f8078')+R(0,846,1080,30,'#f0dfb4')+[...Array(40)].map((_,i)=>`<path d="M${(i%8)*150+((i>>3)%2)*75},${900+(i>>3)*110}h150v110h-150Z" fill="none" stroke="#416b66" stroke-width="5"/>`).join('');
function pano(){return P(rr(60,300,420,380,16),'#a56a3b',{ic:[...Array(30)].map((_,i)=>`<circle cx="${100+(i%6)*68}" cy="${340+(i/6|0)*70}" r="5" fill="#6d4124"/>`).join('')})+
 G('translate(150,470) rotate(20)',P('M-16,-60V80Q0,100 16,80V-60L34,-84L22,-118L10,-92H-10L-22,-118L-34,-84Z','#b9c4c0',{w:7}))+G('translate(270,480) rotate(-12)',P(rr(-13,-20,26,130,12),'#c5442f',{w:7})+P(rr(-8,-110,16,92,5),'#b9c4c0',{w:6}))+G('translate(390,460)',P(rr(-12,-40,24,150,8),'#c98a4b',{w:7})+P(rr(-52,-88,104,54,10),'#7f8a88',{w:7}))}
function raf(){return P(rr(600,640,440,26,6),'#7b4a2c')+[['#3c4a63',620],['#c5442f',765],['#3f7f73',910]].map(([c,x])=>P(rr(x,524,118,112,12),c)+P(rr(x-6,506,130,28,8),kar(c,-.2),{w:7})+P(rr(x+14,488,26,20,5),'#c23a2e',{w:5})+P(rr(x+78,488,26,20,5),'#2b2b33',{w:5})+R(x+6,580,106,24,'#f3e2b8')).join('')}
function s3(t){const lt=t-4.7,k=bk(lt/.35);
 return duvar()+pano()+raf()+G(`translate(540,${mix(1700,900,k)}) scale(1.42)`,usta({t,agiz:'konus',ac:AC(t),kas:[-6,-6],rot:S(t*4)*3,
  arka:uzuv('M-220,300Q-330,470 -300,640','#efe0bd',80),on:uzuv('M215,310Q330,400 300,210','#efe0bd',80)+el_(298,130,8+S(t*16)*10,'#d79a70','acik',1.35)}))}
// ---- 4a takviye geniş
function s4a(t){const lt=t-5.6;const kab=(d,c,f)=>L(d,INK,26)+L(d,c,15)+[0,1,2].map(i=>`<circle r="13" fill="#fff2a8" stroke="${INK}" stroke-width="5"><animateMotion/></circle>`).slice(0,0).join('')+L(d,'#fff2a8',9,`stroke-dasharray="26 74" stroke-dashoffset="${-lt*330}" opacity=".95"`);
 return R(0,0,1080,1920,'url(#gGun)')+parla(880,330,300,'sari',.8)+P(el(880,340,62),'#fff0b0',{w:0})+bulut(230+lt*18,370,1.2)+bulut(620+lt*12,250,.8,.8)+
 '<path d="M0,900Q200,700 420,860T820,800T1100,880V1400H0Z" fill="#6fa27a"/><path d="M0,980Q300,840 560,960T1100,940V1400H0Z" fill="#558a68"/>'+
 G('translate(540,690) scale(.8)',usta({t,agiz:'konus',ac:AC(t),bx:S(t*2)*8,by:8,rot:S(t*3)*3}))+P('M330,1190V1010Q540,985 750,1010V1190Z','#7b8f88')+
 R(0,1170,1080,760,'#8a7d7a')+R(0,1170,1080,24,'#cdbfa8')+
 G(`translate(${mix(130,232,sm(lt/.35))},1130) scale(.68)`,araba({c:'#3f8f86',kaput:1}))+
 G('translate(848,1130) scale(-.68,.68)',araba({c:'#c5442f',kaput:1}))+
 kab('M385,1050C440,1240 640,1240 695,1050','#d63a2c')+kab('M400,1080C470,1350 610,1350 676,1096','#23252c')+
 [[385,1040],[695,1040]].map(([x,y])=>P(rr(x-20,y-26,40,52,8),'#d63a2c',{w:7})).join('')+[[402,1084],[676,1096]].map(([x,y])=>P(rr(x-18,y-22,36,46,8),'#23252c',{w:7})).join('')+
 (S(t*22)>.2?maske(695,960,.9,1)+maske(385,965,.7,1):'')}
// ---- 4b akü canlanıyor
function s4b(t){const lt=t-6.95,g=ar(lt,.3,1.35),can=lt>1.05,z=can?Math.max(0,1-(lt-1.05)*1.2):0;
 const s=S(t*70)*(can?5*z:g*4);
 return R(0,0,1080,1920,'#34474f')+[...Array(7)].map((_,i)=>L(`M${-40+i*190},-20V1960`,'#2b3b43',26)).join('')+P('M-40,-40H1120V300Q540,430 -40,300Z','#c5442f',{sy:-20,sx:0})+
 P(rr(-40,1240,1160,760,40),'#4b5f66')+P(rr(190,1190,700,90,26),'#26333d')+
 P(rr(40,980,150,280,24),'#5c7278')+P(el(115,960,54,26),'#e8b23c')+
 parla(540,900,560,'sari',g*.75)+
 G(`translate(${540+s},${940-(can?Math.abs(S((lt-1.05)*12))*14*z:0)}) scale(1.34)`,aku({t,ayak:0,guc:g,ez:can?0:.8*(1-g),kapak:can?0:mix(.72,.3,g),by:can?-4:10,kas:can?-2:-9,agiz:can?'gul':'uzgun'}))+
 G(`translate(${mix(1300,842,bk(lt/.4))},1335)`,P(rr(-170,-120,340,240,40),'#e2752a',{sx:-20})+P(rr(-120,-76,240,90,16),'#26333d')+[0,1,2,3].map(i=>P(rr(-104+i*54,-60,44,58,8),i/4<g?'#8fdc7a':'#40505a',{w:5})).join('')+T(22,88,'JUMP STARTER',32,'#fff3da')+P(rr(-60,-160,120,46,20),'#26333d'))+
 L('M700,1310C500,1420 250,1300 396,670',INK,38)+L('M700,1310C500,1420 250,1300 396,670','#d63a2c',24)+L('M700,1310C500,1420 250,1300 396,670','#fff2a8',9,`stroke-dasharray="30 80" stroke-dashoffset="${-lt*420}"`)+P('M360,690L372,600H420L432,690Q396,714 360,690Z','#d63a2c')+
 L('M720,1390C600,1500 170,1480 118,1290',INK,38)+L('M720,1390C600,1500 170,1480 118,1290','#23252c',24)+P('M84,1300L94,1216H140L152,1300Q118,1322 84,1300Z','#23252c')+
 (can?patla(540,860,560,ar(lt,1.05,1.6)):'')}
// ---- 5 yol
function s5(t){const lt=t-9.1,kisa=t>10.55,l2=t-10.55,v=kisa?mix(420,0,sm(l2/.7)):900,x=kisa?(l2<.7?420*l2-300*l2*l2:147):lt*900;
 let dag='';const w=(k,m)=>-((x*k)%m);
 const d1=w(.12,1080),d2=w(.35,900);
 const ag=[...Array(4)].map((_,i)=>{const q=((i*420-x*.75)%1680+1680)%1680-200;return G(`translate(${q},1120)`,P('M-16,40V-70H16V40Z','#8a5a32',{w:7})+P('M0,-330C-90,-240 -80,-60 0,-40C80,-60 90,-240 0,-330Z','#3f7f5c',{sx:-16}))}).join('');
 const ko=kisa?mix(.3,.18,sm(l2/.8)):ar(lt,.1,1.35);
 const bub=bk((t-(kisa?10.6:9.2))/.3);
 return R(0,0,1080,1920,kisa?'url(#gSabah)':'url(#gGun)')+parla(800,340,330,'sari',.9)+P(el(800,350,70),'#fff0b0',{w:0})+bulut(((300-x*.05)%1300+1300)%1300-100,560,1.1)+
 (kisa?G('translate(790,850)',P(rr(-240,-240,520,560,10),'#efe0bd',{sx:-20})+P('M-270,-130H310L280,-20H-240Z','#c5442f',{ic:[0,1,2,3,4].map(i=>`<path d="M${-220+i*110},-140h55l-6,130h-50Z" fill="#fff3da"/>`).join('')})+P(rr(-170,-226,380,82,14),'#2c4a6b')+T(20,-166,'BAKKAL',60,'#fff3da')+P(rr(-190,20,190,170,8),'#a9d3d2')+P(rr(60,10,150,320,8),'#7b4a2c')+[0,1,2].map(i=>P(el(-150+i*55,260,34),['#e2752a','#c5442f','#8fae4c'][i],{w:6})).join('')+P(rr(-200,270,210,60,8),'#a56a3b'))
  :[0,1].map(i=>`<g transform="translate(${d1+i*1080},0)"><path d="M0,1000Q160,740 330,930Q520,680 720,920Q900,780 1080,1000V1300H0Z" fill="#7fa9a0"/></g>`).join('')+R(0,960,1080,240,'#3a8fa3')+[...Array(9)].map((_,i)=>L(`M${((i*190-x*.2)%1200+1200)%1200-60},${1000+(i%3)*42}h70`,'#a9d9da',7)).join('')+ag)+
 R(0,1160,1080,30,'#cdbfa8')+R(0,1186,1080,740,'#6f6468')+[0,1,2,3,4].map(i=>R(((i*330-x)%1650+1650)%1650-250,1475,190,22,'#f3e2b8')).join('')+
 G(`translate(${kisa?mix(200,400,sm(l2/.7)):480+S(t*2)*14},${1262-Math.abs(S(t*13))*(v>50?8:0)}) rotate(${v>50?S(t*13)*.8:0}) scale(1.02)`,(v>500?[0,1,2].map(i=>L(`M${-430-((t*700+i*90)%260)},${-60+i*60}h-90`,'#fff6e2',10,'opacity=".8"')).join(''):'')+araba({c:'#c5442f',w:x*1.1,sofor:musteri({t,agiz:kisa?'duz':'gul',bx:12,rot:S(t*4)*4})}))+
 G(`translate(330,560) scale(${bub*.98})`,P('M-240,-190Q0,-240 240,-190Q300,0 240,170Q150,215 60,205L110,300L-20,212Q-150,215 -240,170Q-300,0 -240,-190Z','#fff6e2')+G('translate(-95,20) scale(.56)',aku({t,guc:ko,ayak:0,ez:kisa?.8:0,kapak:kisa?.45:0,kas:kisa?-9:-2,agiz:kisa?'uzgun':'gul'}))+
  P(rr(100,-120,96,250,18),'#d8cdb8')+P(rr(126,-144,44,26,6),'#d8cdb8',{w:7})+(()=>{const h=226*ko;return R(112,118-h,72,h,ko<.35?'#d63a2c':ko<.7?'#e8b23c':'#5fae5a')})())}
// ---- 6 test
function cihaz(t,ib,x,y,s){return G(`translate(${x},${y}) scale(${s})`,P(rr(-130,-190,260,380,34),'#e8b23c',{sx:-16})+P(rr(-100,-160,200,170,16),'#fff6e2')+['#d63a2c','#e8b23c','#5fae5a'].map((c,i)=>{const a=(-160+i*48)*PI/180,b=(-160+i*48+44)*PI/180;return L(`M${Math.cos(a)*78},${-20+S(a)*98}A78,98 0 0 1 ${Math.cos(b)*78},${-20+S(b)*98}`,c,18,'style="stroke-linecap:butt"')}).join('')+
  (()=>{const a=(-165+ib*150)*PI/180;return L(`M0,-14L${Math.cos(a)*72},${-14+S(a)*88}`,INK,10)})()+P(el(0,-14,12),INK,{duz:1,w:0})+P(el(-50,80,26),'#c5442f',{w:7})+P(el(50,80,26),'#3f7f73',{w:7})+T(0,160,'TEST',44))}
function s6(t){const lt=t-12.75,yp=t>14.1,zz=sm((t-14.05)/.35),z=mix(1,1.55,zz),ib=yp?.12+.03*S(t*20):.5+.35*S(t*7);
 return G(`translate(540,960) scale(${z}) translate(${mix(-540,-500,zz)},${mix(-960,-1090,zz)})`,duvar()+pano()+raf()+
 G('translate(270,800) scale(.98)',musteri({t,agiz:yp?'o':'duz',bx:14,by:yp?14:4,kas:yp?[-14,-6]:[0,0],rot:3}))+
 G('translate(800,780) scale(1.02)',usta({t,agiz:'konus',ac:AC(t),bx:-14,by:8,kas:yp?[0,-6]:[-4,0],rot:-3+S(t*3)*2}))+
 P(rr(-40,1330,1160,90,16),'#a56a3b')+P('M-40,1410H1120V2100H-40Z','#7b4a2c',{ic:[0,1,2,3].map(i=>`<rect x="${40+i*260}" y="1470" width="220" height="420" fill="none" stroke="#5a3420" stroke-width="9"/>`).join('')})+
 G('translate(500,1175) scale(.8)',aku({t,ayak:0,guc:yp?.2:.6,ez:yp?.7+.12*S(t*4):.1,kapak:yp?.5:.1,kas:-9,by:yp?8:0,agiz:yp?'uzgun':'duz',on:yp?P(`M170,${-120+((t*60)%60)}q-18,30 0,38q18,-8 0,-38Z`,'#8fd3ec',{w:5}):''}))+
 L('M890,1200C880,1080 620,900 580,1010',INK,24)+L('M890,1200C880,1080 620,900 580,1010','#23252c',13)+L('M850,1220C820,1000 440,860 422,1010',INK,24)+L('M850,1220C820,1000 440,860 422,1010','#d63a2c',13)+
 cihaz(t,ib,880,1230,.72)+el_(985,1270,-70,'#d79a70','yumruk',1.15))}
// ---- 7 final
function s7(t){const lt=t-17,k=bk(lt/.35),b=Math.abs(S(t*6))*22,e=ar(t,19.75,20.2);
 const saat=G(`translate(540,${mix(-200,440,k)}) rotate(${S(t*24)*3*(t<19.7?1:0)})`,P(rr(-26,-196,52,50,10),'#b9c4c0')+P(el(0,0,150),'#c5442f',{sx:-16})+P(el(0,0,116),'#fff6e2',{sx:-8})+[...Array(12)].map((_,i)=>G(`rotate(${i*30})`,L('M0,-100V-86',INK,8))).join('')+(()=>{const a=cl((t-17.1)/2.4)*720*PI/180;return `<path d="M0,0L0,-88A88,88 0 0 1 ${S(cl((t-17.1)/2.5)*60*PI/180)*88},${-Math.cos(cl((t-17.1)/2.5)*60*PI/180)*88}Z" fill="#e2752a" opacity=".5"/>`+L(`M0,0L${S(a)*84},${-Math.cos(a)*84}`,INK,10)})()+P(el(0,0,12),INK,{duz:1,w:0}));
 return duvar()+pano()+raf()+parla(540,900,700,'sari',.4)+
 G(`translate(225,${830-b*.4}) scale(.95)`,musteri({t,agiz:'gul',bx:10,kas:[-8,0],rot:S(t*6)*4}))+
 G(`translate(855,${800}) scale(1)`,usta({t,agiz:t<19.7?'konus':'gul',ac:AC(t),kas:[-8,-4],rot:-S(t*4)*3,on:uzuv('M-185,330Q-300,370 -245,200','#efe0bd',70)+el_(-240,125,-4,'#d79a70','bas',1.3)}))+
 P(rr(-40,1330,1160,90,16),'#a56a3b')+P('M-40,1410H1120V2100H-40Z','#7b4a2c')+
 G(`translate(468,${1190-b}) scale(.78)`,aku({t,ayak:0,agiz:'gul',kas:-2,arka:uzuv('M-180,20Q-270,0 -262,-110','#3c4a63',34)+el_(-262,-140,-10,'#fff3da','bas',.95),on:''}))+
 (e<1?`<g opacity="${1-e}">${saat}</g>`:'')}
let PL=[[0,2,s1],[2,3.15,s2a],[3.15,4.7,s2b],[4.7,5.6,s3],[5.6,6.95,s4a],[6.95,9.1,s4b],[9.1,12.75,s5],[12.75,17,s6],[17,99,s7]];
// ---- altyazı: [baş,son,satırlar,sarı]
let AL=[[1.95,3.05,'Farı açık|unuttunuz,'],[3.05,4.45,'akü bitti mi?',1],[4.75,5.6,'Panik yok.',1],[5.65,6.95,'Takviye kablosu|ya da'],[6.95,7.85,'jump starter ile',1],[7.85,8.8,'çalıştırın.'],[9.15,10.5,'Sonra|uzun sürün.',1],[10.6,11.4,'Kısa yol'],[11.4,12.6,'aküyü doldurmaz.'],[12.85,14.05,'Bir de|test ettirin.',1],[14.2,15.4,'Tamamen boşalmak'],[15.4,16.85,'akü için|yıpratıcıdır.'],[17.1,18.3,'Ücretsiz test,',1],[18.3,19.75,'sadece|2 dakika.',1]];
let ALTY=1535,SONY=1560;  // altyazı ve kapanış kartı yüksekliği (yeni videolarda 1430 / 1400: Instagram arayüzü alt ~%20'yi örter)
function alt(t){const a=AL.find(a=>t>=a[0]&&t<a[1]);if(!a)return'';const k=bk((t-a[0])/.16),l=a[2].split('|');
 return G(`translate(540,${ALTY}) scale(${mix(.8,1,k)})`,l.map((s,i)=>`<text y="${(i-(l.length-1)/2)*98}" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="86" fill="${a[3]?'#ffd23f':'#fff8ec'}" stroke="#2a1214" stroke-width="22" paint-order="stroke" stroke-linejoin="round">${s}</text>`).join(''))}
function son(t){const e=bk((t-SONT)/.4);if(t<SONT)return'';return G(`translate(540,${mix(2300,SONY,e)})`,P(rr(-430,-150,860,300,46),'#e2752a',{sx:-14})+`<image href="${window.LOGO}" x="-180" y="-128" width="360" height="130"/>`+T(0,98,'0850 259 00 48',86,'#fff8ec','style="font-family:Montserrat;font-weight:900"'))+G(`translate(540,400) scale(${bk((t-SONT-.2)/.35)})`,T(0,0,SORU[0],SORU[2]||110,'#fff8ec','stroke="#2a1214" stroke-width="24" paint-order="stroke" stroke-linejoin="round" style="font-family:Montserrat;font-weight:900"')+T(0,118,SORU[1],SORU[2]||110,'#ffd23f','stroke="#2a1214" stroke-width="24" paint-order="stroke" stroke-linejoin="round" style="font-family:Montserrat;font-weight:900"'))}
window.ciz=t=>{uid=0;const p=PL.find(p=>t>=p[0]&&t<p[1]),lt=t-p[0],z=1.012+.022*lt/ (Math.min(p[1],SURE)-p[0]);
 document.getElementById('d').innerHTML=G(`translate(540,960) scale(${z}) translate(-540,-960)`,p[2](t),'filter="url(#el)"');
 document.getElementById('u').innerHTML=alt(t)+son(t)};

pano=function(){return P(rr(50,330,450,26,6),'#7b4a2c')+P(rr(50,560,450,26,6),'#7b4a2c')+[[330,['#2b3340','#3f8f5a','#2b3340']],[560,['#d8dfe2','#2b3340','#c5442f']]].map(([y,c])=>c.map((k,i)=>G(`translate(${70+i*145},${y})`,P(rr(0,-118,122,118,10),k,{w:7})+P(rr(-5,-134,132,28,8),kar(k,-.2),{w:7})+P(rr(14,-152,24,20,4),'#c23a2e',{w:5})+P(rr(84,-152,24,20,4),'#3a78b8',{w:5})+R(8,-78,106,34,'#e2752a')+T(61,-52,'12V',26,'#fff8ec'))).join('')).join('')};
// ürün fotoğrafı (pc/*.png), alt-orta hizalı
const BB={};const FF=(k,x,y,w,op='')=>`<image href="pc/${k}.png" x="${x-w/2}" y="${y-w*BB[k]/648}" width="${w}" height="${w*BB[k]/648}" ${op}/>`;
const pano2=(t,t0,ad,c,alt)=>{const k=bk((t-t0)/.3);return G(`translate(540,300) scale(${k})`,P(rr(-450,-110,900,alt?220:180,40),c,{sx:-16})+BY(0,alt?6:22,ad,'#fff8ec',ad.length>15?68:ad.length>10?84:104)+(alt?`<text y="78" text-anchor="middle" font-family="Montserrat" font-weight="800" font-size="44" fill="#fff3da">${alt}</text>`:''))};
const tikk=(x,y,k,r=60)=>G(`translate(${x},${y}) scale(${k})`,P(el(0,0,r),'#3fae5a',{w:8})+L(`M${-r*.45},2L${-r*.12},${r*.38}L${r*.48},${-r*.36}`,'#fff',r*.26));
const carpi=(x,y,k,r=60)=>G(`translate(${x},${y}) scale(${k})`,P(el(0,0,r),'#d63a2c',{w:8})+L(`M${-r*.36},${-r*.36}L${r*.36},${r*.36}M${r*.36},${-r*.36}L${-r*.36},${r*.36}`,'#fff',r*.26));
const fisek=(x,y,k,c,n=14)=>k<=0||k>=1?'':`<g opacity="${1-k*k}">`+[...Array(n)].map((_,i)=>{const a=i/n*2*PI,r=260*Math.pow(k,.45),g=k*k*90;return L(`M${x+Math.cos(a)*r*.55},${y+S(a)*r*.55+g*.5}L${x+Math.cos(a)*r},${y+S(a)*r+g}`,c,12)+`<circle cx="${x+Math.cos(a+.2)*r*.7}" cy="${y+S(a+.2)*r*.7+g}" r="8" fill="#fff6d8"/>`}).join('')+'</g>';
const DIS=(x,y,r,n,a,c)=>G(`translate(${x},${y}) rotate(${a})`,P([...Array(n)].map((_,i)=>{const q=i/n*2*PI,d=PI/n;const p=(rr,an)=>`${Math.cos(an)*rr},${S(an)*rr}`;return `${i?'L':'M'}${p(r,q-d*.6)}L${p(r+36,q-d*.35)}L${p(r+36,q+d*.35)}L${p(r,q+d*.6)}`}).join('')+'Z',c,{sx:-6})+P(el(0,0,r*.45),'#fff6e2')+L(`M0,${-r*.42}V${r*.42}M${-r*.42},0H${r*.42}`,INK,12));
const parti=(c,s=1)=>G(`translate(0,-150) scale(${s}) rotate(8)`,P('M-70,20L0,-150L70,20Q0,44 -70,20Z',c,{ic:'<path d="M-60,-20L60,-60M-70,20L70,-20M-30,-70L40,-100" stroke="#fff3da" stroke-width="14"/>'})+P(el(0,-155,22),'#ffd23f',{w:6}));
Object.assign(BB,{"a115": 466, "va60": 481, "b50": 597, "b80": 436, "ba60": 643, "b100": 414, "be60": 423, "m180": 367, "e60": 571, "m225": 408, "b75": 485, "m135": 380, "b105": 513, "e70": 499, "bs60": 459, "b60": 717, "a165": 393, "ve60": 480});
Object.assign(BB,{"a115": 466, "va60": 580, "b50": 597, "b80": 436, "ba60": 667, "b100": 414, "be60": 513, "m180": 367, "e60": 571, "m225": 408, "b75": 485, "m135": 380, "b105": 513, "e70": 499, "bs60": 551, "b60": 717, "a165": 393, "ve60": 578});
