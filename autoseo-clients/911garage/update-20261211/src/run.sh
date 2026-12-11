set -e
python3 /tmp/build/build.py >/dev/null
cd /tmp/out911; mkdir -p assets
curl -s -o assets/site.css https://autoseo.my/preview/911garage/assets/site.css
sha256sum assets/site.css | cut -c1-64 > /tmp/build/css_live.sha
cat >> assets/site.css <<'CSS'

/* 11 Dec 2026: real photo, CTA rows, light-section lists */
.photo{margin:0;background:var(--panel);border:1px solid var(--line);padding:8px;max-width:520px;justify-self:center}
.photo img{display:block;width:100%;height:auto}
.photo figcaption{color:var(--dim);font-size:12px;padding:8px 4px 2px}
.photo.wide-photo{margin:0 auto}
.cta-row{display:flex;flex-wrap:wrap;gap:10px}
.cta-row .btn,.hero-cta .btn{margin-top:12px}
.visit-note{margin-top:32px;border-top:1px solid var(--line);padding-top:8px}
.facts .v a{color:inherit;text-decoration:underline}
.sec.light .prose ul,.sec.light .prose li{color:var(--muted2)}
.prose li{margin:0 0 6px;list-style:disc}
CSS
python3 - <<'PY'
from PIL import Image
im=Image.open('/tmp/g911/gphoto1.jpg').convert('RGB')
im.save('/tmp/out911/assets/shopfront.jpg',quality=82,optimize=True,progressive=True)
im.save('/tmp/out911/assets/shopfront.webp',quality=80)
PY
sed "s/var SITE='SLUG'/var SITE='911garage'/" /mnt/project-files/templates/new-site-starter/p1-cta.js > p1-cta.js
H=$(sha256sum p1-cta.js | cut -c1-8); grep -rl "__CTAV__" --include=index.html . | xargs -r sed -i "s/__CTAV__/$H/g"
curl -s -o sitemap.xml https://autoseo.my/preview/911garage/sitemap.xml; curl -s -o llms.txt https://autoseo.my/preview/911garage/llms.txt
sha256sum sitemap.xml llms.txt > /tmp/build/live_misc.sha
python3 - <<'PY'
s=open('sitemap.xml').read(); u='https://autoseo.my/preview/911garage/'
add=[f'<url><loc>{u}{p}</loc></url>' for p in ['articles/porsche-scheduled-service-what-to-ask/','ms/articles/porsche-scheduled-service-what-to-ask/','zh/articles/porsche-scheduled-service-what-to-ask/'] if f'<loc>{u}{p}</loc>' not in s]
s=s.replace('</urlset>','\n'.join(add)+'\n</urlset>'); open('sitemap.xml','w').write(s)
l=open('llms.txt').read()
l=l.replace('WhatsApp: number pending.','WhatsApp or call: 019-866 3162 (+60 19-866 3162). Hours: Mon to Fri 9am to 6pm, Sat 9am to 3pm, Sun closed.')
if 'porsche-scheduled-service-what-to-ask' not in l: l=l.replace('- https://autoseo.my/preview/911garage/about/','- https://autoseo.my/preview/911garage/articles/porsche-scheduled-service-what-to-ask/\n- https://autoseo.my/preview/911garage/about/')
open('llms.txt','w').write(l)
PY
find . -name "*.new" -delete
echo built
