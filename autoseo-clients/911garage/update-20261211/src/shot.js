const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch();
for (const [w,pages] of [[390,['','contact/','services/porsche-911/','zh/','ms/about/']],[1280,['','contact/']]]){
 const ctx=await b.newContext({viewport:{width:w,height:900},deviceScaleFactor:1});const pg=await ctx.newPage();
 await pg.route('**/preview/911garage/**',async r=>{const u=new URL(r.request().url());let p=u.pathname.replace('/preview/911garage/','');if(p===''||p.endsWith('/'))p+='index.html';const f=path.join('/tmp/out911',p);
  if(fs.existsSync(f)){const ext=path.extname(f);const ct={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png'}[ext]||'application/octet-stream';return r.fulfill({body:fs.readFileSync(f),contentType:ct});}return r.continue();});
 for(const p of pages){await pg.goto('https://autoseo.my/preview/911garage/'+p,{waitUntil:'networkidle'});await pg.waitForTimeout(500);
  await pg.screenshot({path:`/tmp/shots/${w}-${p.replace(/\//g,'_')||'home'}.png`,fullPage:true});
  const ov=await pg.evaluate(()=>document.documentElement.scrollWidth);console.log(w,p,'scrollWidth',ov);}
 await ctx.close();}
await b.close();})();
