// 세로형(4:5) 카드뉴스 렌더링 -> out/*.png  (문구는 아래 cards에서 수정)
const fs=require('fs'),{chromium}=require('playwright');
const ic=n=>fs.readFileSync(`${__dirname}/node_modules/@tabler/icons/icons/outline/${n}.svg`,'utf8').replace(/<!--[\s\S]*?-->/,'').replace('stroke-width="2"','stroke-width="2.1"');
const logo=`<div class="logo"><svg viewBox="400 40 450 355"><path d="M518 45H618L577 188H686L667 250H554L510 390H405ZM745 45H845L735 390H630Z"/></svg><b>HI RECOVERY</b></div>`;
const head=(n,t,a,b,size=[92,112])=>`<div class="tag"><b>${n}</b><i>/</i>${t}<s></s></div>${logo}
<h1><span style="font-size:${size[0]}px">${a}</span><span style="font-size:${size[1]}px">${b}</span></h1>`;
// 사진: 확대율 s, 오른쪽 아래 정렬. fade = 위쪽 페이드 길이
const photo=(n,w,h,s,fade=200,dx=0)=>`<img class="ph" src="build/c${n}.png" style="width:${w*s}px;height:${h*s}px;right:${dx}px;-webkit-mask:linear-gradient(#0000,#000 ${fade}px),linear-gradient(90deg,#0000,#000 160px);-webkit-mask-composite:source-in">`;
const pills=(L,top,cls='')=>`<div class="pills ${cls}" style="top:${top}px">${L.map(([i,a,b])=>`<div>${ic(i)}<u></u><p>${a}<small>${b}</small></p></div>`).join('')}</div>`;
const prog=[['run','재활운동','Rehabilitation'],['barbell','퍼스널트레이닝','Personal Training'],['massage','근육이완','Muscle Release'],['stretching','스트레칭','Stretching'],['trending-up','퍼포먼스','Performance']];
const cards={
'01_about':photo(1,1206,1071,.92,180)+head('01','ABOUT US','회복을 넘어,','<em>더 나은 움직임</em>으로.',[100,100])+
 `<div class="hi">HI RECOVERY</div><div class="en">Healthy Improvement,<br>Recovery & Performance</div><hr><div class="sub" style="top:640px">케어에서 운동까지,<br>건강한 움직임의 시작</div>`+pills(prog,775,'sm'),
'02_program':photo(2,1206,1068,1,300,-30)+head('02','PROGRAM','내 몸에 맞춘','<em>체계적인 케어</em>',[96,120])+
 `<div class="sub" style="top:442px">케어와 운동을 함께하는<br>HI 리커버리의<br>프로그램을 만나보세요.</div>`+pills(prog,640),
'03_why':photo(3,1206,901,1.08,120,-20)+head('03','WHY HI','당신의 건강한 일상을 위한','<em>최적의 솔루션</em>',[72,124])+
 `<div class="why">${[['yoga','통증 관리<br>및 기능 회복'],['barbell','체형 교정 및<br>체력 향상'],['run','운동 능력 향상<br>및 퍼포먼스 개선'],['heartbeat','건강한<br>라이프스타일']].map(([i,t])=>`<div><span>${ic(i)}</span><p>${t}</p></div>`).join('')}</div>`,
'04_foryou':photo(4,1206,898,.94,160,-10)+head('04','FOR YOU','이런 분들께','<em>추천합니다!</em>',[96,124])+
 `<ul>${['목, 어깨, 허리가 자주 불편하신 분','운동을 시작하고 싶은데<br>몸이 걱정되는 분','체형과 자세를<br>교정하고 싶은 분','부상 이후,<br>다시 움직이고 싶은 분','더 건강하고 활기찬<br>일상을 원하는 분'].map(t=>`<li>${ic('check')}<p>${t}</p></li>`).join('')}</ul>
 <div class="hand">HI 리커버리가<br>&nbsp;&nbsp;함께합니다.<svg viewBox="0 0 300 30"><path d="M4 26Q140 4 296 5Q150 12 6 29Z"/></svg></div>`,
'05_facility':`<svg class="rib" viewBox="0 0 400 260"><path d="M0 260Q240 170 400 0V110Q270 220 170 260Z"/></svg>`+head('05','FACILITY','운동과 케어가','<em>하나가 되는 곳</em>',[96,116])+
 `<div class="sub" style="top:425px">HI 리커버리에서 더 건강한 변화를 경험하세요!</div>
 <div class="fac">${['재활운동','퍼스널트레이닝','근육이완 & 물리케어','퍼포먼스 트레이닝'].map((t,i)=>`<div style="flex:${i<2?183:215}"><img src="build/f${i+1}.png"><p>${t}</p></div>`).join('')}</div>`,
'06_visit':photo(6,1206,905,1.13,260)+head('06','VISIT US','지금, HI 리커버리에서','<em>시작하세요!</em>',[80,128])+
 `<div class="sub" style="top:432px">강동구에서 만나는<br>운동과 케어의 새로운 기준</div>
 <div class="circ">${[['map-pin','서울 강동구'],['calendar-check','상담 및 예약'],['heart-handshake','맞춤형 프로그램']].map(([i,t])=>`<div>${ic(i)}<p>${t}</p></div>`).join('')}</div>
 <div class="cta">지금 바로 상담받아보세요 ${ic('chevron-right')}</div>`};
