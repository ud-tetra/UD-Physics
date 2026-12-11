function audit(moments) {
  const assert=(v,m)=>{if(!v)throw Error(m);};
  const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], cycles=perms.filter(p=>p.every((x,i)=>x===i)||p.every((x,i)=>x!==i));
  const apply=(p,t)=>{let r=0;for(let i=0;i<3;i++)r|=((t>>i)&1)<<p[i];return r;},act=(p,d)=>d===3?3:p[d],sel=[3,0,1,2,2,1,0,3];
  let valid=[],total=0,comp=0,cov=0,cyclicValid=0,cyclicTotal=0,cyclicComp=0;
  for(let mask=0;mask<65536;mask++){let f=Array.from({length:8},(_,i)=>(mask>>(2*i))&3);
    if(perms.every(p=>f.every((d,t)=>f[apply(p,t)]===act(p,d)))){valid.push(f);total+=Number(f.every(x=>x!==3));comp+=Number(f.every((x,i)=>x===f[7-i]));}
    if(cycles.every(p=>f.every((d,t)=>f[apply(p,t)]===act(p,d)))){cyclicValid++;cyclicTotal+=Number(f.every(x=>x!==3));cyclicComp+=Number(f.every((x,i)=>x===f[7-i]));}
  }
  assert(valid.length===4&&total===0&&comp===2&&cyclicValid===16&&cyclicTotal===0&&cyclicComp===4,"classification");
  for(const p of perms)for(let t=0;t<8;t++){assert(sel[apply(p,t)]===act(p,sel[t]),"covariance");cov++;}
  let hist={holdHold:0,holdMove:0,moveHold:0,same:0,changed:0};
  for(let t=0;t<8;t++)for(let k=0;k<3;k++){let a=sel[t],b=sel[t^(1<<k)];hist[a===3?(b===3?"holdHold":"holdMove"):(b===3?"moveHold":a===b?"same":"changed")]++;}
  assert(hist.changed===12&&hist.holdMove===6&&hist.moveHold===6,"flip");
  const framed=(t,d)=>sel[t]===3?d:sel[t];let frameChecks=0;
  for(const p of perms)for(let t=0;t<8;t++)for(let d=0;d<3;d++){assert(framed(apply(p,t),p[d])===p[framed(t,d)],"frame covariance");frameChecks++;}
  let fullPerms=[];function enumP(a,b){if(!b.length){fullPerms.push(a);return;}for(let i=0;i<b.length;i++)enumP(a.concat(b[i]),b.filter((_,j)=>i!==j));}enumP([],[0,1,2,3]);
  const match=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]],key=m=>m.map(e=>e.slice().sort().join("")).sort().join("|"),mp=p=>match.map(m=>match.findIndex(n=>key(n)===key(m.map(e=>e.map(i=>p[i]))))),kernel=fullPerms.filter(p=>mp(p).every((d,i)=>d===i));
  let fullFrameChecks=0;for(const h of fullPerms)for(const r of fullPerms)for(let t=0;t<8;t++){let hr=r.map(i=>h[i]);assert(framed(apply(mp(h),t),mp(hr)[0])===mp(h)[framed(t,mp(r)[0])],"S4 frame");fullFrameChecks++;}
  const sig=moments.map(m=>[m[4][10][11],m[4][10][12]]),sums=sig.map(v=>v[0]+v[1]);assert(JSON.stringify(sums)===JSON.stringify([-3,3,0]),"probe");
  const fac=n=>{let f=1n;for(let i=2;i<=n;i++)f*=BigInt(i);return f;},den=4n*fac(16)*2n**16n;
  const nums=moments.map(m=>{let n=0n;for(let k=0;k<=16;k+=2)n+=BigInt(m[k][10][11]+m[k][10][12])*(fac(16)/fac(k))*2n**BigInt(16-k);return n;});
  const tailNum=2n*7n**18n*1520n,tailDen=2n**18n*fac(18)*1471n;
  let gaps=[];for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let gap=nums[i]-nums[j];if(gap<0n)gap=-gap;assert(gap*tailDen>2n*tailNum*den,"finite interval separation");gaps.push(Number(gap)/Number(den)-2*Number(tailNum)/Number(tailDen));}
  let covNum=Array.from({length:2},(_,i)=>Array.from({length:2},(_,j)=>sig.reduce((z,v)=>z+v[i]*v[j],0)/3));assert(JSON.stringify(covNum)===JSON.stringify([[2,1],[1,2]]),"cov matrix");
  return {sel,valid,total,comp,cyclicValid,cyclicTotal,cyclicComp,cov,oneBitTransitions:hist,frameChecks,fullFrameChecks,kernel,signaturesNumerators:sig,oneProbeFourthNumerators:sums,finiteProbe:{t:"1/2",scale:"sqrt(2) times unit-input output",numerators:nums.map(String),denominator:String(den),tailNumerator:String(tailNum),tailDenominator:String(tailDen),values:nums.map(n=>Number(n)/Number(den)),tail:Number(tailNum)/Number(tailDen),gaps},fourthMomentCovNumerator:covNum,fourthMomentCovDenominator:16};
}
const fs=require('fs'); console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2]||'results_v016.json','utf8')).moments),null,2));
