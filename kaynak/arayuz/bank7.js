const E=require('./t1.js'),fs=require('fs'),A=[],seen=new Set;
for(const f of ['a','b','c','d']){const J=JSON.parse(fs.readFileSync(`pzS7${f}.json`));for(const n of[1,2,3])for(const z of J[n]){const s={N:7,p:Int8Array.from(z[0],c=>"kr.TK".indexOf(c)-2),s:Int8Array.from(z[1],Number),h:[z[2],z[3]],t:0},M=E.mateIn(s,n,true);
 if(z[0].length!==49||M.length!==1||seen.has(z[0]+z[1])||E.check(s,1)||[...Array(n-1).keys()].some(j=>E.mateIn(s,j+1).length)){console.log('elendi',n);continue}
 seen.add(z[0]+z[1]);A.push({n,hard:n*100-(z[4]?25:0)-(z[6]?0:-25)+z[7]*.6+z[8]*2,z:[z[0],z[1],z[2],z[3],n,M[0]]})}}
A.sort((a,b)=>a.n-b.n||a.hard-b.hard);fs.writeFileSync('bank7.json',JSON.stringify(A.map(a=>a.z)));console.log([1,2,3].map(n=>A.filter(a=>a.n===n).length))
