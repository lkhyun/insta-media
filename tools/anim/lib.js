const INK='#141416',RED='#d62828',SUB='#6e6a62',BG='#f6f3ec',PAPER='#e9e3d6',GOLD='#f2b632',BLUE='#2f6690',WHITE='#fff';
const c=(x)=>Math.max(0,Math.min(1,x));
const out=(t,a,d=.5)=>1-Math.pow(1-c((t-a)/d),3);
const io=(t,a,d)=>{const x=c((t-a)/d);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=(t,a,d=.55)=>{const x=c((t-a)/d);if(x<=0)return 0;const k=1.7;return 1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2)};
const T=(x,y,s,size,o={})=>`<text x="${x}" y="${y}" font-size="${size}" font-weight="${o.w||900}" fill="${o.f||INK}" text-anchor="${o.a||'middle'}" opacity="${o.o??1}">${s}</text>`;
const G=(x,y,s,inner,o=1,r=0)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" opacity="${o}">${inner}</g>`;
const R=(x,y,w,h,r,f,e='')=>`<rect x="${x}" y="${y}" width="${Math.max(0,w)}" height="${Math.max(0,h)}" rx="${r}" fill="${f}" ${e}/>`;
const C=(x,y,r,f,e='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${f}" ${e}/>`;
const LN='stroke="#141416" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"';
const up=(t,a,s)=>{const p=out(t,a);return G(0,(1-p)*50,1,s,p)};
const coin=(x,y,s=1,r=0)=>G(x,y,s,C(0,0,52,GOLD,LN)+T(0,20,'₩',56),1,r);
const man=(cap,step=0)=>`<path d="M-22 60 L${-22-step} 130 M22 60 L${22+step} 130" stroke="${INK}" stroke-width="26" stroke-linecap="round"/>`+R(-58,-60,30,96,14,RED,LN)+R(-44,-74,88,150,40,cap,LN)+C(0,-126,46,'#ffe1c4',LN)+C(-15,-124,5,INK)+C(17,-124,5,INK)+`<path d="M-10 -106 Q2 -96 14 -106" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/>`;
const drone=(t)=>{const w=Math.abs(Math.sin(t*28))*70+20;return `<path d="M-130 -20 L130 -20" ${LN}/><path d="M-130 -20 V-52 M130 -20 V-52" ${LN}/>`+[-130,130].map(x=>`<ellipse cx="${x}" cy="-56" rx="${w}" ry="9" fill="${INK}" opacity=".65"/>`).join('')+R(-70,-50,140,80,32,WHITE,LN)+C(0,-8,22,RED,LN)+`<path d="M-50 30 L-74 62 M50 30 L74 62" ${LN}/>`};
function render(t){const TOTAL=D.reduce((a,b)=>a+b,0);let i=0,b=0;while(i<D.length-1&&t>=b+D[i]){b+=D[i];i++}
 const l=t-b,o=i<D.length-1?1-c((l-D[i]+.22)/.22):1;
 document.getElementById('s').innerHTML=R(0,0,1080,1920,0,BG)+G(0,50,1,G(0,0,1,scenes[i](l),o)+T(80,262,'ISSUE SHARE',38,{a:'start'})+T(1000,262,''+DATE+'',34,{a:'end',w:400,f:SUB})+R(80,290,920,10,5,PAPER)+R(80,290,920*t/TOTAL,10,5,RED))}
