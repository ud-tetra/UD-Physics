function audit(){
const assert=(v,m)=>{if(!v)throw Error(m)},cells=[[0,1,2,3],[0,1,2,4],[0,1,3,5]],ss=new Map();
for(const c of cells)for(let j=1;j<16;j++){let t=c.filter((_,i)=>j&(1<<i));ss.set(t.join(","),t)}
const s=[...ss.values()].sort((a,b)=>a.length-b.length||a.join(",").localeCompare(b.join(","))),ix=new Map(s.map((a,i)=>[a.join(","),i])),n=s.length,C=ix.get("0,1,2,3"),T=[ix.get("0,1,2,4"),ix.get("0,1,3,5")],F=[ix.get("0,1,2"),ix.get("0,1,3")],H=n+2,M=n+3,h=1/8,lam=1/4,dec=Math.exp(-lam),faildec=Math.exp(-lam*(h+1));
const g=s.map((a,i)=>i===T[1]||i===F[1]?-1:1),D=Array.from({length:n},()=>Array(n).fill(0));for(let j=0;j<n;j++)if(s[j].length>1)for(let k=0;k<s[j].length;k++){let i=ix.get(s[j].filter((_,a)=>a!==k).join(","));D[i][j]=(-1)**k*g[i]*g[j]}
const A=D.map((a,i)=>a.map((v,j)=>v-D[j][i])),links=A.map(a=>a.map((v,j)=>[j,v]).filter(x=>x[1]));
const sq=(x,end=x.length)=>{let v=0;for(let j=0;j<end;j++)v+=x[j]*x[j];return v};
function rhs(x,y){for(let i=0;i<n;i++){let v=0;for(const [j,k] of links[i])v+=k*x[j];y[i]=v}y[H]=0;for(let j=0;j<2;j++){let r=x[n+j],m=Math.tanh(r),a=x[T[j]],b=x[C],f=x[F[j]],w=(1+m)*a-(1-m)*b;y[T[j]]+=m*f;y[C]-=m*f;y[F[j]]+=-m*a+m*b+2*r*w;y[n+j]=-2*f*w-lam*r;y[H]+=2*lam*r*r}}
const state=()=>({r:[0,0],H:0,I:0,O:0,err:0});
function step(q,j,success,N,kind){if(!success){let old=sq(q.r);q.r=q.r.map(v=>v*faildec);if(kind==="ud")q.H+=old-sq(q.r);return}
if(kind==="ema"){q.r=q.r.map(v=>v*faildec);q.r[j]+=h*h*dec;return}
let x=new Float64Array(M),a=new Float64Array(M),b=new Float64Array(M),c=new Float64Array(M),d=new Float64Array(M),tmp=new Float64Array(M),dt=h/N;
x[T[j]]=1;x[n]=q.r[0];x[n+1]=q.r[1];x[H]=q.H;q.I++;
const S=sq(x,H)+x[H];for(let k=0;k<N;k++){rhs(x,a);for(let i=0;i<M;i++)tmp[i]=x[i]+dt/2*a[i];rhs(tmp,b);for(let i=0;i<M;i++)tmp[i]=x[i]+dt/2*b[i];rhs(tmp,c);for(let i=0;i<M;i++)tmp[i]=x[i]+dt*c[i];rhs(tmp,d);for(let i=0;i<M;i++)x[i]+=dt*(a[i]+2*b[i]+2*c[i]+d[i])/6}
q.O+=sq(x,n);let old=[x[n],x[n+1]];q.r=old.map(v=>v*dec);q.H=x[H]+sq(old)-sq(q.r);q.err=Math.max(q.err,Math.abs(sq(x,H)+x[H]-S),Math.abs(sq(q.r)+q.H+q.O-q.I));assert(sq(q.r)<=2+1e-9,"memory cap")}
const K=r=>(1+2*r)/(Math.cosh(r)**2),score=(q,kind)=>kind==="ema"?q.r[0]-q.r[1]:K(q.r[0])-K(q.r[1]),greedy=(q,kind)=>{let y=score(q,kind);return Math.abs(y)<=1e-12?-1:y>0?0:1},choose=(q,kind,u)=>u<1/16?0:u<1/8?1:greedy(q,kind)===-1?(u<9/16?0:1):greedy(q,kind);
let seed=0x0c0de123;const rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)/4294967296};
const draws=Array.from({length:64},()=>Array.from({length:160},()=>Array.from({length:5},rng)));
function trial(ds,pair,N,noise,kind,control){
let S=state(),R=state(),acq=[],post=[],online=[0,0],log=0,streak=0,recover=null,infStreak=0,infRecover=null;
for(let i=0;i<96;i++){let [v,f,uS,uR,uQ]=ds[i],ctx=v<.5?0:1,k=choose(S,kind,uS),l=choose(R,kind,uR),flip=f<noise?1:0,b=ctx^k^flip,q=+((b^l)===ctx),reward=control==="none"?false:control==="random"?uQ<.5:!!q;online[0]+=q;step(S,k,reward,N,kind);step(R,l,reward,N,kind);acq.push([score(S,kind),score(R,kind),greedy(S,kind),greedy(R,kind),q,k,l]);}
let gs=greedy(S,kind),gr=greedy(R,kind),sender=gs===-1?pair%2:gs,target=sender^1,preLedgers=[{...S,r:S.r.slice()},{...R,r:R.r.slice()}],preErr=Math.max(S.err,R.err);
for(let i=96;i<160;i++){let [v,f,uS,uR,uQ]=ds[i],ctx=v<.5?0:1,l=choose(R,kind,uR),flip=f<noise?1:0,b=ctx^target^flip,q=+((b^l)===ctx);online[1]+=q;
step(R,l,control==="live"&&!!q,N,kind);let now=greedy(R,kind);if(now===target){streak++;if(streak>=8&&recover===null)recover=i-96+1-7}else streak=0;
let evidence=q?l:1-l;log+=evidence===0?1:-1;let inf=noise===0?evidence:Math.sign(log)>0?0:Math.sign(log)<0?1:-1;if(inf===target){infStreak++;if(infStreak>=8&&infRecover===null)infRecover=i-96+1-7}else infStreak=0;
post.push([score(R,kind),now,q,l,inf]);}
return{pair,gs,gr,target,preLedgers,finalLedger:{...R},acq,post,online,recover,infRecover,final:greedy(R,kind),frozen:gr,infFinal:post.at(-1)[4],maxErr:Math.max(preErr,R.err)}
}
const configs=[];for(const noise of [0,1/16])for(const N of [16,32])for(const [kind,control] of [["ud","live"],["ud","none"],["ud","random"],["ema","live"]]){if(kind==="ema"&&N===16)continue;configs.push({noise,N,kind,control,rows:draws.map((d,i)=>trial(d,i,N,noise,kind,control))})}
function summarize(c){let r=c.rows,rs=r.map(v=>v.recover).filter(v=>v!==null).sort((a,b)=>a-b),inf=r.map(v=>v.infRecover).filter(v=>v!==null).sort((a,b)=>a-b);return{noise:c.noise,N:c.N,kind:c.kind,control:c.control,acq:r.filter(v=>v.gs>=0&&v.gr>=0&&v.gs===v.gr).length,acqTie:r.filter(v=>v.gs<0||v.gr<0).length,post:r.filter(v=>v.final===v.target).length,postTie:r.filter(v=>v.final<0).length,recovered:rs.length,median:rs.length?rs[Math.floor((rs.length-1)/2)]:null,max:rs.at(-1)??null,acqOnline:r.reduce((z,v)=>z+v.online[0],0),postOnline:r.reduce((z,v)=>z+v.online[1],0),frozenPost:r.filter(v=>v.frozen===v.target).length,frozenTie:r.filter(v=>v.frozen<0).length,infPost:r.filter(v=>v.infFinal===v.target).length,infRecovered:inf.length,infMedian:inf.length?inf[Math.floor((inf.length-1)/2)]:null,infMax:inf.at(-1)??null,identityPairs:r.filter(v=>v.gs===0&&v.gr===0).length,flipPairs:r.filter(v=>v.gs===1&&v.gr===1).length,maxErr:Math.max(...r.map(v=>v.maxErr))}}
const summary=configs.map(summarize),refinement=[],baselineAgreement=[];function compare(a,b){let diff=0,actions=0,decisions=0;for(let i=0;i<64;i++){for(let j=0;j<96;j++){for(let k=0;k<2;k++)diff=Math.max(diff,Math.abs(a.rows[i].acq[j][k]-b.rows[i].acq[j][k]));actions+=+(a.rows[i].acq[j][5]!==b.rows[i].acq[j][5]||a.rows[i].acq[j][6]!==b.rows[i].acq[j][6]);decisions+=+(a.rows[i].acq[j][2]!==b.rows[i].acq[j][2]||a.rows[i].acq[j][3]!==b.rows[i].acq[j][3])}for(let j=0;j<64;j++){diff=Math.max(diff,Math.abs(a.rows[i].post[j][0]-b.rows[i].post[j][0]));actions+=+(a.rows[i].post[j][3]!==b.rows[i].post[j][3]);decisions+=+(a.rows[i].post[j][1]!==b.rows[i].post[j][1])}}return{maxScoreDiff:diff,actionDisagreements:actions,greedyDisagreements:decisions}}
for(const noise of [0,1/16]){for(const control of ["live","none","random"]){const a=configs.find(c=>c.noise===noise&&c.N===16&&c.control===control),b=configs.find(c=>c.noise===noise&&c.N===32&&c.control===control&&c.kind==="ud");refinement.push({noise,control,...compare(a,b)})}
baselineAgreement.push({noise,...compare(configs.find(c=>c.noise===noise&&c.N===32&&c.control==="live"&&c.kind==="ud"),configs.find(c=>c.noise===noise&&c.kind==="ema"))})}
return{summary,refinement,baselineAgreement,draws,configs,dimensions:[6,12,10,3],seed:"0x0c0de123",episodes:64*160*configs.length}
}
console.log(JSON.stringify(audit()));
