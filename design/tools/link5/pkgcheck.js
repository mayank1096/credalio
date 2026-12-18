// node pkgcheck.js <package dir>: opens index.html and every screen in screens/5a and screens/5b offline; reports page errors, failed requests, broken images.
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=process.argv[2];
const ty=f=>f.endsWith('.js')?'text/javascript':f.endsWith('.css')?'text/css':f.endsWith('.woff2')?'font/woff2':f.endsWith('.webp')?'image/webp':f.endsWith('.png')?'image/png':'text/html';
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':ty(f)});r.end(d)})}).listen(8797);
(async()=>{const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const fails=new Set();let errs=0,n=0;
const files=['index.html'];for(const p of ['5a','5b'])fs.readdirSync(path.join(root,'screens',p)).filter(f=>f.endsWith('.dc.html')).forEach(f=>files.push('screens/'+p+'/'+f));
let i=0;async function w(){while(i<files.length){const f=files[i++];const p=await b.newPage({viewport:{width:1440,height:900}});
 p.on('response',r=>{if(r.status()>=400)fails.add(r.url())});p.on('requestfailed',r=>fails.add(r.url()));p.on('pageerror',e=>{errs++;console.log(f,e.message)});
 await p.goto('http://localhost:8797/'+f);await p.waitForTimeout(f.includes('index')?300:900);
 const broken=await p.evaluate(()=>[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.src));broken.forEach(u=>fails.add(u));
 const dead=await p.evaluate(()=>[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>/\.dc\.html$/.test(h)));
 for(const h of dead){if(!fs.existsSync(path.join(root,path.dirname(f),h)))fails.add(f+' -> '+h)}
 n++;await p.close()}}
await Promise.all([w(),w(),w(),w()]);await b.close();srv.close();console.log('pages',n,'errors',errs,'failed',fails.size);[...fails].slice(0,15).forEach(u=>console.log(u))})();
