function audit(){
const h=1/8,d=1,eps=1/4096,s3=Math.sqrt(3),assert=(v,m)=>{if(!v)throw Error(m)};
function cycle(r,c,lambda,n,error,k){let x=[+(c==="A"),+(c==="B"),0,0,0,r],peak=Math.abs(r),stockErr=0,dt=h/n;
 const rhs=([a,b,f,p,q,r])=>{let m=Math.tanh(r);return [(1+m)*f-s3*p,(1-m)*f-s3*q,-(1+m)*a-(1-m)*b,s3*a,s3*b,-2*f*(a-b)-lambda*r]};
 const add=(x,y,k)=>x.map((v,i)=>v+k*y[i]);
 for(let i=0;i<n;i++){const a=rhs(x),b=rhs(add(x,a,dt/2)),c=rhs(add(x,b,dt/2)),e=rhs(add(x,c,dt));x=x.map((v,j)=>v+dt*(a[j]+2*b[j]+2*c[j]+e[j])/6);peak=Math.max(peak,Math.abs(x[5]));stockErr=Math.max(stockErr,Math.abs(x.slice(0,5).reduce((a,b)=>a+b*b,0)-1))}
 let v=x[5]*Math.exp(-lambda*d),v0=v;
 if(error==="quantized")v=Math.round(v*2048)/2048;
 else if(error==="plus")v+=eps;
 else if(error==="minus")v-=eps;
 else if(error==="alternating")v+=(k%2===0?eps:-eps);
 assert(Math.abs(v-v0)<=eps+1e-14,"error envelope");return {r:v,peak,stockErr}
}
const schedules=[["64A64B","A".repeat(64)+"B".repeat(64),64],["alternating","AB".repeat(64),null],["512A512B","A".repeat(512)+"B".repeat(512),512]];
const variants=[["original",0,"none"],["leaky",1/4,"none"],["quantized",1/4,"quantized"],["plus",1/4,"plus"],["minus",1/4,"minus"],["alternating_error",1/4,"alternating"]];
let summary=[],traces={};for(const [name,seq,sw] of schedules)for(const [v,lambda,err] of variants){let prior=null;for(const n of [32,64]){let r=0,peak=0,postPeak=0,stockErr=0,reversal=null,trace=[0],min=0,max=0;
 for(let k=0;k<seq.length;k++){let a=cycle(r,seq[k],lambda,n,err,k);r=a.r;trace.push(r);peak=Math.max(peak,a.peak);postPeak=Math.max(postPeak,Math.abs(r));stockErr=Math.max(stockErr,a.stockErr);min=Math.min(min,r);max=Math.max(max,r);if(sw!==null&&k>=sw&&r<0&&reversal===null)reversal=k-sw+1;if(lambda){assert(Math.abs(r)<=1/5,"post-idle cap");assert(a.peak<=79/320,"training cap")}}
 if(lambda&&sw!==null)assert(reversal!==null&&reversal<=31,"reversal proof");
 let row={schedule:name,variant:v,n,afterA:sw===null?null:trace[sw],final:r,reversal,peak,postPeak,min,max,maxStockError:stockErr,maxGainBias:Math.tanh(postPeak),terminalCurvature:-((1+Math.tanh(r))**2+3),idleHalfLife:lambda?Math.log(2)/lambda:null};
 if(n===64){row.finalRefinementDifference=Math.abs(r-prior.final);row.maxTraceRefinementDifference=Math.max(...trace.map((t,i)=>Math.abs(t-prior.trace[i])));summary.push(row);traces[name+"_"+v]=trace}else prior={final:r,trace}
 }}
 assert(4096n*4n**31n<5n**32n,"exact reversal bound");
 return {summary,traces,proof:{h:"1/8",d:"1",lambda:"1/4",epsilon:"1/4096",cycleCap:"1/5",trainingCap:"79/320",minimumTrainingContributionAfterIdle:"1/2048",netSignedContribution:"1/4096",maxReversalCycles:31},totalRuns:36,totalCycles:2*6*(128+128+1024)};
}
console.log(JSON.stringify(audit(),null,2));
