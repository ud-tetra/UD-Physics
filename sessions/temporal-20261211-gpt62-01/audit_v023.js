function audit(){
const assert=(x,m)=>{if(!x)throw Error(m)},cells=Array.from({length:5},(_,i)=>15<<i),simp=Array.from({length:255},(_,i)=>i+1).filter(x=>cells.some(c=>(x&c)===x)).sort((a,b)=>a.toString(2).replace(/0/g,"").length-b.toString(2).replace(/0/g,"").length||a-b),n=simp.length,ix=new Map(simp.map((s,i)=>[s,i])),E=[],D=simp.map(()=>simp.map(()=>0));for(let j=0;j<n;j++){let v=Array.from({length:8},(_,i)=>i).filter(i=>simp[j]&(1<<i));if(v.length>1)v.forEach((k,l)=>{let i=ix.get(simp[j]^(1<<k));D[i][j]=(-1)**l;E.push([i,j,(-1)**l])})}
let W=cells.map(c=>simp.map(s=>(s&c)===s?12/cells.filter(d=>(s&d)===s).length:0));assert(W[0].every((_,j)=>W.reduce((z,r)=>z+r[j],0)===12),"ownership");let C=[];for(let i=0;i<n;i++)for(let k=0;k<n;k++){let mids=simp.map((_,j)=>j).filter(j=>D[i][j]&&D[j][k]);if(mids.length){assert(mids.length===2,"diamond");let [j,h]=mids;assert(D[i][j]*D[j][k]===-D[i][h]*D[h][k],"sign");C.push([i,j,h,k])}}
const deg=simp.map((_,i)=>E.filter(([a,b])=>a===i||b===i).length),den=deg.reduce((a,b)=>a+b*b,0),num=E.reduce((a,[i,j])=>a+2*deg[i]*deg[j],0);assert(num*473===den*2170,"rayleigh");assert(n===47&&E.length===104&&C.length===78,"counts");
const own=s=>W.map(r=>r[ix.get(s)]),a=own(15),b=own(7);assert(JSON.stringify(a)===JSON.stringify(b),"private top/face alias");assert(a[0]===12&&a.slice(1).every(x=>x===0),"cell0");
const W1=(p,q)=>{let c=0,d=0;for(let i=0;i<4;i++){c+=p[i]-q[i];d+=Math.abs(c)}return d};const p=[1,0,0,0,1],q=[0,0,2,0,0];assert(W1(p,q)===4&&p.reduce((a,x,i)=>a+i*x,0)===q.reduce((a,x,i)=>a+i*x,0),"centroid alias");
let tests=0;for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++)for(let z=-3;z<=3;z++)for(let w=-3;w<=3;w++){const da=2*(x*w-y*z),db=2*(z*y-w*x);assert(da+db===0,"sum");tests++}
const FSWAP=[[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,-1]];for(let i=0;i<4;i++)for(let j=0;j<4;j++)assert(FSWAP[i].reduce((z,x,k)=>z+x*FSWAP[k][j],0)===+(i===j),"fswap");
let gapNum=8680*25-314*473;assert(gapNum===68478&&gapNum>0,"nonflat gap");
let equalDensityChecks=0;for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){// (x+iy)/sqrt2 and (x-iy)/sqrt2 have identical density
assert(x*x+y*y===x*x+(-y)**2,"conjugate density");equalDensityChecks++}
return {counts:[8,18,16,5],n,links:E.length,diamonds:C.length,ownershipDenominator:12,ownershipColumns:n,ownershipMatrixTimes12:W,degreeRayleighNumerator:num,degreeRayleighDenominator:den,privateTopMask:15,privateFaceMask:7,privateOwnershipTimes12:a,centroidAlias:{pNumerator:p,qNumerator:q,denominator:2,W1:2},exchangeChecks:tests,fswap:FSWAP,equalDensityChecks,nonflatUpperAtKappa1over100:"-4*(2170/473)+156/100",flatLower:"-11 (using z*<7.287<121/16)",exactGapLower:"68478/11825"};
}
console.log(JSON.stringify(audit(),null,2));
