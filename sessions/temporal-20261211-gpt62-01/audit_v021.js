function audit(){
const assert=(x,m)=>{if(!x)throw Error(m)},n=15,s=[];for(let k=1;k<=4;k++)for(let m=1;m<16;m++)if(m.toString(2).replace(/0/g,"").length===k)s.push(m);
const ix=new Map(s.map((m,i)=>[m,i])),D=s.map(()=>s.map(()=>0)),edges=[];for(let j=0;j<n;j++){let v=[0,1,2,3].filter(i=>s[j]&(1<<i));if(v.length>1)v.forEach((k,l)=>{let i=ix.get(s[j]^(1<<k)),b=(-1)**l;D[i][j]=b;edges.push([i,j,b])})}
const A=D.map((r,i)=>r.map((d,j)=>D[j][i]-d)),mul=(A,x)=>A.map(r=>r.reduce((z,a,j)=>z+a*x[j],0)),dot=(x,y)=>x.reduce((z,a,i)=>z+a*y[i],0),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),x=s.map(m=>2*+(m===3||m===7)),y=mul(A,x).map(v=>-v/2);assert(eq(mul(A,y),x.map(v=>2*v)),"ground");assert(dot(x,x)+dot(y,y)===16,"norm");
const f=edges.map(([i,j,b])=>b*(x[i]*x[j]+y[i]*y[j]));assert(dot(f,f)===18,"force");
const div=s.map(()=>0);edges.forEach(([i,j],k)=>{div[i]+=f[k];div[j]-=f[k]});assert(div.every(v=>v===0),"divergence");
const C=[];for(let i=0;i<n;i++)for(let k=0;k<n;k++){let mids=s.map((_,j)=>j).filter(j=>D[i][j]&&D[j][k]);if(mids.length===2){let [j,h]=mids;C.push(edges.map(([u,v])=>+(u===i&&v===j||u===j&&v===k)- +(u===i&&v===h||u===h&&v===k)));assert(D[i][j]*D[j][k]===-D[i][h]*D[h][k],"frustration")}}
assert(C.length===18,"diamonds");const cf=mul(C,f),curl2=dot(cf,cf);assert(curl2===112,"curl bound");
const twiceM=edges.reduce((a,[i,j],k)=>a+(x[i]**2+y[i]**2+x[j]**2+y[j]**2)*f[k]**2,0),mcoeff=twiceM/8;assert(twiceM===132,"matter curvature bound");
const pols=[[1],[0,1]];for(let w of [6,6,4]){let a=[0,...pols.at(-1)],b=pols.at(-2);b.forEach((x,i)=>a[i]-=w*x);pols.push(a)}assert(eq(pols.at(-1),[24,0,-16,0,1]),"PF characteristic");
const count=[1,2,3,4].map(k=>s.filter(m=>m.toString(2).replace(/0/g,"").length===k).length),rho=Math.sqrt(8+2*Math.sqrt(10));
const checks=[];for(const N of [1/8,1,4])for(const kap of [0,1/8,1,8]){let slope=9*N/2,B=kap*curl2+N*mcoeff,t=slope/B;let E=kap*cf.reduce((z,v)=>z+1-Math.cos(t*v),0)+N/4*edges.reduce((z,[i,j,b],k)=>{let re=x[i]*x[j]+y[i]*y[j],im=x[i]*y[j]-y[i]*x[j];return z+b*(im*Math.cos(t*f[k])-re*Math.sin(t*f[k]))},0);assert(E<=-4*N-slope*slope/(2*B)+1e-10,"upper");checks.push({N,kap,t,excess:E+4*N,bound:-slope*slope/(2*B)})}
return {masks:s,edges:edges.map(([i,j,b])=>[s[i],s[j],b]),x2:x,y2:y,force:f,div,cf,curl2,twiceM,mcoeff,pfPolynomial:pols.at(-1),rho,layerCounts:count,checks};
}
console.log(JSON.stringify(audit(),null,2));
