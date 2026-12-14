function audit(){
const assert=(x,m)=>{if(!x)throw Error(m)},v=[[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],edges=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)edges.push([i,j]);const tr=A=>A[0].map((_,j)=>A.map(r=>r[j])),mul=(A,B)=>A.map(r=>tr(B).map(c=>r.reduce((z,x,i)=>z+x*c[i],0))),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),sub=(a,b)=>a.map((x,i)=>x-b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],add=(A,B,k=1)=>A.map((r,i)=>r.map((x,j)=>x+k*B[i][j]));
const L=Array.from({length:12},(_,k)=>edges.map(([i,j])=>{let a=Math.floor(k/3),d=k%3;return (a===i?1:a===j?-1:0)*(v[i][d]-v[j][d])/2})),K=mul(tr(L),L);assert(eq(K,edges.map(([i,j],a)=>edges.map(([k,l],b)=>a===b?4:([i,j].includes(k)||[i,j].includes(l)?1:0)))),"global Gram");let pol=mul(mul(add(K,eye(6),-8),add(K,eye(6),-4)),add(K,eye(6),-2));assert(pol.every(r=>r.every(x=>x===0)),"spectrum");
assert(K.reduce((s,r,i)=>s+r[i],0)===24&&mul(K,K).reduce((s,r,i)=>s+r[i],0)===120,"multiplicities");
for(let i=0;i<4;i++){let ns=v.filter((_,j)=>i!==j).map(w=>sub(v[i],w).map(x=>x/2));assert(eq(mul(ns,tr(ns)),[[2,1,1],[1,2,1],[1,1,2]]),"local Gram")}
for(let e=0;e<6;e++){let f=tr(L)[e],torque=[0,0,0],sum=[0,0,0];for(let i=0;i<4;i++){let fi=f.slice(3*i,3*i+3),t=cross(v[i],fi);torque=torque.map((x,j)=>x+t[j]);sum=sum.map((x,j)=>x+fi[j])}assert(sum.every(x=>x===0)&&torque.every(x=>x===0),"balance")}
let cases=0,min=Infinity,inverseChecks=0;for(let a=1;a<=13;a++)for(let b=1;b<=14-a;b++)for(let c=1;c<=15-a-b;c++){let t=[a,b,c,16-a-b-c];if(t[3]<=0)continue;let z=[0,1,2].map(k=>t.reduce((s,x,i)=>s+x*v[i][k],0)),Z=dot(z,z);let total=0;for(let i=0;i<4;i++){let ns=v.map((w,j)=>w.map((x,k)=>2*(t[j]*v[i][k]-t[i]*x)));for(let j=0;j<4;j++)if(j!==i)for(let k=0;k<4;k++)if(k!==i){assert(dot(ns[j],v[k].map((x,d)=>16*x-z[d]))===-128*t[i]*+(j===k),"inverse identity");inverseChecks++}
let num=v.filter((_,j)=>j!==i).reduce((s,w)=>s+dot(w.map((x,k)=>16*x-z[k]),w.map((x,k)=>16*x-z[k])),0);assert(num===1792+128*t[i]+3*Z,"numerator");total+=num/(64*t[i]**2)}
assert(total>=9-1e-10,"centroid cost");if(total<min)min=total;cases++}
const depths=Array.from({length:9},(_,n)=>{let r=16**(-n);return {n,relativeHeight:4**(-n),quality:(3/(2+r))**1.5*4**(-n)}});
return {localSpectrum:[1,1,4],globalSpectrum:[2,2,4,4,4,8],localTraceInverse:9/4,globalTraceInverse:15/8,globalRank:6,balancedDimension:9,gridCases:cases,inverseChecks,gridMinTotal:min,depths};
}
console.log(JSON.stringify(audit(),null,2));