const css=`@import"node_modules/pretendard/dist/web/static/pretendard.css";@import"node_modules/@fontsource/nanum-pen-script/400.css";@import"node_modules/@fontsource/montserrat/800.css";
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:linear-gradient(#e6e6ea,#ededf0);font-family:Pretendard;color:#1d1d1f;letter-spacing:-.02em;word-break:keep-all}
body>*{position:absolute}.ph{bottom:0;max-width:none}
.tag{left:64px;top:64px;font:600 28px Pretendard;letter-spacing:.02em;display:flex;align-items:center;gap:12px}.tag b{font-weight:800}.tag i{font-weight:300}.tag s{width:230px;height:2px;background:#77777c;margin-left:12px}
.logo{right:60px;top:48px;text-align:center;color:#f7bd2b}.logo svg{height:74px;fill:currentColor;display:block;margin:0 auto 8px}.logo b{font:800 27px Montserrat;letter-spacing:-.03em}
h1{left:60px;top:160px;font-weight:900;line-height:1.16;letter-spacing:-.045em;white-space:nowrap}h1 span{display:block;transform:skewX(-9deg);transform-origin:0 100%}em{font-style:normal;color:#f7b91f}
.hi{left:62px;top:418px;font:800 54px Montserrat;letter-spacing:.01em}.en{left:64px;top:494px;font-size:31px;line-height:1.3;font-weight:500;font-style:italic;letter-spacing:0}hr{left:64px;top:602px;width:110px;height:6px;border:0;background:#f7bd2b}
.sub{left:64px;font-weight:600;font-size:39px;line-height:1.36;white-space:nowrap}
.pills{left:60px;display:flex;flex-direction:column;gap:16px}.pills div{width:440px;height:118px;border-radius:59px;background:#fffffff2;display:flex;align-items:center;padding-left:42px;box-shadow:0 4px 18px #0000000d}
.pills svg{width:68px;height:68px;flex:none}.pills u{width:5px;height:66px;background:#f7bd2b;margin:0 26px 0 28px}.pills p{font-weight:700;font-size:34px;line-height:1.2}.pills small{display:block;font-size:25px;font-weight:500;letter-spacing:0;color:#444}
.sm{gap:12px}.sm div{width:316px;height:96px;padding-left:22px}.sm svg{width:52px;height:52px}.sm u{height:54px;width:4px;margin:0 14px}.sm p{font-size:29px}.sm small{font-size:21px}
.why{left:64px;top:480px;display:flex;flex-direction:column;gap:32px}.why div{display:flex;align-items:center;gap:26px}.why span{width:168px;height:168px;border-radius:50%;background:#fffffff2;border:4px solid #d3d3d6;display:grid;place-items:center}.why svg{width:96px;height:96px}.why p{font-size:35px;font-weight:700;line-height:1.3;white-space:nowrap}
ul{left:64px;top:466px;list-style:none;display:flex;flex-direction:column;gap:28px}li{display:flex;gap:22px}li svg{width:48px;height:48px;padding:9px;border-radius:50%;background:#f7bd2b;color:#fff;stroke-width:3.4;flex:none}li p{font-size:37px;font-weight:600;line-height:1.3;white-space:nowrap}
.hand{left:84px;top:1085px;font:400 84px/0.95 'Nanum Pen Script';transform:rotate(-7deg);white-space:nowrap}.hand svg{display:block;width:330px;margin:4px 0 0 50px;fill:#f7bd2b}
.rib{right:0;bottom:0;width:430px;fill:#f7c33c}.fac{left:60px;top:508px;width:960px;height:786px;display:flex;flex-direction:column;gap:18px}.fac div{position:relative;border-radius:32px;overflow:hidden;min-height:0}.fac img{width:100%;height:100%;object-fit:cover;object-position:50% 100%;display:block}.fac p{position:absolute;inset:auto 0 0;padding:44px 0 14px;text-align:center;color:#fff;font-weight:700;font-size:38px;background:linear-gradient(#0000,#000b)}
.circ{left:60px;top:578px;display:flex;gap:20px}.circ div{width:196px;height:196px;border-radius:50%;background:#fffffff2;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}.circ svg{width:72px;height:72px}.circ p{font-size:25px;font-weight:700}
.cta{left:60px;right:60px;bottom:64px;height:124px;border-radius:62px;background:#f9c232;font-size:44px;font-weight:800;display:flex;align-items:center;justify-content:center;gap:14px;box-shadow:0 8px 26px #0003}.cta svg{width:46px;height:46px;stroke-width:3}`;
(async()=>{fs.mkdirSync(__dirname+'/out',{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
for(const[k,v]of Object.entries(cards)){const f=`${__dirname}/_tmp.html`;fs.writeFileSync(f,`<!doctype html><meta charset=utf8><style>${css}</style><body>${v}`);
await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${__dirname}/out/HI리커버리_세로_${k}.png`});fs.unlinkSync(f)}await b.close()})();
