"""The IFE tab's seatback map: one page, shown full window in a frame and fed by the app (see papro_mapdata.py for the assets)."""

MAP_PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>PAPro IFE</title>
<style>
/* layout: one 16:9 seatback screen in a bezel; a 3D globe fills it, a glass card on the left carries the flight numbers */
:root{
  --bg:#0b0f14; --bezel:#05070a; --ink:#eaf2f7; --muted:#9fb3c2; --accent:#5cc8ff; --accent2:#ffd166;
  --glass:rgba(10,18,28,.72); --line:rgba(255,255,255,.14);
  --font:"Segoe UI",system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:#02060c;color:var(--ink);font-family:var(--font);overflow:hidden}
.screen{position:fixed;inset:0;overflow:hidden;background:#02060c;container-type:inline-size;touch-action:none;cursor:grab}
.screen.drag{cursor:grabbing}
canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.glare{position:absolute;inset:0;pointer-events:none;background:linear-gradient(115deg,rgba(255,255,255,.06),rgba(255,255,255,0) 32%)}
.tabs{position:absolute;top:2.4cqw;left:2.4cqw;display:flex;gap:.8cqw;z-index:2}
.views{position:absolute;top:2.4cqw;right:2.4cqw;display:flex;gap:.8cqw;z-index:2}
.tab{font:inherit;font-size:1.5cqw;color:var(--muted);background:var(--glass);border:1px solid var(--line);border-radius:99px;padding:.6cqw 1.6cqw;cursor:pointer;backdrop-filter:blur(6px)}
.tab[aria-selected="true"],.tab.on{color:#04121c;background:var(--accent);border-color:var(--accent);font-weight:600}
.tab:focus-visible{outline:2px solid var(--accent2);outline-offset:2px}
.card{position:absolute;left:2.4cqw;bottom:2.4cqw;width:27cqw;z-index:2;background:var(--glass);border:1px solid var(--line);border-radius:1.4cqw;padding:1.8cqw 2cqw;backdrop-filter:blur(8px);cursor:default}
.route{display:flex;align-items:baseline;gap:1cqw;font-size:1.5cqw;color:var(--muted);letter-spacing:.04em}
.route b{font-size:2.8cqw;color:var(--ink);letter-spacing:.02em}
.to{font-size:1.4cqw;color:var(--muted);margin:.2cqw 0 1.2cqw}
.big{font-size:5cqw;line-height:1;font-weight:300;font-variant-numeric:tabular-nums}
.big small{font-size:1.8cqw;color:var(--muted);font-weight:400;margin-left:.5cqw}
.lab{font-size:1.1cqw;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-bottom:.4cqw}
.rows{display:grid;grid-template-columns:1fr 1fr;gap:1.2cqw 1.4cqw;margin-top:1.5cqw;padding-top:1.4cqw;border-top:1px solid var(--line)}
.val{font-size:2.1cqw;font-variant-numeric:tabular-nums}
.val small{font-size:1.2cqw;color:var(--muted);margin-left:.3cqw}
.bar{height:.5cqw;background:rgba(255,255,255,.16);border-radius:9px;margin-top:1.4cqw;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:var(--accent)}
.page[hidden]{display:none}
.stack{display:grid;gap:1.5cqw}
.pin{position:absolute;z-index:1;transform:translate(-50%,-100%);font-size:1.5cqw;font-weight:600;color:#fff;text-shadow:0 0 6px #000,0 0 2px #000;pointer-events:none;white-space:nowrap;padding-bottom:.6cqw}
.pin::after{content:"";position:absolute;left:50%;bottom:-.2cqw;width:.9cqw;height:.9cqw;margin-left:-.45cqw;border-radius:50%;background:#fff;box-shadow:0 0 0 .3cqw rgba(0,0,0,.5)}
.lbl{position:absolute;left:0;top:0;z-index:1;font-size:1.3cqw;line-height:1.2;color:#eef6fb;white-space:nowrap;pointer-events:none;text-shadow:0 0 .4cqw #000,0 0 .15cqw #000,0 0 .15cqw #000;will-change:transform}
.lbl i{display:inline-block;width:.75cqw;height:.75cqw;border-radius:50%;background:#fff;margin-right:.5cqw;box-shadow:0 0 0 .2cqw rgba(0,0,0,.55);vertical-align:.05cqw}
.lbl.city b{font-weight:500}
.lbl.big{font-size:1.65cqw;font-weight:600}
.lbl.country{font-size:1.25cqw;letter-spacing:.22em;text-transform:uppercase;color:#cfe3f0;opacity:.8}
.lbl.country i,.lbl.sea i,.lbl.land i{display:none}
.lbl.sea{font-style:italic;color:#9fd2f2;letter-spacing:.12em}
.lbl.land{color:#d9e9c9;letter-spacing:.1em}
.lbl.poi i{background:#ffd166;border-radius:.15cqw;transform:rotate(45deg)}
.lbl.poi{color:#ffe7a8}
.lbl.apt{font-size:1.1cqw;color:#bfe4ff;opacity:.9}
.lbl.apt i{background:#5cc8ff;width:.6cqw;height:.6cqw}
.pa{position:absolute;inset:0;z-index:5;display:none;flex-direction:column;align-items:center;justify-content:center;gap:2.2cqw;text-align:center;background:radial-gradient(ellipse at center,rgba(12,28,44,.93),rgba(3,8,14,.97));backdrop-filter:blur(10px);cursor:default}
.pa.on{display:flex}
.pa svg{width:9cqw;height:9cqw}
.pa h2{margin:0;font-size:4cqw;font-weight:300;letter-spacing:.02em}
.pa p{margin:0;font-size:1.7cqw;color:var(--muted)}
.eq{display:flex;gap:.7cqw;height:5cqw;align-items:flex-end}
.eq span{width:.8cqw;background:var(--accent);border-radius:1cqw;height:20%;animation:eq 1.1s ease-in-out infinite}
.eq span:nth-child(2){animation-delay:-.2s}.eq span:nth-child(3){animation-delay:-.5s}.eq span:nth-child(4){animation-delay:-.8s}.eq span:nth-child(5){animation-delay:-.35s}.eq span:nth-child(6){animation-delay:-.65s}.eq span:nth-child(7){animation-delay:-.1s}
@keyframes eq{0%,100%{height:18%}50%{height:100%}}
@media (prefers-reduced-motion:reduce){.eq span{animation:none;height:60%}}
.err{position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:24px;color:var(--muted);z-index:3;background:#02060c}

.welcome{position:absolute;inset:0;z-index:1;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:1.4cqw;background:radial-gradient(ellipse at 50% 40%,#0f3350,#03080f 75%)}
body.wel .welcome{display:flex}
body.wel .tabs,body.wel #vFollow,body.wel #vRoute,body.wel .card,body.wel .pin,body.wel #labels{display:none!important}
.welcome .wf{font-size:1.7cqw;letter-spacing:.14em;color:var(--accent)}
.welcome h1{margin:0;font-size:5cqw;font-weight:300;letter-spacing:.01em}
.welcome .wr{display:flex;align-items:center;gap:3cqw;margin-top:1cqw}
.welcome .wr b{font-size:8cqw;font-weight:300;letter-spacing:.03em}
.welcome .wr svg{width:6cqw;height:3cqw}
.welcome .wn{font-size:1.5cqw;color:var(--muted)}
.welcome .we{margin-top:1.6cqw;font-size:1.3cqw;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.welcome .we b{display:block;margin-top:.4cqw;font-size:3cqw;font-weight:300;letter-spacing:0;color:var(--ink);text-transform:none}
.lbl{transition:opacity .25s}.lbl.off{opacity:0!important}
</style></head><body>
<div class="screen" id="screen">
      <canvas id="gl" aria-label="3D moving map"></canvas>
      <div id="labels"></div><div class="pin" id="pinO"></div><div class="pin" id="pinD"></div>
      <div class="tabs" role="tablist" aria-label="Screen">
        <button class="tab" role="tab" aria-selected="true" data-p="0">Flight</button>
        <button class="tab" role="tab" aria-selected="false" data-p="1">Speed &amp; altitude</button>
      </div>
      <div class="views" aria-label="View">
        <button class="tab" id="home" type="button">Home</button>
        <button class="tab on" id="vFollow" type="button">Map</button>
        <button class="tab" id="vRoute" type="button">Overview</button>
      </div>
      <div class="card" id="card">
        <div class="route"><b id="rO"></b><span>to</span><b id="rD"></b></div>
        <div class="to" id="rN"></div>
        <div class="page" data-pg="0">
          <div class="lab">Time to destination</div>
          <div class="big" id="ttd">0:00<small>h:min</small></div>
          <div class="bar"><i id="prog"></i></div>
          <div class="rows">
            <div><div class="lab">Arrival</div><div class="val" id="eta">--</div></div>
            <div><div class="lab">Local time at destination</div><div class="val" id="ltd">--</div></div>
            <div><div class="lab">Distance to go</div><div class="val" id="dist">--</div></div>
            <div><div class="lab">Local time at origin</div><div class="val" id="lth">--</div></div>
          </div>
        </div>
        <div class="page" data-pg="1" hidden>
          <div class="stack">
            <div><div class="lab">Altitude</div><div class="big" id="alt">--</div></div>
            <div><div class="lab">Ground speed</div><div class="val" id="gs">--</div></div>
            <div><div class="lab">Outside air temperature</div><div class="val" id="oat">--</div></div>
            <div><div class="lab">Heading</div><div class="val" id="hdg">--</div></div>
          </div>
        </div>
      </div>
      <div class="pa" id="pa" role="status" aria-live="polite"><svg viewBox="0 0 64 64" fill="none" stroke="#5cc8ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 26h10l14-12v36L18 38H8z" fill="rgba(92,200,255,.18)"/><path d="M40 24c3 2.5 4.500 5.200 4.500 8s-1.500 5.500-4.500 8"/><path d="M46 17c5 4 7.500 9 7.500 15S51 43 46 47"/></svg><h2>Announcement in progress</h2><div class="eq" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div></div>
      <div class="welcome" id="wel"><div class="wf" id="wF"></div><h1>Welcome on board</h1>
<div class="wr"><b id="wO"></b><svg viewBox="0 0 60 30" fill="none" stroke="#5cc8ff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M2 15h54M42 4l14 11-14 11"/></svg><b id="wD"></b></div>
<div class="we" id="wE" style="display:none">Estimated flight time<b id="wT"></b></div></div>
<div class="glare"></div>
      <div class="err" id="err">Map unavailable</div>
    </div>

<script src="/map/three.js"></script><script src="/map/data.js"></script>
<script>

const DATA = window.PAPRO_MAP;
function decodeLines(a,q){return a.map(s=>{const p=s.split(" "),n=p.length,o=new Float32Array(n*2);let x=0,y=0;for(let i=0;i<n;i++){const k=p[i].indexOf(",");x+=+p[i].slice(0,k);y+=+p[i].slice(k+1);o[2*i]=x*q;o[2*i+1]=y*q}return o})}
function unwrapLine(a){const o=new Float32Array(a.length);let prev=null,off=0;for(let i=0;i<a.length;i+=2){let l=a[i]+off;if(prev!==null&&Math.abs(l-prev)>180){off+=l>prev?-360:360;l=a[i]+off}o[i]=l;o[i+1]=a[i+1];prev=l}
  let a0=1e9,a1=-1e9,b0=1e9,b1=-1e9;for(let i=0;i<o.length;i+=2){const l=o[i],t=o[i+1];if(l<a0)a0=l;if(l>a1)a1=l;if(t<b0)b0=t;if(t>b1)b1=t}o.bb=[a0,a1,b0,b1];return o}
const LAND = decodeLines(DATA.land10,DATA.q).map(unwrapLine), BORD = decodeLines(DATA.borders10,DATA.q).map(unwrapLine);
const R=Math.PI/180, $=id=>document.getElementById(id);
let FLIGHT=null, TOTAL=1, prog=0, page=0, auto=true, MAPAPI=null;

/* ---------- geometry helpers ---------- */
function gcPoint(a,b,f){
  const la1=a.lat*R,lo1=a.lon*R,la2=b.lat*R,lo2=b.lon*R;
  const d=2*Math.asin(Math.sqrt(Math.sin((la2-la1)/2)**2+Math.cos(la1)*Math.cos(la2)*Math.sin((lo2-lo1)/2)**2));
  const A=Math.sin((1-f)*d)/Math.sin(d),B=Math.sin(f*d)/Math.sin(d);
  const x=A*Math.cos(la1)*Math.cos(lo1)+B*Math.cos(la2)*Math.cos(lo2),y=A*Math.cos(la1)*Math.sin(lo1)+B*Math.cos(la2)*Math.sin(lo2),z=A*Math.sin(la1)+B*Math.sin(la2);
  return{lat:Math.atan2(z,Math.hypot(x,y))/R,lon:Math.atan2(y,x)/R};
}
function gcDist(a,b){const la1=a.lat*R,la2=b.lat*R,dl=(b.lon-a.lon)*R;return Math.acos(Math.min(1,Math.sin(la1)*Math.sin(la2)+Math.cos(la1)*Math.cos(la2)*Math.cos(dl)))*3440.065}
function bearing(a,b){const la1=a.lat*R,la2=b.lat*R,dl=(b.lon-a.lon)*R;return(Math.atan2(Math.sin(dl)*Math.cos(la2),Math.cos(la1)*Math.sin(la2)-Math.sin(la1)*Math.cos(la2)*Math.cos(dl))/R+360)%360}
// lat/lon to a unit vector: x towards lon 0, y towards lon 90E, z towards the north pole
const toVec=(lat,lon,r=1)=>new THREE.Vector3(r*Math.cos(lat*R)*Math.cos(lon*R),r*Math.cos(lat*R)*Math.sin(lon*R),r*Math.sin(lat*R));
let S=null;   // the latest reading from PAPro (position, heading, altitude, speed...), and when it arrived
function advance(p,hdg,nm){const d=nm/3440.065,la=p.lat*R,lo=p.lon*R,h=hdg*R;const la2=Math.asin(Math.sin(la)*Math.cos(d)+Math.cos(la)*Math.sin(d)*Math.cos(h));
  const lo2=lo+Math.atan2(Math.sin(h)*Math.sin(d)*Math.cos(la),Math.cos(d)-Math.sin(la)*Math.sin(la2));return{lat:la2/R,lon:((lo2/R+540)%360)-180}}
function liveState(){
  if(!S)return null;
  const dt=Math.min(5,(performance.now()-S.at)/1000), pos=S.gs>2?advance(S,S.hdg,S.gs*dt/3600):{lat:S.lat,lon:S.lon};
  const left=FLIGHT?gcDist(pos,FLIGHT.d):null;
  return {pos,hdg:S.hdg,alt:Math.round(S.alt),gs:Math.round(S.gs),oat:S.oat,distLeft:left,dt};
}
/* ---------- aircraft shapes ---------- */
// each shape: fuselage radius, wing half-span, sweep, engine layout; lengths are fractions of the aircraft length (1.0)
const TYPES={
 a320:{name:"Airbus A320 family (Fenix, FBW)",r:.052,len:1,span:.50,sweep:.20,root:.20,tip:.07,wz:.02,eng:[[.2,.2]],engR:.04,engL:.1},
 b737:{name:"Boeing 737 (PMDG, iFly MAX)",r:.056,len:1,span:.48,sweep:.18,root:.21,tip:.07,wz:.02,eng:[[.2,.2]],engR:.044,engL:.1,flat:true},
 b777:{name:"Boeing 777-300ER (PMDG)",r:.07,len:1,span:.50,sweep:.20,root:.22,tip:.07,wz:.0,eng:[[.2,.2]],engR:.06,engL:.13},
 a350:{name:"Airbus A350 (iniBuilds)",r:.068,len:1,span:.50,sweep:.19,root:.22,tip:.06,wz:.0,eng:[[.2,.2]],engR:.055,engL:.12,winglet:true},
 a380:{name:"Airbus A380 (iniBuilds)",r:.082,len:1,span:.56,sweep:.22,root:.28,tip:.07,wz:.02,eng:[[.18,.2],[.34,.17]],engR:.05,engL:.11,deck:true},
 md11:{name:"McDonnell Douglas MD-11 (TFDi)",r:.07,len:1,span:.46,sweep:.19,root:.21,tip:.07,wz:.0,eng:[[.2,.2]],engR:.055,engL:.12,tail:true,winglet:true},
 bae146:{name:"BAe 146 (Just Flight)",r:.07,len:.78,span:.50,sweep:.05,root:.17,tip:.10,wz:.0,eng:[[.17,.3],[.33,.28]],engR:.032,engL:.1,high:true,ttail:true}
};
const mat={
  body:new THREE.MeshStandardMaterial({color:0xf3f6f8,roughness:.45,metalness:.1}),
  dark:new THREE.MeshStandardMaterial({color:0x4b5864,roughness:.5,metalness:.3}),
  accent:new THREE.MeshStandardMaterial({color:0x2b8fd6,roughness:.5,metalness:.1}),
  glass:new THREE.MeshStandardMaterial({color:0x10202c,roughness:.2,metalness:.4})
};
function wingMesh(t,sign){
  const sh=new THREE.Shape(), x1=t.span, z0=t.wz;
  // x: span, y: -z (rotated later) ; leading edge swept back by `sweep`
  sh.moveTo(0,-(z0+t.root/2)); sh.lineTo(0,-(z0-t.root/2)); sh.lineTo(x1,-(z0-t.tip/2-t.sweep)); sh.lineTo(x1,-(z0+t.tip/2-t.sweep)); sh.closePath();
  const g=new THREE.ExtrudeGeometry(sh,{depth:.012,bevelEnabled:false}); g.rotateX(-Math.PI/2); g.translate(0,-.006,0);
  const m=new THREE.Mesh(g,mat.body); m.scale.x=sign; m.rotation.z=sign*.05; return m;
}
function finMesh(h,chord,sweepBack,zBase){
  const sh=new THREE.Shape(); // x: -z, y: height
  sh.moveTo(-(zBase+chord/2),0); sh.lineTo(-(zBase-chord/2),0); sh.lineTo(-(zBase-chord*.2-sweepBack),h); sh.lineTo(-(zBase-chord*.2-sweepBack+chord*.45),h); sh.closePath();
  const g=new THREE.ExtrudeGeometry(sh,{depth:.012,bevelEnabled:false}); g.translate(0,0,-.006); g.rotateY(Math.PI/2); return new THREE.Mesh(g,mat.accent);
}
function cyl(r0,r1,len,mt){const g=new THREE.CylinderGeometry(r0,r1,len,20,1);g.rotateX(Math.PI/2);return new THREE.Mesh(g,mt)} // axis along z
function buildAircraft(key){
  const t=TYPES[key], g=new THREE.Group(), L=t.len, r=t.r;
  // fuselage: body, nose and tail cones
  const body=cyl(r,r,L*.62,mat.body); body.position.z=0; g.add(body);
  const nose=new THREE.Mesh(new THREE.SphereGeometry(r,20,14,0,Math.PI*2,0,Math.PI/2),mat.body); nose.rotation.x=Math.PI/2; nose.scale.z=2.6; nose.position.z=L*.31; g.add(nose);
  const tailc=cyl(r,r*.22,L*.30,mat.body); tailc.position.set(0,r*.35,-L*.46); tailc.rotation.x=Math.PI/2+.07; g.add(tailc);
  const cock=new THREE.Mesh(new THREE.BoxGeometry(r*1.3,r*.28,r*.5),mat.glass); cock.position.set(0,r*.42,L*.42); g.add(cock);
  const stripe=cyl(r*1.012,r*1.012,L*.62,mat.accent); stripe.scale.set(1,.16,1); stripe.position.y=-r*.1; g.add(stripe);
  if(t.deck){body.scale.y=1.28; nose.scale.y=1.28; stripe.position.y=-r*.2}
  // wings
  const wy=t.high?r*.78:-r*.55;
  [1,-1].forEach(s=>{const w=wingMesh(t,s); w.position.y=wy; w.position.x=s*r*.75; g.add(w);
    if(t.winglet){const wl=new THREE.Mesh(new THREE.BoxGeometry(.012,.07,.05),mat.accent); wl.position.set(s*(r*.75+t.span),wy+.03,t.wz-t.sweep-t.tip*.2); g.add(wl)}
  // engines
    t.eng.forEach(([f,zoff])=>{const e=cyl(t.engR,t.engR*.92,t.engL,mat.dark); e.position.set(s*(r*.75+t.span*f*2.2+.02),wy-(t.high?t.engR*1.3:t.engR*1.25),t.wz+t.root*.1+.04+zoff*0); g.add(e);
      const lip=cyl(t.engR*1.02,t.engR*1.02,.012,mat.accent); lip.position.copy(e.position); lip.position.z+=t.engL/2; g.add(lip)});
  });
  // tail
  const zt=-L*.40, fh=r*3.1;
  const fin=finMesh(t.ttail?fh*1.25:fh,.22,.14,zt); fin.position.y=r*.55; g.add(fin);
  const hz=t.ttail?r*.55+fh*1.25:r*.55, hs=r*.0;
  [1,-1].forEach(s=>{const sh=new THREE.Shape(); sh.moveTo(0,-.05); sh.lineTo(0,.05); sh.lineTo(.2,.14); sh.lineTo(.2,.09); sh.closePath();
    const gg=new THREE.ExtrudeGeometry(sh,{depth:.01,bevelEnabled:false}); gg.rotateX(-Math.PI/2); const m=new THREE.Mesh(gg,mat.body); m.scale.set(s*.9,1,.9); m.position.set(s*r*.4,hz+hs,zt-.04); g.add(m)});
  if(t.tail){const e=cyl(t.engR*.95,t.engR*.8,t.engL*1.1,mat.dark); e.position.set(0,r*.9+fh*.34,zt+.02); g.add(e)}
  g.userData.len=L; return g;
}

/* ---------- scene ---------- */
const canvas=$("gl"); let renderer;
try{ renderer=new THREE.WebGLRenderer({canvas,antialias:true,alpha:false}); }catch(e){ $("err").style.display="flex"; }
if(renderer){
renderer.setPixelRatio(Math.min(2,window.devicePixelRatio||1)); renderer.setClearColor(0x02060c,1);
const scene=new THREE.Scene(), cam=new THREE.PerspectiveCamera(45,16/9,.0004,40);
// sun from the real time of day
const now=new Date(), doy=(Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate())-Date.UTC(now.getUTCFullYear(),0,0))/864e5;
const decl=-23.44*Math.cos(2*Math.PI/365*(doy+10)), sunLon=-((now.getUTCHours()+now.getUTCMinutes()/60)-12)*15;
const sun=new THREE.DirectionalLight(0xfff4e0,1.5); sun.position.copy(toVec(decl,sunLon,10)); scene.add(sun);
scene.add(new THREE.AmbientLight(0x8aa4c4,.9));
// stars
{const n=900,p=new Float32Array(n*3);for(let i=0;i<n;i++){const v=toVec(Math.asin(Math.random()*2-1)/R,Math.random()*360,30);p.set([v.x,v.y,v.z],i*3)}
 const gg=new THREE.BufferGeometry();gg.setAttribute("position",new THREE.BufferAttribute(p,3));scene.add(new THREE.Points(gg,new THREE.PointsMaterial({color:0xffffff,size:.06,sizeAttenuation:true,transparent:true,opacity:.8})))}
// globe: sharp coastlines from Natural Earth 10m data, drawn big once, and again in fine detail around wherever you look
const SHIFTS=[-360,0,360];
function paintMap(x,P,view,k){const mp=.9*k;
  const land=new Path2D(), bord=new Path2D();
  for(const ring of LAND){const b=ring.bb;for(const sh of SHIFTS){
    if(b[1]+sh<view[0]||b[0]+sh>view[1]||b[3]<view[2]||b[2]>view[3])continue;
    let lx=0,ly=0;for(let i=0;i<ring.length;i+=2){const p=P(ring[i]+sh,ring[i+1]);if(i){if(Math.abs(p[0]-lx)+Math.abs(p[1]-ly)<mp&&i<ring.length-2)continue;land.lineTo(p[0],p[1])}else land.moveTo(p[0],p[1]);lx=p[0];ly=p[1]}land.closePath()}}
  x.strokeStyle="rgba(110,200,235,.07)";x.lineWidth=5*k;x.stroke(land);
  x.fillStyle="#5a8369";x.fill(land,"evenodd");
  for(const ln of BORD){const b=ln.bb;for(const sh of SHIFTS){
    if(b[1]+sh<view[0]||b[0]+sh>view[1]||b[3]<view[2]||b[2]>view[3])continue;
    let lx=0,ly=0;for(let i=0;i<ln.length;i+=2){const p=P(ln[i]+sh,ln[i+1]);if(i){if(Math.abs(p[0]-lx)+Math.abs(p[1]-ly)<mp&&i<ln.length-2)continue;bord.lineTo(p[0],p[1])}else bord.moveTo(p[0],p[1]);lx=p[0];ly=p[1]}}}
  x.strokeStyle="rgba(235,245,240,.32)";x.lineWidth=.9*k;x.stroke(bord);
  x.strokeStyle="rgba(222,244,235,.75)";x.lineWidth=1.1*k;x.stroke(land);
}
function landTexture(W){
  const H=W/2,k=W/4096,c=document.createElement("canvas");c.width=W;c.height=H;const x=c.getContext("2d");
  const sea=x.createLinearGradient(0,0,0,H);sea.addColorStop(0,"#0e3d63");sea.addColorStop(.5,"#0f4a78");sea.addColorStop(1,"#0e3d63");x.fillStyle=sea;x.fillRect(0,0,W,H);
  const X=lo=>(lo+180)/360*W, Y=la=>(90-la)/180*H;
  x.strokeStyle="rgba(190,225,255,.10)";x.lineWidth=1*k;x.beginPath();for(let la=-75;la<=75;la+=15){x.moveTo(0,Y(la));x.lineTo(W,Y(la))}for(let lo=-180;lo<=180;lo+=15){x.moveTo(X(lo),0);x.lineTo(X(lo),H)}x.stroke();
  paintMap(x,(lo,la)=>[X(lo),Y(la)],[-540,540,-90,90],k);
  const t=new THREE.CanvasTexture(c);t.anisotropy=renderer.capabilities.getMaxAnisotropy();return t;
}
const globe=new THREE.Mesh((()=>{const g=new THREE.SphereGeometry(1,128,96);g.rotateX(Math.PI/2);return g})(),new THREE.MeshStandardMaterial({map:landTexture(2048),roughness:.95,metalness:0}));
scene.add(globe);
setTimeout(()=>{const old=globe.material.map;globe.material.map=landTexture(renderer.capabilities.maxTextureSize>=8192?8192:4096);globe.material.needsUpdate=true;old.dispose()},400);   // a quick first picture, then the sharp one
// the fine-detail patch: a high-resolution picture of the area in view, redrawn when you stop moving
const DW=2048, GN=40, dcan=document.createElement("canvas");dcan.width=dcan.height=DW;
const dtex=new THREE.CanvasTexture(dcan);dtex.anisotropy=renderer.capabilities.getMaxAnisotropy();
const dgeo=new THREE.BufferGeometry(), dpos=new Float32Array((GN+1)*(GN+1)*3), duv=new Float32Array((GN+1)*(GN+1)*2), didx=[];
for(let j=0;j<=GN;j++)for(let i=0;i<=GN;i++){duv[(j*(GN+1)+i)*2]=i/GN;duv[(j*(GN+1)+i)*2+1]=1-j/GN;
  if(i<GN&&j<GN){const a=j*(GN+1)+i,b=a+1,c=a+GN+1,d=c+1;didx.push(a,c,b,b,c,d)}}
dgeo.setAttribute("position",new THREE.BufferAttribute(dpos,3));dgeo.setAttribute("uv",new THREE.BufferAttribute(duv,2));dgeo.setIndex(didx);
const dmesh=new THREE.Mesh(dgeo,new THREE.MeshStandardMaterial({map:dtex,roughness:.95,metalness:0,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));
dmesh.visible=false;dmesh.frustumCulled=false;scene.add(dmesh);
let det=null;   // {lat,lon,hs} of what the patch shows now
function detailWanted(){const f=V.F,lat=Math.asin(Math.max(-1,Math.min(1,f.z)))/R,lon=Math.atan2(f.y,f.x)/R;return {lat,lon,hs:Math.max(1,Math.min(60,V.dist*57.3*2.6))}}
function buildDetail(w){
  const cl=Math.max(.17,Math.cos(w.lat*R)), hl=Math.min(170,w.hs/cl), hs=w.hs, lat0=w.lat, lon0=w.lon;
  const x=dcan.getContext("2d");x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation="source-over";x.clearRect(0,0,DW,DW);
  const sea=x.createLinearGradient(0,0,0,DW);sea.addColorStop(0,"#0e3d63");sea.addColorStop(.5,"#0f4a78");sea.addColorStop(1,"#0e3d63");x.fillStyle=sea;x.fillRect(0,0,DW,DW);
  const sx=DW/(2*hl), sy=DW/(2*hs);
  paintMap(x,(lo,la)=>[(lo-lon0)*sx+DW/2,(lat0-la)*sy+DW/2],[lon0-hl*1.05,lon0+hl*1.05,lat0-hs*1.05,lat0+hs*1.05],1.25);
  x.globalCompositeOperation="destination-out";const F=DW*.09;
  for(const [x0,y0,x1,y1,rx,ry,rw,rh] of [[0,0,F,0,0,0,F,DW],[DW,0,DW-F,0,DW-F,0,F,DW],[0,0,0,F,0,0,DW,F],[0,DW,0,DW-F,0,DW-F,DW,F]]){
    const g=x.createLinearGradient(x0,y0,x1,y1);g.addColorStop(0,"rgba(0,0,0,1)");g.addColorStop(1,"rgba(0,0,0,0)");x.fillStyle=g;x.fillRect(rx,ry,rw,rh)}
  x.globalCompositeOperation="source-over";dtex.needsUpdate=true;
  let n=0;for(let j=0;j<=GN;j++)for(let i=0;i<=GN;i++){const la=lat0+hs-(j/GN)*2*hs, lo=lon0-hl+(i/GN)*2*hl;const v=toVec(la,lo,1.0002);dpos[n++]=v.x;dpos[n++]=v.y;dpos[n++]=v.z}
  dgeo.attributes.position.needsUpdate=true;dgeo.computeVertexNormals();
  det={lat:lat0,lon:lon0,hs:hs};dmesh.visible=true;
}
let detT=0;
function detailTick(settled){
  const w=detailWanted();
  if(Math.abs(w.lat)>78||w.hs>=45){dmesh.visible=false;det=null;return}
  const now=performance.now();
  const off=det?gcDist({lat:det.lat,lon:det.lon},w)/60*57.3/ det.hs:9;   // how far the view centre drifted, in patch half-spans
  const stale=!det||off>.3||w.hs/det.hs>1.5||w.hs/det.hs<.62;
  if(stale&&(settled||!det||off>.9)&&now-detT>250){detT=now;buildDetail(w)}
}
{ // atmosphere glow
  const m=new THREE.ShaderMaterial({transparent:true,side:THREE.BackSide,depthWrite:false,blending:THREE.AdditiveBlending,
    vertexShader:"varying vec3 n;void main(){n=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
    fragmentShader:"varying vec3 n;void main(){float i=pow(.72-dot(n,vec3(0,0,1.)),3.);gl_FragColor=vec4(.35,.65,1.,1.)*i*1.4;}"});
  scene.add(new THREE.Mesh(new THREE.SphereGeometry(1.08,64,48),m));
}
/* route */
const ALT=1.0035, N=160; let routePts=[];
let flown=null, lastRoute=-1;
const dots=new THREE.InstancedMesh(new THREE.SphereGeometry(.00055,8,6),new THREE.MeshBasicMaterial({color:0xffffff}),N);scene.add(dots);
const dm=new THREE.Matrix4(), zero=new THREE.Matrix4().makeScale(0,0,0);
function buildRoute(){routePts=[];if(FLIGHT)for(let i=0;i<=N;i++){const p=gcPoint(FLIGHT.o,FLIGHT.d,i/N);routePts.push(toVec(p.lat,p.lon,1.0012))};lastRoute=-1}
function updateRoute(f){
  if(flown){scene.remove(flown);flown.geometry.dispose();flown=null}
  if(!FLIGHT){for(let i=0;i<N;i++)dots.setMatrixAt(i,zero);dots.instanceMatrix.needsUpdate=true;return}
  const k=Math.max(2,Math.round(f*N)); const curve=new THREE.CatmullRomCurve3(routePts.slice(0,k+1));
  flown=new THREE.Mesh(new THREE.TubeGeometry(curve,Math.max(8,k),.00045,6,false),new THREE.MeshBasicMaterial({color:0x5cc8ff}));scene.add(flown);
  for(let i=0;i<N;i++){ if(i>k&&i%2===0){dm.makeTranslation(routePts[i].x,routePts[i].y,routePts[i].z);dots.setMatrixAt(i,dm)}else dots.setMatrixAt(i,zero)}
  dots.instanceMatrix.needsUpdate=true;
}
/* aircraft */
let plane=null, planeKey="a350"; const LEN=.012;
function setAircraft(key){ if(plane){scene.remove(plane)} planeKey=key; plane=buildAircraft(key); plane.scale.setScalar(LEN/ (TYPES[key].len)); scene.add(plane); }
function placePlane(st){
  const u=toVec(st.pos.lat,st.pos.lon,1).normalize(), e=new THREE.Vector3(0,0,1).cross(u).normalize(), n=u.clone().cross(e);
  const h=st.hdg*R, f=n.clone().multiplyScalar(Math.cos(h)).add(e.clone().multiplyScalar(Math.sin(h))).normalize(), rr=u.clone().cross(f).normalize();
  plane.position.copy(u).multiplyScalar(ALT); plane.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(rr,u,f));
  return {u,e,n,f};
}
/* camera: a focus point on the globe, a heading, a tilt and a distance */
const V={follow:true,F:new THREE.Vector3(1,0,0),psi:0,yawOff:0,pitch:58*R,dist:.12,tF:null,tDist:null};
let heading=0, planeVec=new THREE.Vector3(1,0,0);
function frame(F){const e=new THREE.Vector3(0,0,1).cross(F);if(e.lengthSq()<1e-9)e.set(0,1,0);e.normalize();return{e,n:F.clone().cross(e)}}
function camPlace(){
  const F=V.F.clone().normalize(), {e,n}=frame(F), psi=V.follow?heading*R+V.yawOff:V.psi;
  const g=n.clone().multiplyScalar(Math.cos(psi)).add(e.clone().multiplyScalar(Math.sin(psi)));
  const c=F.clone().multiplyScalar(V.follow?ALT:1).add(g.multiplyScalar(-Math.cos(V.pitch)*V.dist)).add(F.clone().multiplyScalar(Math.sin(V.pitch)*V.dist));
  cam.position.copy(c); cam.up.copy(F); cam.lookAt(F.clone().multiplyScalar(V.follow?ALT:1));
}
function setMode(m){ document.querySelectorAll(".views .tab").forEach(b=>b.classList.remove("on")); }
function viewFollow(){V.follow=true;V.tF=null;V.tDist=.12;V.pitch=58*R;V.yawOff=0;mark("vFollow")}
function viewRoute(){if(!FLIGHT)return;const m=gcPoint(FLIGHT.o,FLIGHT.d,.5);V.follow=false;V.psi=bearing(FLIGHT.o,FLIGHT.d)*R;V.tF=toVec(m.lat,m.lon,1);V.tDist=1.5;V.pitch=80*R;mark("vRoute")}
function mark(id){["vFollow","vRoute"].forEach(i=>$(i).classList.toggle("on",i===id))}
$("vFollow").onclick=viewFollow;$("vRoute").onclick=viewRoute;
/* mouse and touch */
const scr=$("screen"); let drag=null;
scr.addEventListener("contextmenu",e=>e.preventDefault());
scr.addEventListener("pointerdown",e=>{if(e.target.closest(".card,.tab"))return;drag={x:e.clientX,y:e.clientY,btn:e.button};scr.setPointerCapture(e.pointerId);scr.classList.add("drag")});
scr.addEventListener("pointerup",e=>{drag=null;scr.classList.remove("drag")});
scr.addEventListener("pointermove",e=>{
  if(!drag)return; const dx=e.clientX-drag.x, dy=e.clientY-drag.y; drag.x=e.clientX; drag.y=e.clientY;
  if(drag.btn===2){ // right button: pan the view across the globe
    if(V.follow){V.follow=false;V.psi=heading*R+V.yawOff;V.F.copy(planeVec);mark("")}
    V.tF=null; const span=2*V.dist*Math.tan(22.5*R)*Math.min(1,1/Math.max(.2,Math.cos(V.pitch)+.3)); const k=span/scr.clientHeight;
    const F=V.F.clone().normalize(), {e:E,n:Nn}=frame(F), g=Nn.clone().multiplyScalar(Math.cos(V.psi)).add(E.clone().multiplyScalar(Math.sin(V.psi))), rr=F.clone().cross(g).normalize();
    V.F.copy(F.sub(rr.multiplyScalar(dx*k)).add(g.multiplyScalar(dy*k*(1/Math.max(.35,Math.sin(V.pitch)))*.9)).normalize());
  }else{ // left button: turn and tilt around the focus
    if(V.follow)V.yawOff-=dx*.006;else V.psi-=dx*.006; V.pitch=Math.max(6*R,Math.min(88*R,V.pitch+dy*.005));
  }
});
scr.addEventListener("wheel",e=>{e.preventDefault();V.tDist=null;V.dist=Math.max(.012,Math.min(4,V.dist*Math.exp(e.deltaY*.0012)))},{passive:false});
scr.addEventListener("dblclick",e=>{if(!e.target.closest(".card,.tab"))viewFollow()});
/* screen pins */
function pin(el,a){const v=toVec(a.lat,a.lon,1.001),p=v.clone().project(cam),vis=v.clone().normalize().dot(cam.position.clone().normalize())>1/cam.position.length()+.02&&p.z<1;
  el.style.display=vis?"block":"none";el.style.left=((p.x+1)/2*100)+"%";el.style.top=((1-p.y)/2*100)+"%"}
/* labels: cities, countries, seas, landmarks and airports around the view. The set is chosen when the view settles and then only glides with the map, so names never dance while you pan */
const now2=()=>performance.now();
const CAND=[];
DATA.cities.forEach(c=>CAND.push({t:"city",n:c[0],lat:c[1],lon:c[2],s:c[3],v:toVec(c[1],c[2],1.0006)}));
DATA.countries.forEach(c=>CAND.push({t:"country",n:c[0],lat:c[1],lon:c[2],s:c[3]*1e6,v:toVec(c[1],c[2],1.0006)}));
DATA.features.forEach(c=>CAND.push({t:c[3],n:c[0],lat:c[1],lon:c[2],s:c[3]==="poi"?9000:c[3]==="sea"?3000:2500,v:toVec(c[1],c[2],1.0006)}));
DATA.airports.forEach(c=>CAND.push({t:"apt",n:c[3]+" ("+c[0]+")",lat:c[1],lon:c[2],s:20,v:toVec(c[1],c[2],1.0006)}));
CAND.forEach(c=>{c.big=c.t==="city"&&c.s>=2000;c.el=null;c.on=false});
const near=(c,a)=>Math.abs(c.lat-a.lat)<.35&&Math.abs(c.lon-a.lon)<.5;
const lblBox=$("labels"); const MAXL=34;
const chosen=new Set();
function ensureEl(c){
  if(c.el)return c.el;
  const e=document.createElement("div");e.className="lbl "+c.t+(c.big?" big":"")+" off";
  e.innerHTML=(c.t==="city"||c.t==="poi"||c.t==="apt"?"<i></i>":"")+c.n;lblBox.appendChild(e);c.el=e;c.w=e.offsetWidth||c.n.length*scr.clientWidth*.011;return e;
}
function chooseLabels(){
  const d=V.dist, cp=cam.position, cpn=cp.clone().normalize(), hor=1/cp.length(), F=V.F.clone().normalize();
  const thr=Math.cos(Math.min(3.0,Math.max(.03,d*1.5+(V.follow?0:.35))));
  const minPop=d<.3?100:d<.8?400:d<1.8?1500:5000, W=scr.clientWidth, H=scr.clientHeight, px=W*.0135;
  const list=[];
  for(const c of CAND){
    if(c.v.dot(F)<thr)continue;
    if(c.t==="city"&&(c.s<minPop||(FLIGHT&&((FLIGHT&&(near(c,FLIGHT.o)||near(c,FLIGHT.d)))))))continue;
    if(c.t==="apt"&&d>.2)continue;
    if(c.t==="country"&&(d<.15||c.s<(d<1?.2e6:1.0e6)))continue;
    if(c.t==="sea"&&d<.12)continue; if(c.t==="land"&&(d<.06||d>2.5))continue; if(c.t==="poi"&&d>1.4)continue;
    if(c.v.dot(cpn)<hor+(1-hor)*.15)continue;
    list.push(c);
  }
  list.sort((a,b)=>b.s*(b.on?2.5:1)-a.s*(a.on?2.5:1));   // what is already shown keeps its place unless something clearly bigger needs it
  const boxes=[], shown=new Set();
  const hide=[document.querySelector(".card").getBoundingClientRect()], sr=scr.getBoundingClientRect();
  for(const c of list){
    if(shown.size>=MAXL)break;
    const p=c.v.clone().project(cam); if(p.z>1)continue;
    const x=(p.x+1)/2*W, y=(1-p.y)/2*H; if(x<8||x>W-8||y<H*.1||y>H-8)continue;
    ensureEl(c); const h=px*1.7*(c.big?1.25:1), w=c.w+px*.6, pt=c.t==="city"||c.t==="poi"||c.t==="apt";
    const b=[pt?x-px*.5:x-w/2,y-h/2,w,h];
    let hit=false;
    for(const o of boxes){if(b[0]<o[0]+o[2]&&b[0]+b[2]>o[0]&&b[1]<o[1]+o[3]&&b[1]+b[3]>o[1]){hit=true;break}}
    if(!hit)for(const r of hide){const rx=r.left-sr.left,ry=r.top-sr.top;if(b[0]<rx+r.width&&b[0]+b[2]>rx&&b[1]<ry+r.height&&b[1]+b[3]>ry){hit=true;break}}
    if(hit)continue;
    boxes.push(b); shown.add(c);
  }
  for(const c of chosen)if(!shown.has(c)){c.on=false;if(c.el)c.el.classList.add("off");chosen.delete(c)}
  for(const c of shown){if(!c.on){c.on=true;c.el.classList.remove("off");chosen.add(c)}}
}
function placeLabels(){   // every frame: just follow the map
  const cp=cam.position, cpn=cp.clone().normalize(), hor=1/cp.length(), W=scr.clientWidth, H=scr.clientHeight;
  for(const c of chosen){
    const e=c.el, p=c.v.clone().project(cam), x=(p.x+1)/2*W, y=(1-p.y)/2*H;
    const vis=p.z<1&&c.v.dot(cpn)>=hor+(1-hor)*.08&&x>-40&&x<W+40&&y>-20&&y<H+20;
    if(!vis){if(e._v!==0){e.style.visibility="hidden";e._v=0}continue}
    if(e._v!==1){e.style.visibility="";e._v=1}
    const pt=c.t==="city"||c.t==="poi"||c.t==="apt";
    e.style.transform="translate("+Math.round((x-(pt?W*.004:0))*2)/2+"px,"+Math.round(y*2)/2+"px) translate("+(pt?"0,-50%":"-50%,-50%")+")";
  }
}
let lastMoveAt=0, lastChoose=-1e9, dirty=true, sig=null;
function labelsFrame(){
  const now=now2(), f=V.F, s=[V.dist,V.pitch,V.psi,V.yawOff];
  let moving=!sig||s.some((v,i)=>Math.abs(v-sig[i])>1e-5);
  if(!moving&&sig.f&&f.angleTo(sig.f)>.0025*Math.max(.05,V.dist))moving=true;
  s.f=f.clone();sig=s;
  if(moving){lastMoveAt=now;dirty=true}
  const settled=now-lastMoveAt>220;
  if(settled&&(dirty||now-lastChoose>2500)){chooseLabels();lastChoose=now;dirty=false}
  placeLabels();
  return settled;
}
/* loop */
let st=null;
function resize(){const w=canvas.clientWidth,h=canvas.clientHeight;if(canvas.width!==Math.round(w*renderer.getPixelRatio())){renderer.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}}
function tick(){
  resize(); st=liveState(); if(!st){requestAnimationFrame(tick);return}
  const fr=placePlane(st); heading=st.hdg; planeVec.copy(fr.u);
  prog=FLIGHT?Math.max(0,Math.min(1,1-st.distLeft/TOTAL)):0;
  if(Math.abs(prog-lastRoute)>.004){updateRoute(prog);lastRoute=prog}
  if(V.follow){const a=V.dist*.3*Math.max(.3,Math.cos(V.pitch)+.4);V.F.copy(fr.u).multiplyScalar(Math.cos(a)).add(fr.f.clone().multiplyScalar(Math.sin(a))).normalize()}
  if(V.tF){V.F.lerp(V.tF,.08).normalize()} if(V.tDist){V.dist+=(V.tDist-V.dist)*.08;if(Math.abs(V.tDist-V.dist)<.002)V.tDist=null}
  camPlace(); {const settled=labelsFrame();detailTick(settled)} if(FLIGHT){pin($("pinO"),FLIGHT.o);pin($("pinD"),FLIGHT.d)}
  renderer.render(scene,cam); requestAnimationFrame(tick);
}
setAircraft(planeKey);
viewFollow(); V.dist=.12; MAPAPI={setAircraft:k=>{if(k!==planeKey)setAircraft(k)},buildRoute};requestAnimationFrame(tick);
}
/* ---------- numbers ---------- */
const fmtT=m=>{m=((Math.round(m)%1440)+1440)%1440;return String(Math.floor(m/60)).padStart(2,"0")+":"+String(m%60).padStart(2,"0")};
const tzOf=a=>a.tz!=null?a.tz:Math.round(a.lon/15*2)/2;
function update(){
  const s=liveState(); if(!s)return;
  const zulu=(S.zulu!=null?S.zulu/60:(S.local!=null?S.local/60-S.lon/15*60:null)), z=zulu==null?null:zulu+s.dt/60;
  if(FLIGHT){
    const mins=s.distLeft/Math.max(150,s.gs)*60;
    $("ttd").innerHTML=Math.floor(mins/60)+":"+String(Math.floor(mins%60)).padStart(2,"0")+"<small>h:min</small>";
    $("prog").style.width=(prog*100)+"%";
    if(z!=null){$("ltd").textContent=fmtT(z+tzOf(FLIGHT.d)*60);$("lth").textContent=fmtT(z+tzOf(FLIGHT.o)*60);$("eta").textContent=fmtT(z+tzOf(FLIGHT.d)*60+mins)}
    $("dist").innerHTML=Math.round(s.distLeft*1.15078).toLocaleString()+"<small>mi</small> "+Math.round(s.distLeft*1.852).toLocaleString()+"<small>km</small>";
  }
  $("alt").innerHTML=s.alt.toLocaleString()+"<small>ft</small><div class='val' style='margin-top:.6cqw'>"+Math.round(s.alt*.3048).toLocaleString()+"<small>m</small></div>";
  $("gs").innerHTML=Math.round(s.gs*1.15078)+"<small>mph</small> "+Math.round(s.gs*1.852)+"<small>km/h</small> "+s.gs+"<small>kt</small>";
  $("oat").innerHTML=s.oat==null?"--":Math.round(s.oat)+"<small>&deg;C</small> "+Math.round(s.oat*9/5+32)+"<small>&deg;F</small>";
  $("hdg").innerHTML=Math.round(((s.hdg%360)+360)%360)+"<small>&deg;</small>";
}
function setPage(n){page=n;document.querySelectorAll(".page").forEach(p=>p.hidden=+p.dataset.pg!==n);document.querySelectorAll(".tabs .tab").forEach(t=>t.setAttribute("aria-selected",+t.dataset.p===n))}
document.querySelectorAll(".tabs .tab").forEach(t=>t.onclick=()=>setPage(+t.dataset.p));
const AIRPORT={};DATA.airports.forEach(a=>AIRPORT[a[0]]=a);
function kindOf(title,type){
  const s=(title+" "+type).toLowerCase();
  if(/a380|a388|747|b74|a340/.test(s))return "a380";
  if(/a350|a359|a35k|a330|a33|787|b78|767|b76/.test(s))return "a350";
  if(/777|b77/.test(s))return "b777";
  if(/md-?11|dc-?10/.test(s))return "md11";
  if(/146|avro|rj85|rj100/.test(s))return "bae146";
  if(/737|b73|max|a220|e19|e17|crj|erj|757|b75/.test(s))return "b737";
  return "a320";
}
let flightKey=null;
const routeEls=()=>document.querySelectorAll(".tabs,.page[data-pg='0'],#vRoute");
function setFlight(f){
  const key=f?f.origin+">"+f.dest+">"+f.olat+","+f.dlat:"";
  if(key===flightKey)return; flightKey=key;
  if(!f){FLIGHT=null;TOTAL=1;$("pinO").style.display=$("pinD").style.display="none";routeEls().forEach(e=>e.style.display="none");setPage(1);MAPAPI&&MAPAPI.buildRoute();return}
  const oa=AIRPORT[f.origin],da=AIRPORT[f.dest];
  FLIGHT={o:{c:f.origin,n:f.oname||(oa?oa[3]:f.origin),lat:f.olat,lon:f.olon,tz:f.otz},d:{c:f.dest,n:f.dname||(da?da[3]:f.dest),lat:f.dlat,lon:f.dlon,tz:f.dtz}};
  TOTAL=Math.max(1,gcDist(FLIGHT.o,FLIGHT.d));
  $("rO").textContent=f.oc||f.origin;$("rD").textContent=f.dc||f.dest;$("rN").textContent=FLIGHT.d.n;$("pinO").textContent=FLIGHT.o.n;$("pinD").textContent=FLIGHT.d.n;
  routeEls().forEach(e=>e.style.display="");setPage(0);MAPAPI&&MAPAPI.buildRoute();
}
function paShow(on){$("pa").classList.toggle("on",on)}
window.addEventListener("message",e=>{
  if(e.origin!==location.origin||!e.data||e.data.papro!=="map")return;
  const d=e.data, m=d.map, f=d.flight||{};
  paShow(!!(m&&m.pa));
  if(!m){S=null;welcome(f);return}
  S={lat:m.lat,lon:m.lon,hdg:m.hdg,alt:m.alt,gs:m.gs,oat:m.oat,zulu:m.zulu_s,local:m.local_s,at:performance.now()};
  const ok=[f.origin_lat,f.origin_lon,f.dest_lat,f.dest_lon].every(v=>typeof v==="number");
  setFlight(ok&&f.origin&&f.dest?{origin:f.origin,dest:f.dest,oc:f.origin_iata,dc:f.dest_iata,oname:f.origin_name,dname:f.name,olat:f.origin_lat,olon:f.origin_lon,dlat:f.dest_lat,dlon:f.dest_lon,otz:f.origin_tz,dtz:f.dest_tz}:null);
  const k=kindOf(d.title||"",f.aircraft||"");MAPAPI&&MAPAPI.setAircraft(k);
  welcome(f);update();
});
setInterval(()=>{if(auto&&FLIGHT)setPage(1-page)},9000);
setInterval(update,500);
if(window.parent!==window)window.parent.postMessage({papro:"map-ready"},location.origin);

document.body.classList.add("wel");
function welcome(f){
  const on=!S; document.body.classList.toggle("wel",on); if(!on)return;
  const g=f||{}, oa=AIRPORT[g.origin], da=AIRPORT[g.dest];
  $("wF").textContent=g.number||g.callsign||""; $("wO").textContent=g.origin_iata||g.origin||""; $("wD").textContent=g.dest_iata||g.dest||"";
  const e=g.ete_s>0;$("wE").style.display=e?"":"none";if(e){const m=Math.round(g.ete_s/60);$("wT").textContent=Math.floor(m/60)+" h "+String(m%60).padStart(2,"0")+" min"}
}

$("home").onclick=()=>{window.parent.postMessage({papro:"map-home"},location.origin)};

</script></body></html>"""
