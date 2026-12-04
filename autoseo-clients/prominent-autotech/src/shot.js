const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const S=process.env.SRC;
let p=await b.newPage({viewport:{width:1200,height:630}});await p.goto('file:///tmp/claude-0/pa/tools/og.html');await p.waitForTimeout(400);
await p.screenshot({path:S+'/images/og.jpg',type:'jpeg',quality:86});
for (const [n,s] of [['apple-touch-icon.png',180],['icon-192.png',192]]){p=await b.newPage({viewport:{width:s,height:s}});
await p.setContent(`<body style="margin:0;background:#10263D"><img src="file://${S}/img/mark.svg" style="width:${s}px;height:${s}px;display:block">`);await p.waitForTimeout(200);await p.screenshot({path:S+'/img/'+n});}
await b.close();})();
