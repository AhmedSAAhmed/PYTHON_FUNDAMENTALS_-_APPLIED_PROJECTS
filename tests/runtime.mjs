import {chromium} from 'playwright'
const b=await chromium.launch(process.platform==='win32'?{channel:'msedge'}:{})
try{
const p=await b.newPage()
p.on('pageerror',console.log)
p.on('console',m=>console.log(m.text().slice(0,180)))
await p.goto(process.argv[2]||'http://127.0.0.1:5173/')
await p.getByText('Run code').click()
await p.getByText('Stop',{exact:true}).waitFor({state:'hidden',timeout:35000})
console.log(await p.locator('pre').first().innerText())
}finally{await b.close()}
