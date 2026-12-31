const fs=require("fs"),R=(process.env.SITE||"D:/portfolio/datawithowais.github.io/"),O=R+"cities/data/";
fs.mkdirSync(O,{recursive:true});
const un=s=>s.replace(/&#x27;|&#39;/g,"'").replace(/&amp;/g,"&").replace(/&quot;/g,'"').replace(/&lt;/g,"<").replace(/&gt;/g,">");
const q=v=>{v=v==null?"":String(v);return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
const km=(a,b)=>Math.hypot((a[2]-b[2])*110.57,(a[3]-b[3])*111.32*Math.cos((a[2]+b[2])/2*Math.PI/180));
const C=[],S=[],L=[],Q=[];const bad=[];
const LIST=JSON.parse(fs.readFileSync(R+"cities/cities.json","utf8")).map(x=>x[1]);   // only cities in the current list, never an old folder
for(const c of LIST.filter(d=>fs.existsSync(R+"cities/"+d+"/map.json")).sort()){
 const j=JSON.parse(fs.readFileSync(R+"cities/"+c+"/map.json","utf8")),h=fs.readFileSync(R+"cities/"+c+"/index.html","utf8");
 const t=un((h.match(/This map shows[\s\S]*?<\/p>/)||[""])[0].replace(/<[^>]+>/g,"")).replace(/\s+/g," ").trim();
 const m=t.match(/^This map shows ([\d,]+) (metro|light rail|monorail) lines? and ([\d,]+) stations? in (.+?), ([A-Z][^,.]+?)(?:, run as (.+?))?\.(?: |$)/);
 if(!m){bad.push(c+" :: "+(t.match(/This map shows .{0,160}/)||[""])[0]);continue}
 const city=m[4],country=m[5],kind=m[2],op=m[6]||"";
 const nl=+m[1].replace(/,/g,""),ns=+m[3].replace(/,/g,"");
 if(nl!==j.L.length||ns!==j.S.length)bad.push(c+" count page "+nl+"/"+ns+" file "+j.L.length+"/"+j.S.length);
 const id=i=>c+"-"+String(i+1).padStart(3,"0");
 j.S.forEach((s,i)=>S.push([id(i),city,country,kind,s[0],s[1]&&s[1]!==s[0]?s[1]:"",s[2],s[3],s[4].length,s[4].map(k=>j.L[k][0]).join(" | ")]));
 const gaps=new Map();
 j.L.forEach((l,k)=>{const lid=c+"-L"+String(k+1).padStart(2,"0"),v=l[2].slice().sort((a,b)=>b.length-a.length)[0];const set=new Set(l[2].flat());let len=0;const seen=new Set();
  l[2].forEach((b,bi)=>b.forEach((x,p)=>{Q.push([lid,city,country,l[0],bi+1,p+1,id(x),j.S[x][0],j.S[x][2],j.S[x][3]]);if(p){const y=b[p-1],key=Math.min(x,y)+"_"+Math.max(x,y);const d=km(j.S[x],j.S[y]);gaps.set(key,d);if(!seen.has(key)){seen.add(key);len+=d}}}));
  L.push([lid,city,country,kind,l[0],l[1]||"",set.size,len.toFixed(1),j.S[v[0]][0],j.S[v[v.length-1]][0]])});
 const g=[...gaps.values()].sort((a,b)=>a-b),md=g.length?(g.length%2?g[(g.length-1)/2]:(g[g.length/2-1]+g[g.length/2])/2):null;
 C.push([c,city,country,kind,op,j.L.length,j.S.length,j.S.filter(s=>s[4].length>1).length,md==null?"":md.toFixed(2),g.length?g[g.length-1].toFixed(2):"","https://datawithowais.github.io/cities/"+c+"/"]);
}
const w=(f,h,r)=>fs.writeFileSync(O+f,"\ufeff"+[h,...r].map(x=>x.map(q).join(",")).join("\n")+"\n");
w("metro_cities.csv",["city_id","city","country","system_type","network_name","lines","stations","interchange_stations","median_station_spacing_km","longest_station_gap_km","map_url"],C);
w("metro_stations.csv",["station_id","city","country","system_type","station_name","local_name","latitude","longitude","lines_count","lines"],S);
w("metro_lines.csv",["line_id","city","country","system_type","line_name","line_colour","stations","length_km_straight","first_station","last_station"],L);
w("metro_line_stations.csv",["line_id","city","country","line_name","branch","sequence","station_id","station_name","latitude","longitude"],Q);
console.log("cities",C.length,"stations",S.length,"lines",L.length,"rows",Q.length,"countries",new Set(C.map(x=>x[2])).size);console.log(bad.join("\n"));
console.log([...new Set(C.map(x=>x[2]))].sort().join("; "));
