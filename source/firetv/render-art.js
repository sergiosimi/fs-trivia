const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/art.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const r=''+__dirname+'/app/res/';
await p.locator('#b').screenshot({path:r+'drawable-xhdpi/banner.png'});
await p.locator('#i').screenshot({path:r+'drawable-xhdpi/icon.png'});
await p.locator('#B').screenshot({path:''+__dirname+'/banner-preview.png'});
await b.close()})();
