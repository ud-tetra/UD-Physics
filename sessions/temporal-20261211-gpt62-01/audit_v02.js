function replay(){
const assert=(x,m)=>{if(!x)throw Error(m)};
const cases=[["face",[[0,1,2,3],[0,1,2,4]]],["edge",[[0,1,2,3],[0,1,4,5]]],["vertex",[[0,1,2,3],[0,4,5,6]]],["disjoint",[[0,1,2,3],[4,5,6,7]]]];
const results=[];
for(const [name,cells] of cases){
 const ss=new Map();for(const c of cells)for(let m=1;m<16;m++){let t=c.filter((_,j)=>m&(1<<j));ss.set(t.join(","),t)}
 const s=[...ss.values()].sort((a,b)=>a.length-b.length||a.join(",").localeCompare(b.join(","))), ix=new Map(s.map((x,i)=>[x.join(","),i])), n=s.length;
 const D=Array.from({length:n},()=>Array(n).fill(0));for(let j=0;j<n;j++)if(s[j].length>1)for(let k=0;k<s[j].length;k++)D[ix.get(s[j].filter((_,i)=>i!==k).join(","))][j]=(-1)**k;
 const A=D.map((row,i)=>row.map((x,j)=>x-D[j][i]));const mul=(M,v)=>M.map(row=>row.reduce((sum,x,j)=>sum+x*v[j],0));const top=cells.map(c=>ix.get(c.join(",")));const basis=j=>Array.from({length:n},(_,i)=>+(i===j));
 for(let j=0;j<n;j++)assert(mul(D,mul(D,basis(j))).every(x=>x===0),"boundary squared");
 const moments=[];let v=basis(top[0]);for(let k=0;k<=16;k++){moments.push([v[top[0]],v[top[1]]]);if(k%2===0){const r=k/2;const expected=name==="face"?[(-1)**r*(5**r+3**r)/2,(-1)**r*(5**r-3**r)/2]:[(-4)**r,0];assert(expected.every((x,j)=>x===moments[k][j]),"moment")}else assert(moments[k].every(x=>x===0),"odd moment");v=mul(A,v)}
 const squared=top.map(i=>top.map(j=>mul(A,mul(A,basis(j)))[i]));let skew=true;for(let i=0;i<n;i++)for(let j=0;j<n;j++)skew=skew&&A[i][j]===-A[j][i];assert(skew,"skew");
 results.push({name,dimensions:[1,2,3,4].map(d=>s.filter(x=>x.length===d).length),n,top_A2:squared,top_moments_k0_to16:moments,checks:{boundary_nilpotency_columns:n,skew_entries:n*n,moment_pairs:17}})
}
return {results,total_moment_pairs:68,total_nilpotency_columns:results.reduce((a,r)=>a+r.n,0),total_skew_entries:results.reduce((a,r)=>a+r.n*r.n,0)};
}
console.log(JSON.stringify(replay(),null,2));
