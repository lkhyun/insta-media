const DATE='2026.12.22';
const D=[3.2,5.2,4.8,9.2,6,5.2];
const scenes=[
t=>{let s='';
 s+=G(540,520,.7+.3*back(t+.35,0,.6),T(0,0,'3년 복무하면',104)+T(0,170,'1억을 준다?',150,{f:RED}));
 for(let i=0;i<15;i++){const col=i%5,row=Math.floor(i/5),y1=1330-row*72,x=300+col*120+(row%2?34:-10);const p=io(t+.55,i*.07,.5);const y=-260+(y1+260)*p;s+=coin(x,y,1.15,(1-p)*180+(i%3-1)*8)}
 s+=up(t,1.1,T(540,1490,'정말 그런지 쉽게 풀어볼게요',50,{f:SUB,w:700}));return s},
t=>{let s=up(t,0,T(540,430,'입대할 때',84)+T(540,540,'갈림길이 하나 생겨요',84));
 const g=io(t,.4,.9);
 s+=`<path d="M540 1360 V1190 Q540 1080 400 1040 Q290 1005 285 900" fill="none" stroke="${PAPER}" stroke-width="110" stroke-linecap="round"/>`;
 s+=`<path d="M540 1190 Q540 1080 680 1040 Q790 1005 795 900" fill="none" stroke="${GOLD}" stroke-width="110" stroke-linecap="round" pathLength="1" stroke-dasharray="${g} 2" opacity="${g>0?1:0}"/>`;
 s+=`<path d="M540 1360 V1190" stroke="${PAPER}" stroke-width="110" stroke-linecap="round"/>`;
 const sign=(x,a,b,f,tc,at)=>G(x,790,back(t,at),R(-205,-120,410,220,28,f,LN)+T(0,-36,a,46,{f:tc,w:700})+T(0,54,b,76,{f:tc}));
 s+=sign(285,'지금처럼 병사','1년 6개월',WHITE,INK,.5)+sign(795,'기술 부사관','3년',RED,WHITE,1.2);
 const look=Math.sin(t*2.4)*10*c(t-1);
 s+=G(540+look,1260-Math.abs(Math.sin(t*5))*8,1.05,man(BLUE,0),out(t,.1));
 s+=up(t,2.2,T(540,1510,'징병제는 그대로, 둘 중 하나를 골라요',50,{w:700}));return s},
t=>{let s=up(t,0,T(540,430,'3년짜리는',84)+T(540,540,'기술 담당이에요',84));
 s+=G(-200+740*io(t,.2,1.1)+Math.sin(t*2)*24,790+Math.sin(t*3.3)*22,1.45,drone(t));
 const it=[['드론',BLUE],['사이버',INK],['인공지능',RED]];
 it.forEach((v,i)=>{s+=G(220+i*320,1080,back(t,1+i*.3),R(-145,-62,290,124,62,v[1])+T(0,20,v[0],58,{f:WHITE}))});
 s+=up(t,2.2,R(110,1220,860,230,32,WHITE,LN)+T(540,1312,'첫 선발 목표',46,{f:SUB,w:700})+T(540,1406,'내년 하반기 3000명',76));return s},
t=>{let s='';const flip=out(t,6,.4);
 s+=G(0,0,1,T(540,430,'1억은 월급봉투가 아니라',76)+T(540,540,'저금통이에요',96,{f:RED}),out(t,0)*(1-flip));
 s+=G(0,(1-flip)*40,1,T(540,430,'절반 넘게',88)+T(540,545,'내가 저축하는 돈',100,{f:RED}),flip);
 const x=90,w=400,b=1400,h=700;
 const seg=[[1200,GOLD,1],[2160,BLUE,2.4],[6100,RED,3.9]];let y=b;
 s+=R(x,b-h-20,w,h+20,50,WHITE);
 s+=`<clipPath id="j"><rect x="${x}" y="${b-h-20}" width="${w}" height="${h+20}" rx="50"/></clipPath><g clip-path="url(#j)">`;
 const mids=[];
 seg.forEach((v,i)=>{const full=v[0]/10000*h,hh=full*io(t,v[2],i==2?1.4:.8);s+=R(x,y-hh,w,hh>0?hh+1:0,0,v[1]);mids.push(y-full/2);y-=full});
 s+='</g>'+R(x,b-h-20,w,h+20,50,'none',LN)+R(x+34,b-h-78,w-68,64,18,PAPER,LN)+R(x+130,b-h-54,w-260,14,7,INK)+`<path d="M${x+44} ${b-h+70} V${b-150}" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".45"/>`;
 seg.forEach((v,i)=>{const p=c((t-v[2]+.45)/.5);if(p>0&&p<1)s+=coin(x+w/2,600+(mids[i]-600)*p*p,.9,p*180)});
 const lab=(i,a,bb,cc)=>{const p=out(t,seg[i][2]+.35);const yy=[1385,1240,975][i];return G((1-p)*40,0,1,`<path d="M${x+w+12} ${mids[i]} H${x+w+44}" ${LN}/>`+T(550,yy-22,a,44,{a:'start',w:700,f:cc})+T(550,yy+42,bb,58,{a:'start'}),p)};
 s+=lab(0,'나라가 주는 장려금','1200만 원','#8a6200')+lab(1,'적금(절반은 내 돈)','2160만 원',BLUE)+lab(2,'매달 월급에서 저축','160만~170만 원',RED);
 s+=up(t,5.1,T(550,758,'= 최대 약 1억',66,{a:'start'}));
 s+=up(t,6.5,T(540,1500,'국방부 추산 · 3년 동안 꾸준히 모았을 때',44,{w:700,f:SUB}));return s},
t=>{let s=up(t,0,T(540,430,'생각은',84)+T(540,540,'이렇게 갈려요',84));
 const b=(y,f,who,l1,l2,at,dir)=>G(540,y,back(t,at),R(-430,-165,860,330,44,f)+`<path d="M${dir*250} 150 l${dir*70} 70 l0 -80 z" fill="${f}"/>`+T(0,-86,who,44,{f:WHITE,w:700})+T(0,14,l1,70,{f:WHITE})+T(0,106,l2,70,{f:WHITE}));
 s+=b(810,BLUE,'국방부·여당','청년이 고를 수 있는','길이 늘어난다',.4,-1);
 s+=b(1240,INK,'유승민 전 의원(7월)','경제적 형편에 따라','길이 갈릴 수 있다',1.5,1);
 return s},
t=>{let s=up(t,0,T(540,430,'그래서, 1억을 준다?',64,{f:SUB,w:700}));
 s+=G(540,640,back(t,.4),T(0,0,'주는 돈이 아니라',88)+T(0,124,'모았을 때 최대치',108,{f:RED}));
 const p=io(t,1.4,1.4);
 s+=up(t,1.1,`<path d="M200 1080 H880" stroke="${PAPER}" stroke-width="20" stroke-linecap="round"/><path d="M200 1080 H${200+680*p}" stroke="${RED}" stroke-width="20" stroke-linecap="round"/>`+[[200,'지금','계획 발표'],[540,'내년 상반기','법 개정 추진'],[880,'내년 하반기','첫 선발 목표']].map((v,i)=>C(v[0],1080,30,p>=i/2-.01?RED:PAPER,LN)+T(v[0],1010,v[1],42,{w:700,f:SUB})+T(v[0],1176,v[2],48)).join(''));
 s+=up(t,2.6,R(150,1290,780,130,65,INK)+T(540,1376,'여러분이라면 어느 길?',58,{f:WHITE}));
 s+=up(t,3,T(540,1500,'자세한 내용과 출처는 설명글에',42,{f:SUB,w:700}));return s}];
