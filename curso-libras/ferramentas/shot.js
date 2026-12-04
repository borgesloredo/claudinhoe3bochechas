const {chromium}=require('playwright');const http=require('http');const fs=require('fs');const path=require('path');
const root=__dirname;
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return;}
 r.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(d);});}).listen(8123,async()=>{
 const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:600,height:600}});
 p.on('console',m=>console.log('C:',m.text()));p.on('pageerror',e=>console.log('E:',e.message));
 await p.goto('http://localhost:8123/render.html');await p.waitForFunction('window.ready',{timeout:30000});
 const jobs=JSON.parse(fs.readFileSync(process.argv[2]));
 if(process.argv[3]==='info'){console.log(JSON.stringify(await p.evaluate('info()')));}
 for(const j of jobs){await p.evaluate(([a,v])=>pose(a,v),[j.pose,j.view]);await p.screenshot({path:j.out});}
 await b.close();srv.close();});
