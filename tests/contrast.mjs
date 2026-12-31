import {readFileSync} from 'node:fs'
import assert from 'node:assert/strict'
const lum=s=>s.match(/../g).map(x=>parseInt(x,16)/255).reduce((sum,x,i)=>sum+[.2126,.7152,.0722][i]*(x<=.04045?x/12.92:((x+.055)/1.055)**2.4),0)
for(const block of readFileSync('tokens.css','utf8').split('}').slice(0,2)){
const colors=Object.fromEntries([...block.matchAll(/--([a-z-]+):\s*#(\w{6})/gi)].map(m=>[m[1],lum(m[2])]))
for(const [a,b] of [['heading','canvas'],['body','surface'],['accent','surface'],['accent','canvas'],['on-accent','accent'],['body','canvas']]){
const ratio=(Math.max(colors[a],colors[b])+.05)/(Math.min(colors[a],colors[b])+.05)
console.log(a,b,ratio.toFixed(2));assert(ratio>=4.5)
}
}
