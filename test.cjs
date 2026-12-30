const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let k=0;k<=200;k++)for(let p=2;p<=10;p++){
 const d=10**(-p),r=decode(k,d);
 assert.equal(r.det,-1n);
 assert.ok(Math.abs(r.x-Math.log(2)-(k+1)*d)<1e-9);
 assert.ok(Math.abs(r.y-Math.log(3)+k*d)<1e-9)
}
assert.equal(108n**2n/18n**3n,2n);assert.equal(18n**2n/108n,3n);
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
