/* One day of New York's buses. Drawing and time keeping, shared by the page and the video. */
(function(){
const K=2*Math.PI;
function dec(s){const o=[];let v=0,h=0;for(let i=0;i<s.length;i++){const c=s.charCodeAt(i)-63;v|=(c&31)<<h;if(c&32)h+=5;else{o.push(v&1?~(v>>1):v>>1);v=h=0}}return o}
const run=a=>{let q=0;return a.map(v=>q+=v)};
const hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),mix=(a,b,k)=>`rgb(${hex(a).map((v,i)=>Math.round(v+(hex(b)[i]-v)*k)).join(',')})`;
const NIGHT={water:'#0e1828',land:'#1d2c44',other:'#162337',road:'#5f789c'},DAY={water:'#c3d6e1',land:'#fbfcfb',other:'#e3eaec',road:'#8ea2af'};
const DOT={night:'#ffcf6b',day:'#1747a6'},HI={night:'#ff5533',day:'#d9391b'};
/* sunrise and sunset in New York on 21 October: 7:13 am and 6:06 pm */
const light=t=>{t/=3600;const s=(a,b)=>Math.min(1,Math.max(0,(t-a)/(b-a))),e=k=>k*k*(3-2*k);return e(s(6.45,7.45))*(1-e(s(17.85,18.85)))};
class Day{
 constructor(j){
  this.S=j.s.map(s=>{const a=dec(s),n=a.length/2,x=new Float32Array(n),y=new Float32Array(n),c=new Float32Array(n);let u=0,v=0;for(let i=0;i<n;i++){u+=a[2*i];v+=a[2*i+1];x[i]=u*2;y[i]=v*2;c[i]=i?c[i-1]+Math.hypot(x[i]-x[i-1],y[i]-y[i-1]):0}return{x,y,c}});
  this.P=j.p.map(p=>({s:p[0],t:Float32Array.from(run(dec(p[1])),v=>v*15),d:Float32Array.from(run(dec(p[2])),v=>v*10)}));
  this.t=Int32Array.from(run(dec(j.t)),v=>v*15);this.tp=Int32Array.from(dec(j.tp));this.tr=Int32Array.from(dec(j.tr));this.R=j.r;this.n=this.t.length;
  this.e=this.t.map((v,i)=>v+this.P[this.tp[i]].t.at(-1));
  this.B=Array.from({length:144},()=>[]);for(let i=0;i<this.n;i++)for(let b=Math.floor(this.t[i]/600);b<=Math.floor(this.e[i]/600);b++){const q=this.B[b%144];if(q.at(-1)!==i)q.push(i)}
  const ring=(L)=>{const p=new Path2D();for(const g of L)for(const r of g){for(let i=0;i<r.length;i+=2)i?p.lineTo(r[i]*10,r[i+1]*10):p.moveTo(r[0]*10,r[1]*10);p.closePath()}return p};
  this.city=ring(j.land.city);this.other=ring(j.land.other);this.road=new Path2D();const seen=new Set();for(const s of this.S){let open=false;for(let i=1;i<s.x.length;i++){const a=(Math.round(s.x[i-1]/6)+9000)*20000+Math.round(s.y[i-1]/6)+9000,b=(Math.round(s.x[i]/6)+9000)*20000+Math.round(s.y[i]/6)+9000,k=a<b?a+'_'+b:b+'_'+a;if(seen.has(k)){open=false;continue}seen.add(k);if(!open)this.road.moveTo(s.x[i-1],s.y[i-1]);this.road.lineTo(s.x[i],s.y[i]);open=true}}
  this.count=new Uint16Array(1440);for(let m=0;m<1440;m++)this.count[m]=this.active(m*60).length;this.max=Math.max(...this.count)}
 trace(p,s){p.moveTo(s.x[0],s.y[0]);for(let i=1;i<s.x.length;i++)p.lineTo(s.x[i],s.y[i])}
 rel(i,t){let r=t-this.t[i];if(r<0)r+=86400;const L=this.e[i]-this.t[i];return r<L?r:r-86400>=0&&r-86400<L?r-86400:-1}
 active(t){t=((t%86400)+86400)%86400;return this.B[Math.floor(t/600)].filter(i=>this.rel(i,t)>=0)}
 dist(i,r){const p=this.P[this.tp[i]];if(r<=0)return p.d[0];const T=p.t;let k=1;while(k<T.length-1&&T[k]<r)k++;return p.d[k-1]+(p.d[k]-p.d[k-1])*Math.min(1,(r-T[k-1])/((T[k]-T[k-1])||1))}
 xy(i,d){const s=this.S[this.P[this.tp[i]].s],c=s.c;let a=0,b=c.length-1;while(b-a>1){const m=a+b>>1;c[m]<=d?a=m:b=m}const k=Math.max(0,Math.min(1,(d-c[a])/((c[b]-c[a])||1)));return[s.x[a]+(s.x[b]-s.x[a])*k,s.y[a]+(s.y[b]-s.y[a])*k,a]}
 pos(i,t){return this.xy(i,this.dist(i,Math.max(0,this.rel(i,t))))}
 path(i,d0,d1){const s=this.S[this.P[this.tp[i]].s],A=this.xy(i,d0),B=this.xy(i,d1),o=[[A[0],A[1]]];for(let k=A[2]+1;k<=B[2];k++)o.push([s.x[k],s.y[k]]);o.push([B[0],B[1]]);return o}
 points(g,W,H,q,u,rgb){
  if(this.G===undefined){const c=document.createElement('canvas'),l=c.getContext('webgl',{premultipliedAlpha:true,antialias:false,preserveDrawingBuffer:true});this.G=null;if(l){const sh=(t,s)=>{const o=l.createShader(t);l.shaderSource(o,s);l.compileShader(o);return o},p=l.createProgram();l.attachShader(p,sh(l.VERTEX_SHADER,'attribute vec4 a;uniform vec3 w;varying float s,o;void main(){gl_Position=vec4(a.x/w.x*2.-1.,1.-a.y/w.y*2.,0.,1.);s=a.z*w.z;o=a.w;gl_PointSize=s+2.;}'));l.attachShader(p,sh(l.FRAGMENT_SHADER,'precision mediump float;uniform vec3 c;varying float s,o;void main(){float k=o*clamp(s*.5+.5-length(gl_PointCoord-.5)*(s+2.),0.,1.);gl_FragColor=vec4(c*k,k);}'));l.linkProgram(p);if(l.getProgramParameter(p,l.LINK_STATUS)){l.useProgram(p);l.bindBuffer(l.ARRAY_BUFFER,l.createBuffer());const a=l.getAttribLocation(p,'a');l.enableVertexAttribArray(a);l.vertexAttribPointer(a,4,l.FLOAT,false,0,0);l.enable(l.BLEND);l.blendFunc(l.ONE,l.ONE_MINUS_SRC_ALPHA);this.G={c,l,w:l.getUniformLocation(p,'w'),k:l.getUniformLocation(p,'c')}}}}
  const G=this.G;if(G&&!G.l.isContextLost()){const l=G.l,a=Math.round(W*q),b=Math.round(H*q);if(G.c.width!==a||G.c.height!==b){G.c.width=a;G.c.height=b}l.viewport(0,0,a,b);l.clearColor(0,0,0,0);l.clear(l.COLOR_BUFFER_BIT);l.uniform3f(G.w,W,H,q);l.uniform3f(G.k,rgb[0]/255,rgb[1]/255,rgb[2]/255);l.bufferData(l.ARRAY_BUFFER,u,l.DYNAMIC_DRAW);l.drawArrays(l.POINTS,0,u.length/4);g.save();g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(G.c,0,0);g.restore();return}
  g.fillStyle=`rgb(${rgb})`;for(let i=0;i<u.length;i+=4){if(u[i+3]<.12)continue;g.globalAlpha=u[i+3];const s=u[i+2];g.fillRect(u[i]-s/2,u[i+1]-s/2,s,s)}g.globalAlpha=1}
 /* v: {x,y,k} centre in metres and pixels per metre. o: tail (seconds), hi (route), dim, r (dot size), dark (0..1 override) */
 draw(g,W,H,t,v,o={}){
  t=((t%86400)+86400)%86400;const q=o.px||1,l=o.light??light(t),X=x=>W/2+(x-v.x)*v.k,Y=y=>H/2-(y-v.y)*v.k,day=l>.5,dot=l<.42?DOT.night:l>.58?DOT.day:mix(DOT.night,DOT.day,(l-.42)/.16),hi=day?HI.day:HI.night;
  const world=g=>g.setTransform(q*v.k,0,0,-q*v.k,q*(W/2-v.x*v.k),q*(H/2+v.y*v.k)),lq=Math.round(l*40)/40,key=[W,H,q,v.x,v.y,v.k,lq,o.road,o.hi!=null].join();
  if(this.key!==key){this.key=key;const c=this.cv||(this.cv=document.createElement('canvas'));if(c.width!==Math.round(W*q)||c.height!==Math.round(H*q)){c.width=Math.round(W*q);c.height=Math.round(H*q)}const g=c.getContext('2d');g.globalAlpha=1;g.setTransform(q,0,0,q,0,0);g.fillStyle=mix(NIGHT.water,DAY.water,lq);g.fillRect(0,0,W,H);world(g);
   g.fillStyle=mix(NIGHT.other,DAY.other,lq);g.fill(this.other,'evenodd');g.fillStyle=mix(NIGHT.land,DAY.land,lq);g.fill(this.city,'evenodd');g.lineWidth=(o.road||.7)/v.k;g.lineJoin='round';g.lineCap='round';g.globalAlpha=o.hi!=null?.2:.32;g.strokeStyle=mix(NIGHT.road,DAY.road,lq);g.stroke(this.road)}
  g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.drawImage(this.cv,0,0);world(g);g.lineJoin='round';g.lineCap='round';
  const A=this.active(t),r=o.r||1.7,R=o.hi,on=[];
  if(R!=null){const seen=new Set();g.globalAlpha=.55;g.strokeStyle=hi;g.lineWidth=(o.hr||2)/v.k;g.beginPath();for(let i=0;i<this.n;i++)if(this.tr[i]===R){const s=this.P[this.tp[i]].s;if(!seen.has(s)){seen.add(s);this.trace(g,this.S[s])}}g.stroke()}
  g.setTransform(q,0,0,q,0,0);const dm=o.dim??(R!=null||o.solo!=null?1:0),pad=40,hit=[],tail=o.tail||0;
  const F=1-.66*dm,rgb=dot[0]==='#'?hex(dot):dot.match(/\d+/g).map(Number);let u=this.buf||(this.buf=new Float32Array(4*140000)),m=0;const put=(x,y,s,a)=>{if(m+4>u.length)return;u[m++]=x;u[m++]=y;u[m++]=s;u[m++]=a},hd=[];
  for(const i of A){const e=this.rel(i,t),d1=this.dist(i,e),p=this.xy(i,d1),x=X(p[0]),y=Y(p[1]);if(x<-pad||y<-pad||x>W+pad||y>H+pad)continue;hit.push([x,y,i]);if(this.tr[i]===R||i===o.solo){on.push([x,y]);continue}hd.push(x,y);
   if(tail){const d0=this.dist(i,e-tail),n=Math.min(60,Math.ceil((d1-d0)*v.k/(r*.55)));for(let j=n-1;j>0;j--){const w=this.xy(i,d1-(d1-d0)*j/n),k=1-j/n;put(X(w[0]),Y(w[1]),r*1.5,(o.ta||.34)*k*k*F)}}}
  for(let i=0;i<hd.length;i+=2)put(hd[i],hd[i+1],r*2,F);
  this.points(g,W,H,q,u.subarray(0,m),rgb);
  g.globalAlpha=1;for(const[x,y]of on){g.beginPath();g.arc(x,y,Math.max(r*2,o.hd||5),0,K);g.fillStyle=hi;g.fill();g.lineWidth=1.8*(o.ring||1);g.strokeStyle=mix(NIGHT.land,DAY.land,l);g.stroke()}
  this.hit=hit;this.l=l;return A.length}
}
window.BusDay={Day,light,clock:t=>{t=((t%86400)+86400)%86400;const h=Math.floor(t/3600),m=Math.floor(t%3600/60);return[(h%12||12)+':'+String(m).padStart(2,'0'),h<12?'am':'pm']},mix,NIGHT,DAY,DOT,HI,box:{x:-3200,y:650,w:47400,h:47000}};
})();
