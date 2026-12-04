import asyncio, io, os
from playwright.async_api import async_playwright
from PIL import Image
S={'alicia-home':'https://aliciaongproperty.com/','lilian-home':'https://lilianproperties.com/','jayven-new-launches':'https://jayvenang.sg/new-launches/','jayven-home':'https://jayvenang.sg/',
'cleanic-home':'https://cleanicdetailing.com/','cleanic-fumigation':'https://cleanicdetailing.com/car-cockroach-fumigation-singapore/','klar-home':'https://klardetails.com.sg/','klar-graphene':'https://klardetails.com.sg/graphene-bonnet-trial/',
'maison-home':'https://maisoninteriordesign.sg/','maison-chencharu':'https://maisoninteriordesign.sg/new-launches/chencharu-acres/','ieg-home':'https://ieg-interior.com.sg/','ieg-bto':'https://ieg-interior.com.sg/bto-interior-design/',
'danny-home':'https://dannychuafinancial.com/','danny-insights':'https://dannychuafinancial.com/insights'}
os.makedirs('pageone-ind-1205/shots',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        ctx=await b.new_context(viewport={'width':360,'height':640},device_scale_factor=2,is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1',reduced_motion='reduce')
        for k,u in S.items():
            try:
                pg=await ctx.new_page(); await pg.goto(u,wait_until='networkidle',timeout=45000); await pg.wait_for_timeout(2500)
                png=await pg.screenshot(clip={'x':0,'y':0,'width':360,'height':480})
                im=Image.open(io.BytesIO(png)).convert('RGB'); im.save(f'pageone-ind-1205/shots/{k}.webp','WEBP',quality=74,method=6)
                await pg.close(); print('ok',k)
            except Exception as e: print('ERR',k,e)
        await b.close()
asyncio.run(main())
