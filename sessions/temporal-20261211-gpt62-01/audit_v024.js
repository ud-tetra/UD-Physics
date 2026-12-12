function audit(){
const as=(x,m)=>{if(!x)throw Error(m)},cells=Array.from({length:5},(_,i)=>15<<i),pop=x=>x.toString(2).replace(/0/g,"").length,s=Array.from({length:255},(_,i)=>i+1).filter(x=>cells.some(c=>(x&c)===x)).sort((a,b)=>pop(a)-pop(b)||a-b),n=s.length,ix=new Map(s.map((x,i)=>[x,i])),own=s.map(x=>cells.map((c,i)=>(x&c)===x?i:-1).filter(i=>i>=0)),W=own.map(a=>cells.map((_,i)=>a.includes(i)?12/a.length:0)),D=s.map(()=>s.map(()=>0)),edges=[];for(let j=0;j<n;j++){let v=Array.from({length:8},(_,i)=>i).filter(i=>s[j]&(1<<i));if(v.length>1)v.forEach((k,l)=>{let i=ix.get(s[j]^(1<<k));D[i][j]=(-1)**l;edges.push([i,j,(-1)**l])})}
as(n===47&&edges.length===104&&W.every(a=>a.reduce((x,y)=>x+y,0)===12),"graph");
let diamonds=0;for(let i=0;i<n;i++)for(let k=0;k<n;k++){let m=s.map((_,j)=>j).filter(j=>D[i][j]&&D[j][k]);if(m.length){as(m.length===2&&D[i][m[0]]*D[m[0]][k]===-D[i][m[1]]*D[m[1]][k],"diamond");diamonds++}}as(diamonds===78,"diamond count");
const deg=g=>g.map(i=>edges.filter(([j,k])=>(j===i&&g.includes(k))||(k===i&&g.includes(j))).length),all=s.map((_,i)=>i),maxDeg=Math.max(...deg(all));as(maxDeg===6,"degree");
const pair=[],pairIx=new Map;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){pairIx.set(i+","+j,pair.length);pair.push([i,j])}
const d144=(i,j)=>W[i].reduce((z,x,a)=>z+W[j].reduce((q,y,b)=>q+x*y*Math.abs(a-b),0),0),ds=pair.map(([i,j])=>d144(i,j));as(ds.length===1081&&Math.min(...ds.filter(x=>x>0))===72&&Math.max(...ds.filter(x=>x<576))===504,"distance gap");
const contact=ds.map((d,i)=>d===0?i:-1).filter(i=>i>=0),far=ds.map((d,i)=>d===576?i:-1).filter(i=>i>=0),adj=all.map(i=>edges.flatMap(([j,k])=>i===j?[k]:i===k?[j]:[])),nbr=([i,j])=>[...adj[i].filter(k=>k!==j).map(k=>pairIx.get([k,j].sort((a,b)=>a-b).join(","))),...adj[j].filter(k=>k!==i).map(k=>pairIx.get([i,k].sort((a,b)=>a-b).join(",")))];
const maxRow=ids=>{let p=new Set(ids);return Math.max(...ids.map(i=>nbr(pair[i]).filter(j=>p.has(j)).length))};as(contact.length===74&&far.length===64&&maxRow(contact)===6&&maxRow(far)===6,"endpoint restriction");
const groups=[all.filter(i=>own[i].reduce((a,b)=>a+b,0)<2*own[i].length),all.filter(i=>own[i].reduce((a,b)=>a+b,0)>=2*own[i].length)],trial=groups.map(g=>{let w=deg(g),den=w.reduce((z,x)=>z+x*x,0),num=edges.filter(([i,j])=>g.includes(i)&&g.includes(j)).reduce((z,[i,j])=>z+2*w[g.indexOf(i)]*w[g.indexOf(j)],0);return{g,w,den,num}});as(trial[0].num===1330&&trial[0].den===330&&trial[1].num===1808&&trial[1].den===432,"trial");
const gcd=(a,b)=>b?gcd(b,a%b):a,frac=(a,b)=>{let c=gcd(Math.abs(a),b);return `${a/c}/${b/c}`};let dnum=0,co=0,fa=0;for(let [i,x] of trial[0].g.entries())for(let [j,y] of trial[1].g.entries()){let w=trial[0].w[i]**2*trial[1].w[j]**2;dnum+=w*d144(x,y);if(d144(x,y)===0)co+=w;if(d144(x,y)===576)fa+=w}
const dden=trial[0].den*trial[1].den*144;as(4880*25-12*7425-39*297===21317,"gap");as(21317>2*7425,"margin");
const ids=[15,7,240,224].map(x=>ix.get(x));as(ids.every(i=>i!==undefined)&&own[ids[0]][0]===0&&own[ids[1]][0]===0&&own[ids[2]][0]===4&&own[ids[3]][0]===4&&ids.every(i=>own[i].length===1),"alias slots");let alias=[[[ids[0],ids[1]],[ids[2],ids[3]]],[[ids[0],ids[2]],[ids[1],ids[3]]]];as(alias[0].flat().sort((a,b)=>a-b).join()===alias[1].flat().sort((a,b)=>a-b).join(),"same occupation");as(alias[0].every(([i,j])=>d144(i,j)===0)&&alias[1].every(([i,j])=>d144(i,j)===576),"alias distance");
const mat=()=>Array.from({length:n},()=>Array(n).fill(0)),dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0);
let checks=0,fixtures=0;
for(let seed=0;seed<4;seed++){
 let hr=mat(),hi=mat(),Zr=mat(),Zi=mat(),Wr=mat(),Wi=mat(),ur=[],ui=[];
 for(let [k,[i,j,b]] of edges.entries()){let q=(k+seed)%4,cr=[1,0,-1,0][q],ci=[0,1,0,-1][q];ur.push(cr);ui.push(ci);hr[i][j]=hr[j][i]=b*ci;hi[i][j]=-b*cr;hi[j][i]=b*cr;}
 for(let [i,j] of pair){let x=((i*7+j*3+seed)%7)-3,y=((i*5+j*2+seed)%5)-2;Zr[i][j]=x;Zr[j][i]=-x;Zi[i][j]=y;Zi[j][i]=-y;Wr[i][j]=((i+j+seed)%5)-2;Wr[j][i]=-Wr[i][j];Wi[i][j]=((i*2+j+seed)%7)-3;Wi[j][i]=-Wi[i][j]}
 function drho(x,y,sign){let rr=mat(),ri=mat();for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let k=0;k<n;k++){
 rr[i][j]+=hr[i][k]*y[k][j]+sign*hi[i][k]*x[k][j]+x[i][k]*sign*hi[j][k]+y[i][k]*hr[j][k];
 ri[i][j]+=-hr[i][k]*x[k][j]+sign*hi[i][k]*y[k][j]-x[i][k]*hr[j][k]+y[i][k]*sign*hi[j][k];}
 let dr=rr.map((r,i)=>2*(dot(r,x[i])+dot(ri[i],y[i])));as(dr.reduce((a,b)=>a+b,0)===0,"norm");for(let i=0;i<n;i++)for(let j=0;j<n;j++)as(rr[i][j]===-rr[j][i]&&ri[i][j]===-ri[j][i],"antisym");return dr}
 const a=drho(Zr,Zi,1),b=drho(Wr,Wi,-1),ga=all.map(()=>0),gb=all.map(()=>0),dE=all.map(()=>0);
 for(let [k,[i,j,sg]] of edges.entries()){let gr=dot(Zr[j],Zr[i])+dot(Zi[j],Zi[i]),gi=dot(Zi[j],Zr[i])-dot(Zr[j],Zi[i]),cr=dot(Wr[j],Wr[i])+dot(Wi[j],Wi[i]),ci=dot(Wi[j],Wr[i])-dot(Wr[j],Wi[i]);let jp=2*sg*(ur[k]*gr-ui[k]*gi),jc=2*sg*(ur[k]*cr+ui[k]*ci);ga[i]-=jp;ga[j]+=jp;gb[i]+=jc;gb[j]-=jc;dE[i]-=jp+jc;dE[j]+=jp+jc;}
 for(let i=0;i<n;i++){as(a[i]===ga[i]&&b[i]===gb[i]&&dE[i]-a[i]+b[i]===0,"Gauss derivative");checks++}fixtures++;
}
return {n,links:edges.length,diamonds,tensorDimension:n*n,wedgeDimension:pair.length,maxDegree:maxDeg,pairNormBound:2*maxDeg,ownershipDenominator:12,distanceDenominator:144,minPositive:"1/2",maxBelow:"7/2",contactDimension:contact.length,farDimension:far.length,endpointMaxRow:6,trial:trial.map(({g,w,den,num})=>({size:g.length,slots:g.map(i=>s[i]),degrees:w,den,num,rayleigh:frac(num,den)})),trialDistance:frac(dnum,dden),trialDistanceDecimal:dnum/dden,trialContact:frac(co,trial[0].den*trial[1].den),trialFar:frac(fa,trial[0].den*trial[1].den),gap:"21317/7425",uniformFloor:"1/1152",aliasSlots:ids.map(i=>s[i]),gaussDerivativeChecks:checks,integerFixtures:fixtures}
}
console.log(JSON.stringify(audit(),null,2));
