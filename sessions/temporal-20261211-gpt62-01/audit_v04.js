function audit(){
 const sqrt3=Math.sqrt(3),h=1/8;const assert=(v,m)=>{if(!v)throw Error(m)};
 const rhs=(x,mode="live")=>{const [a,b,f,p,q,r]=x,m=mode==="no-read"?0:Math.tanh(r),g=1+m,k=1-m;return [g*f-sqrt3*p,k*f-sqrt3*q,-g*a-k*b,sqrt3*a,sqrt3*b,mode==="frozen"||mode==="no-write"?0:-2*f*(a-b)]};
 const add=(x,k,c)=>x.map((v,i)=>v+c*k[i]);
 function run(x,T,n,mode="live"){let maxStockError=0;const stock=x=>x.slice(0,5).reduce((a,b)=>a+b*b,0),S=stock(x),dt=T/n;for(let i=0;i<n;i++){const k1=rhs(x,mode),k2=rhs(add(x,k1,dt/2),mode),k3=rhs(add(x,k2,dt/2),mode),k4=rhs(add(x,k3,dt),mode);x=x.map((v,j)=>v+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);maxStockError=Math.max(maxStockError,Math.abs(stock(x)-S))}return {x,maxStockError}}
 const prep=(c,r=0)=>[+(c==="A"),+(c==="B"),0,0,0,r];const rows=[];
 for(const n of [64,128,256,512]){
  const a=run(prep("A"),h,n),b=run(prep("B"),h,n),r=a.x[5],rb=b.x[5],m=Math.tanh(r);
  assert(r>=1/1024,"analytic training bound");assert(Math.abs(r+rb)<1e-14,"mirror");
  const pa=run(prep("A",r),h,n),pb=run(prep("A",rb),h,n),fa=run(prep("A",r),h,n,"frozen"),fb=run(prep("A",rb),h,n,"frozen");
  const nrA=run(prep("A",r),h,n,"no-read"),nrB=run(prep("A",rb),h,n,"no-read"),nwA=run(prep("A"),h,n,"no-write"),nwB=run(prep("B"),h,n,"no-write");
  const resetA=run(prep("A",0),h,n),resetB=run(prep("A",0),h,n),nwProbeA=run(prep("A",nwA.x[5]),h,n),nwProbeB=run(prep("A",nwB.x[5]),h,n);
  const idle=run([0,0,0,0,0,r],16,n);
  assert(idle.x[5]===r,"idle retention");assert(nwA.x[5]===0&&nwB.x[5]===0,"no write");assert(nrA.x.slice(0,5).every((v,j)=>v===nrB.x[j]),"no read");assert(resetA.x.every((v,j)=>v===resetB.x[j]),"reset");assert(nwProbeA.x.every((v,j)=>v===nwProbeB.x[j]),"no write probe");
  assert(pa.x[0]<pb.x[0]&&fa.x[0]<fb.x[0],"contrast");
  rows.push({n,r,m,trainA:a.x,trainB:b.x,liveProbeA:pa.x[0],liveProbeB:pb.x[0],liveContrast:pa.x[0]-pb.x[0],frozenContrast:fa.x[0]-fb.x[0],noReadContrast:nrA.x[0]-nrB.x[0],resetContrast:resetA.x[0]-resetB.x[0],noWriteContrast:nwProbeA.x[0]-nwProbeB.x[0],idleMemory:idle.x[5],curvatureContrast:-4*m,maxStockError:Math.max(...[a,b,pa,pb,fa,fb,nrA,nrB,nwA,nwB,resetA,resetB,nwProbeA,nwProbeB,idle].map(x=>x.maxStockError))})
 }
 const last=rows.at(-1);assert(Math.abs(last.liveContrast-rows[2].liveContrast)<1e-10,"step refinement");
 return {trainingDuration:h,probeDuration:h,rows,proofBound:"r_A >= 1/1024, m_A >= tanh(1/1024), curvature gap >= 4 tanh(1/1024)",notes:"RK4 numerical checks; no certified integration error; zero-state idle retention exact."};
}
console.log(JSON.stringify(audit(),null,2));
