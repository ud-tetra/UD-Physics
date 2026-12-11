function audit(){
const assert=(v,m)=>{if(!v)throw Error(m)},tr=m=>m[0].map((_,j)=>m.map(r=>r[j])),mul=(a,b)=>a.map(r=>tr(b).map(c=>r.reduce((z,x,i)=>z+x*c[i],0))),add=(a,b)=>a.map((r,i)=>r.map((x,j)=>x+b[i][j])),scale=(a,k)=>a.map(r=>r.map(x=>x*k)),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))),det=a=>a.length===1?a[0][0]:a[0].reduce((z,x,j)=>z+(-1)**j*x*det(a.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
const H=[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]],U=H.slice(1),edges=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],B=Array.from({length:4},(_,i)=>edges.map(([a,b])=>i===a?-1:i===b?1:0));
assert(eq(mul(H,tr(H)),scale(eye(4),4)),"Hadamard");assert(eq(mul(B,tr(B)),eye(4).map((r,i)=>r.map((v,j)=>4*v-1))),"B gram");assert(eq(mul(U,tr(U)),scale(eye(3),4)),"rel rows");
const E=mul(tr(B),tr(U));assert(eq(mul(tr(E),E),scale(eye(3),16)),"edge modes");assert(eq(mul(B,E),scale(tr(U),4)),"coupling");
let perms=[];function perm(a,b){if(!b.length){perms.push(a);return}for(let i=0;i<b.length;i++)perm(a.concat(b[i]),b.filter((_,j)=>i!==j))}perm([],[0,1,2,3]);
for(const p of perms){const P=p.map(i=>eye(4)[i]),m=mul(mul(U,P),tr(U));assert(m.every(r=>r.filter(x=>Math.abs(x)===4).length===1&&r.every(x=>[0,4,-4].includes(x))),"signed permutation");assert(eq(mul(m,tr(m)),scale(eye(3),16)),"orthogonality")}
const X=tr(U);function centeredGram16(x){const sum=x[0].map((_,j)=>x.reduce((z,r)=>z+r[j],0));const c=x.map(r=>r.map((v,j)=>4*v-sum[j]));return mul(tr(c),c)}
const examples=[X,X.map(r=>[r[0],2*r[1],3*r[2]]),[[2,1,0],[-1,2,1],[0,-2,3],[-1,-1,-4]]];let refine=0,affine=0;
for(const x of examples){assert(x[0].every((_,j)=>x.reduce((z,r)=>z+r[j],0)===0),"center");const G=mul(tr(x),x);assert(det(G)>0,"rank");let sum=scale(G,0);for(let i=0;i<4;i++){let child=x.map((r,j)=>j===i?[0,0,0]:r),g16=centeredGram16(child),outer=mul(tr([x[i]]),[x[i]]);assert(eq(g16,add(scale(G,16),scale(outer,-20))),"child Gram");assert(det(g16)===256*det(G),"volume ratio");sum=add(sum,g16);refine++}assert(eq(sum,scale(G,44)),"aggregate");
for(const z of [[0,0,0],x[0],x[1].map((v,j)=>v+x[2][j])]){let s=scale(G,0);for(let i=0;i<4;i++)s=add(s,centeredGram16(x.map((r,j)=>j===i?z:r)));assert(eq(s,add(scale(G,44),scale(mul(tr([z]),[z]),48))),"arbitrary z aggregate");affine++}}
const Q=[[0,0,0],[0,0,-1],[0,1,0]],P=[[0,0,1],[0,0,0],[-1,0,0]],gram=add(mul(tr(Q),Q),mul(tr(P),P));assert(det(gram)===2,"lift full rank");for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)assert(det(add(scale(Q,a),scale(P,b)))===0,"skew pencil");
const recursion=Array.from({length:9},(_,n)=>({n,gram_eigenvalues:["1","1",`1/${16**n}`],volumeRatio:`1/${4**n}`,normalizedQuality:Math.pow(3/(2+16**(-n)),1.5)*4**(-n)}));
return {permutationChecks:perms.length,childGramChecks:refine,arbitraryCentroidChecks:affine,phasePencilChecks:81,phasePencilGram:gram,recursion,unitMetricTopChainStock:[1,4],note:"integer checks of identities; trigonometric proof analytic, no numerical ODE or physical mapping"};
}
console.log(JSON.stringify(audit(),null,2));
