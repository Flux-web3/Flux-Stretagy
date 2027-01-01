// node run.mjs bin start(ms) end(ms) chartTF ltf mintick type cur src out inputsJSON [labels]
import {readFileSync,writeFileSync} from "node:fs"; import {BaseProvider,Indicator,PineTS} from "/tmp/claude-0/s/455726357394/scratchpad/work/node_modules/pinets/dist/pinets.labfast.es.js";
const M=60000,[,,bin,st,en,tf,ltf,tick,type,cur,srcf,out,inp="{}",lab=""]=process.argv; const S=+st,E=+en;
const b=readFileSync(bin),A=new Float64Array(b.buffer,b.byteOffset,b.byteLength/8),n=A.length/5;
const lb=t=>{let l=0,h=n;while(l<h){const m=(l+h)>>1;A[m*5]<t?l=m+1:h=m}return l};
const floorB=(t,q)=>{const d=new Date(t);if("DWM".includes(q)){d.setUTCHours(0,0,0,0);if(q=="W")d.setUTCDate(d.getUTCDate()-(d.getUTCDay()+6)%7);if(q=="M")d.setUTCDate(1);return+d}const z=+q*M;return Math.floor(t/z)*z};
const endB=(t,q)=>{if(q=="M"){const d=new Date(t);d.setUTCMonth(d.getUTCMonth()+1);return+d}return t+(q=="W"?10080:q=="D"?1440:+q)*M};
const agg=(q,a,z)=>{const o=[];let c=null;for(let i=a;i<z;i++){const t=A[i*5],k=floorB(t,q);if(!c||c.openTime!==k){c={openTime:k,open:A[i*5+1],high:A[i*5+2],low:A[i*5+3],close:A[i*5+4],volume:1,closeTime:endB(k,q),quoteAssetVolume:0,numberOfTrades:1,takerBuyBaseAssetVolume:0,takerBuyQuoteAssetVolume:0,ignore:0};o.push(c)}else{const h=A[i*5+2],l=A[i*5+3];if(h>c.high)c.high=h;if(l<c.low)c.low=l;c.close=A[i*5+4]}}return o};
const z=lb(E),hist=lb(S-400*864e5),s0=lb(floorB(S,tf)),ltf0=lb(S-864e5); const cache=new Map();
class P extends BaseProvider{constructor(){super({requiresApiKey:false,providerName:"Lab"})}
getSupportedTimeframes(){return new Set(["1","2","3","5","15","30","60","120","180","240","D","W","M"])}
async _getMarketDataNative(_,t,l,s,e){let r=cache.get(t);if(!r){r=agg(t,["1","2","3","5"].includes(t)?ltf0:["15","30"].includes(t)?Math.max(hist,ltf0-60000):hist,z);cache.set(t,r)}if(s!==undefined)r=r.filter(x=>x.openTime>=s);if(e!==undefined)r=r.filter(x=>x.openTime<=e);if(Number.isFinite(l)&&l>0)r=r.slice(-l);return r}
async getSymbolInfo(t){return{description:t,main_tickerid:"LAB:"+t,prefix:"LAB",root:t,ticker:t,tickerid:"LAB:"+t,type,basecurrency:"X",currency:cur,country:"",timezone:"Etc/UTC",session:"24x7",volumetype:"base",mincontract:1,minmove:1,mintick:+tick,pointvalue:1,pricescale:Math.round(1/+tick)}}}
let src=readFileSync(srcf,"utf8"); for(const[k,v]of Object.entries({entryLowerTimeframe1:ltf,...JSON.parse(inp)})){const re=new RegExp("^((?:bool|int|float|string) "+k+" = input[.a-z]*\\()([^,]+)","m");if(!re.test(src))throw Error("input "+k);src=src.replace(re,(_,a)=>a+(typeof v=="string"?JSON.stringify(v):String(v)))}
const nb=agg(tf,s0,z).length,t0=Date.now(); const pine=new PineTS(new P(),"T",tf,nb); pine.setAlertMode("all");
const ctx=await pine.run(src);
const r={secs:(Date.now()-t0)/1000,bars:nb,alerts:(ctx.alerts??[]).map(a=>a.message).filter(m=>/^T\|/.test(m))};
if(lab){r.labels=(ctx.plots?.["__labels__"]?.data?.[0]?.value||[]).map(i=>({x:i.x,y:i.y,text:i.text}));r.ohlc=agg(tf,s0,z).map(b=>[b.openTime,b.open,b.high,b.low,b.close])}
writeFileSync(out,JSON.stringify(r));
