function audit(){
 const assert=(x,m)=>{if(!x)throw Error(m)},cs=[[0,1,2,3],[0,1,2,4],[0,1,3,5]],ss=new Map();
 for(const c of cs)for(let j=1;j<16;j++){let t=c.filter((_,i)=>j&(1<<i));ss.set(t.join(","),t)}
 const s=[...ss.values()].sort((a,b)=>a.length-b.length||a.join(",").localeCompare(b.join(","))),idx=new Map(s.map((a,i)=>[a.join(","),i])),n=s.length,C=idx.get("0,1,2,3"),L=idx.get("0,1,2,4"),R=idx.get("0,1,3,5"),F=[idx.get("0,1,2"),idx.get("0,1,3")],T=[L,R],H=n+2,lambda=1/4,eps=1/4096;
 const g=s.map((a,i)=>i===R||i===F[1]?-1:1),D=Array.from({length:n},()=>Array(n).fill(0));
 for(let j=0;j<n;j++)if(s[j].length>1)for(let k=0;k<s[j].length;k++){const i=idx.get(s[j].filter((_,a)=>a!==k).join(","));D[i][j]=(-1)**k*g[i]*g[j]}
 const A=D.map((a,i)=>a.map((v,j)=>v-D[j][i])),links=A.map(a=>a.map((v,j)=>[j,v]).filter(x=>x[1]));for(let j=0;j<n;j++)for(let i=0;i<n;i++)assert(D[i].reduce((z,v,k)=>z+v*D[k][j],0)===0,"nilpotent");
 assert(T.every((t,k)=>A[t][F[k]]===1&&A[C][F[k]]===1),"gauge");
 const sq=x=>x.reduce((a,b)=>a+b*b,0),stock=x=>sq(x.slice(0,H))+x[H],prep=(i,amp,r=[0,0],loss=0)=>Array.from({length:n+3},(_,j)=>j===n?r[0]:j===n+1?r[1]:j===H?loss:j===i?amp:0);
 function rhs(x,mode){let y=links.map(a=>a.reduce((z,[j,v])=>z+v*x[j],0));y.push(0,0,0);for(let k=0;k<2;k++){let r=x[n+k],m=mode==="passive"?0:Math.tanh(r),a=x[T[k]],b=x[C],f=x[F[k]],w=(1+m)*a-(1-m)*b; y[T[k]]+=m*f;y[C]-=m*f;y[F[k]]+=-m*a+m*b;if(mode==="live"){y[F[k]]+=2*r*w;y[n+k]=-2*f*w-lambda*r;y[H]+=2*lambda*r*r}}return y}
 function run(x,t,N,mode){let dt=t/N,S=stock(x),err=0;const add=(a,b,k)=>a.map((v,i)=>v+k*b[i]);for(let i=0;i<N;i++){let a=rhs(x,mode),b=rhs(add(x,a,dt/2),mode),c=rhs(add(x,b,dt/2),mode),d=rhs(add(x,c,dt),mode);x=x.map((v,j)=>v+dt*(a[j]+2*b[j]+2*c[j]+d[j])/6);err=Math.max(err,Math.abs(stock(x)-S))}return {x,err}}
 let seed=0x5eeda123;const rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296};
 const histories=Array.from({length:128},(_,i)=>{let label=i%2===0?0:1;return{label,events:Array.from({length:16},()=>({sender:rng()<.75?label:1-label,amp:[.75,1,1.25][Math.floor(3*rng())],h:[3/32,1/8,5/32][Math.floor(3*rng())]}))}});
 function trial(h,N){let r=[0,0],H0=0,I=0,O=0,err=0,led=0,ema=[0,0],count=[0,0];for(const e of h.events){const z=run(prep(T[e.sender],e.amp,r,H0),e.h,N,"live");I+=e.amp**2;O+=sq(z.x.slice(0,n));let old=z.x.slice(n,H);r=old.map(v=>v*Math.exp(-lambda));H0=z.x[H]+sq(old)-sq(r);err=Math.max(err,z.err);led=Math.max(led,Math.abs(sq(r)+H0+O-I));assert(sq(r)<=25/8+1e-10,"memory stock cap");ema=ema.map((v,j)=>v*Math.exp(-lambda*(e.h+1))+(e.sender===j?e.amp**2*e.h**2*Math.exp(-lambda):0));count[e.sender]++}
 const live=run(prep(C,1,r,H0),1/8,N,"live"),frozen=run(prep(C,1,r,H0),1/8,N,"frozen"),passive=run(prep(C,1),1/8,N,"passive");
 const score=x=>x[R]-x[L];return {label:h.label,r,live:score(live.x),frozen:score(frozen.x),passive:score(passive.x),ema:ema[0]-ema[1],majority:count[0]-count[1],maxStock:Math.max(err,live.err,frozen.err,passive.err),maxLedger:led,curvature:(1+2*r[0])*(1-Math.tanh(r[0])**2)-(1+2*r[1])*(1-Math.tanh(r[1])**2)};
 }
 const a=histories.map(h=>trial(h,16)),b=histories.map(h=>trial(h,32));const score=(v,label)=>Math.abs(v)<=1e-12?2:((v>0?0:1)===label?0:1);
 function metrics(rows,key,offset=0){let counts=[0,0,0],confusion=[[0,0,0],[0,0,0]];for(const r of rows){let v=r[key]+offset,c=score(v,r.label);counts[c]++;let p=Math.abs(v)<=1e-12?2:v>0?0:1;confusion[r.label][p]++}return {correct:counts[0],incorrect:counts[1],abstain:counts[2],confusion,halfCreditAccuracy:(counts[0]+counts[2]/2)/rows.length}}
 const summary={};for(const k of ["live","frozen","passive","ema","majority","curvature"]){summary[k]={clean:metrics(b,k),coarse:metrics(a,k),maxRefinement:Math.max(...b.map((v,i)=>Math.abs(v[k]-a[i][k])))};if(["live","frozen","passive"].includes(k)){summary[k].plus=metrics(b,k,eps);summary[k].minus=metrics(b,k,-eps);summary[k].robustCorrect=b.filter(v=>(v.label===0?1:-1)*v[k]>eps+1e-12).length}}
 const diagnostics={liveEmaSignAgreement:b.filter(v=>Math.sign(v.live)===Math.sign(v.ema)).length,frozenInvertedCorrect:b.filter(v=>score(-v.frozen,v.label)===0).length,maxAbsFrozen:Math.max(...b.map(v=>Math.abs(v.frozen))),liveCurvatureSignAgreement:b.filter(v=>Math.sign(v.live)===Math.sign(v.curvature)).length};
 return {dimensions:[1,2,3,4].map(d=>s.filter(x=>x.length===d).length),histories,rows:b,summary,diagnostics,maxLedger:Math.max(...b.map(v=>v.maxLedger)),maxStock:Math.max(...b.map(v=>v.maxStock)),maxMemoryStock:Math.max(...b.map(v=>sq(v.r))),trainingCycles:128*16*2,probeRuns:128*3*2,eps};
}
console.log(JSON.stringify(audit(),null,2));
