function audit(){
 const assert=(v,m)=>{if(!v)throw Error(m)};
 const masks=[1,2,4], swap=([a,b])=>[b,a], write=([a,b],m)=>[a^m,b], eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 const words=[];function gen(s,w,g){if(w===3&&g===3){words.push(s);return}if(w<3)gen(s+"W",w+1,g);if(g<3)gen(s+"G",w,g+1)}gen("",0,0);
 let stutter=0,commutes=0,noncommutes=0,paths=0,blindMatches=0;const histogram={};
 for(let a=0;a<8;a++)for(let b=0;b<8;b++){
  const x=[a,b];
  for(const m of masks){
   for(let gap=0;gap<8;gap++){let y=x.slice();for(let k=0;k<gap;k++)y=y.slice();assert(eq(write(y,m),write(x,m)),"stutter");stutter++}
   if(eq(swap(write(x,m)),write(swap(x),m)))commutes++;else noncommutes++;
  }
  for(const p of masks)for(const q of masks)for(const r of masks){
   const ms=[p,q,r], endpoints=new Set();let blind=swap(write(write(write(x,p),q),r));
   for(const word of words){
    let y=x.slice(),i=0;for(const c of word)y=c==="G"?swap(y):write(y,ms[i++]);
    let z=swap(x);i=0;for(let j=0;j<word.length;j++)if(word[j]==="W"){const k=word.slice(j+1).split("").filter(c=>c==="G").length;z[k%2]^=ms[i++]}
    assert(eq(y,z),"timestamp parity replay");assert((y[0]^y[1])===(a^b^p^q^r),"total XOR");
    endpoints.add(y.join(","));paths++;if(eq(y,blind))blindMatches++;
   }
   histogram[endpoints.size]=(histogram[endpoints.size]||0)+1;
  }
 }
 assert(words.length===20,"schedule count");assert(paths===34560,"path count");
 return {stutter_checks:stutter,commuting_single_write_cases:commutes,noncommuting_single_write_cases:noncommutes,schedules_per_input_word:words.length,paths,timestamp_parity_replay_pass:paths,total_xor_checks:paths,time_blind_replay_matches:blindMatches,distinct_endpoint_histogram:histogram,witness:{initial:[0,0],mask:1,WG:swap(write([0,0],1)),GW:write(swap([0,0]),1)}};
}
console.log(JSON.stringify(audit(),null,2));
