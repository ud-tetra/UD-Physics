function audit(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const h=1/8,T=3*h,w=[Math.sqrt(5),Math.sqrt(3)],b=t=>(Math.cos(w[0]*t)-Math.cos(w[1]*t))/2;
 const state=(times,amps,t)=>w.flatMap(o=>[times.reduce((z,u,i)=>z+amps[i]*Math.cos(o*(t-u))/Math.sqrt(2),0),times.reduce((z,u,i)=>z+amps[i]*Math.sin(o*(t-u))/Math.sqrt(2),0)]);
 const norm2=x=>x.reduce((z,y)=>z+y*y,0),sum=x=>x.reduce((a,b)=>a+b,0),receiver=x=>(x[0]-x[2])/Math.sqrt(2);
 const x=state([0,h,T],[1,1,1],T),y=state([0,2*h,T],[1,1,1],T),gap=receiver(x)-receiver(y),rem=247/(36*262144),center=-3/128+5/4096;
 assert(Math.abs(norm2(x)-norm2(y))<1e-12,"stock");assert(Math.abs(gap-(b(2*h)-b(h)))<1e-12,"readout");assert(Math.abs(gap-center)<=rem&&gap< -1/48,"margin");
 const conv=(a,b)=>{const c=Array(a.length+b.length-1).fill(0);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c};
 const q=conv(conv([-1,1],[1,-2*Math.cos(w[0]*h),1]),[1,-2*Math.cos(w[1]*h),1]),times=Array.from({length:6},(_,j)=>(5-j)*h),ap=q.map(v=>1+v/64),am=q.map(v=>1-v/64),p=state(times,ap,5*h),m=state(times,am,5*h);
 assert(Math.abs(sum(q))<1e-12,"zero sum");assert(ap.every(v=>v>0)&&am.every(v=>v>0),"positive");assert(Math.abs(sum(ap)-sum(am))<1e-12,"sum");assert(Math.abs(norm2(ap)-norm2(am))<1e-12,"squared input");assert(p.every((v,i)=>Math.abs(v-m[i])<1e-12),"collision");
 let monotone=0,last=-Infinity;for(let j=0;j<=128;j++){let v=receiver(state([0,T*j/128,T],[1,1,1],T));assert(v>last,"monotone");if(j)monotone++;last=v}
 const moments=[1,0,-4,0,17,0,-76],gram=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>(-1)**i*moments[i+j]));
 function det(a){if(a.length===1)return a[0][0];return a[0].reduce((z,v,j)=>z+(-1)**j*v*det(a.slice(1).map(row=>row.filter((_,k)=>k!==j))),0)}
 assert(det(gram)===15,"Krylov determinant");
 return {h,T,history_early:{times:[0,h,T],state:x,receiver:receiver(x),stock:norm2(x)},history_late:{times:[0,2*h,T],state:y,receiver:receiver(y),stock:norm2(y)},receiver_difference:gap,exact_center:"-3/128+5/4096",exact_remainder_bound:"247/9437184",certified_gap_lower:"1/48",monotonic_grid_steps:monotone,krylov_gram:gram,krylov_determinant:det(gram),collision:{ages:times.map(t=>5*h-t),q,amplitude_plus:ap,amplitude_minus:am,sum_plus:sum(ap),sum_minus:sum(am),squared_input_plus:norm2(ap),squared_input_minus:norm2(am),state_plus:p,state_minus:m,max_state_difference:Math.max(...p.map((v,i)=>Math.abs(v-m[i])))}};
}
console.log(JSON.stringify(audit(),null,2));
