// usage: node run.mjs sc/name.csv tf out.json [guard] [inputsJSON]
import {readFile,writeFile} from "node:fs/promises"; import {BaseProvider,Indicator,PineTS} from "pinets";
const M=60000;
const floorB=(t,tf)=>{const d=new Date(t);if("DWM".includes(tf)){d.setUTCHours(0,0,0,0);if(tf=="W")d.setUTCDate(d.getUTCDate()-(d.getUTCDay()+6)%7);if(tf=="M")d.setUTCDate(1);return+d}const n=+tf*M;return Math.floor(t/n)*n};
const endB=(t,tf)=>{if(tf=="M"){const d=new Date(t);d.setUTCMonth(d.getUTCMonth()+1);return+d}return t+(tf=="W"?10080:tf=="D"?1440:+tf)*M};
const agg=(m,tf)=>{const o=new Map();for(const b of m){const k=floorB(b.openTime,tf);let c=o.get(k);if(!c){c={...b,openTime:k,closeTime:endB(k,tf)};o.set(k,c)}else{c.high=Math.max(c.high,b.high);c.low=Math.min(c.low,b.low);c.close=b.close;c.volume+=b.volume}}return[...o.values()]};
const [,,csv,tf,out,guard="",inp="{}"]=process.argv;
const m=(await readFile(csv,"utf8")).trim().split("\n").map(l=>{const[t,o,h,lo,c]=l.split(",").map(Number);return{openTime:t,open:o,high:h,low:lo,close:c,volume:100,closeTime:t+M,quoteAssetVolume:0,numberOfTrades:1,takerBuyBaseAssetVolume:0,takerBuyQuoteAssetVolume:0,ignore:0}});
class P extends BaseProvider{constructor(){super({requiresApiKey:false,providerName:"Syn"});this.d=new Map();for(const t of["1","2","3","5","15","30","60","120","180","240","D","W","M"])this.d.set(t,agg(m,t))}
getSupportedTimeframes(){return new Set(this.d.keys())}
async _getMarketDataNative(_,t,l,s,e){let b=this.d.get(t);if(!b)throw Error("no "+t);if(s!==undefined)b=b.filter(x=>x.openTime>=s);if(e!==undefined)b=b.filter(x=>x.openTime<=e);if(Number.isFinite(l)&&l>0)b=b.slice(-l);return b}
async getSymbolInfo(t){return{description:"Synthetic",main_tickerid:"SYN:"+t,prefix:"SYN",root:t,ticker:t,tickerid:"SYN:"+t,type:"forex",basecurrency:"EUR",currency:"USD",country:"",timezone:"Etc/UTC",session:"24x7",volumetype:"base",mincontract:1,minmove:1,mintick:0.00001,pointvalue:1,pricescale:100000}}}
let src=await readFile("src.pine","utf8");
if(guard=="guard"){const a="candidateParentObId != scannerState.fLastConfirmedParentObId";if(src.split(a).length!=2)throw Error("arm");src=src.replace(a,`(na(scannerState.fLastConfirmedParentObId) or ${a})`)}
const p=new P();const n=p.d.get(tf).length;const pine=new PineTS(p,"EURUSD",tf,n);pine.setAlertMode("all");
const ctx=await pine.run(new Indicator(src,JSON.parse(inp)));
const pick=k=>(ctx.plots?.[k]?.data?.[0]?.value||[]).map(i=>{const r={};for(const f of["x","y","x1","y1","x2","y2","left","top","right","bottom","text"])if(i&&i[f]!==undefined)r[f]=i[f];return r});
const last=s=>{const d=s?.data??s;return Array.isArray(d)?d[d.length-1]:d};
const vars={};for(const[k,v]of Object.entries(ctx.var)){const x=last(v);const name=k.replace(/^glb1_/,"");if(/^(firstLegEntryOb|breaker|liquidityLevel|sweep|bias|bull|bear|mitigation|parent|.*Sweep)/i.test(name)){if(x?.array)vars[name]=[...x.array].map(q=>typeof q=="object"&&q?null:q);else if(typeof x!="object")vars[name]=x}if(name=="entryScanner1")vars[name]=Object.fromEntries(Object.entries(x).filter(([a])=>!a.startsWith("_")&&a!="context").map(([a,b])=>[a,b?.array?[...b.array]:b]))}
await writeFile(out,JSON.stringify({bars:p.d.get(tf).map(b=>[b.openTime,b.open,b.high,b.low,b.close]),labels:pick("__labels__"),lines:pick("__lines__"),boxes:pick("__boxes__"),alerts:ctx.alerts.map(a=>({m:a.message,b:a.bar_index})),vars}));
