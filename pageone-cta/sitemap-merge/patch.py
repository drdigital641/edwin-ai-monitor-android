# Applies the sitemap-merge change to a Bridge checkout: python3 patch.py <root containing base44/ and tests/>
import sys, re, pathlib
root = pathlib.Path(sys.argv[1])
p = root / 'base44/shared/pageoneArticles.ts'
s = p.read_text()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:80], s.count(old))
    s = s.replace(old, new)
rep("import { readFile, writeFile, sha256, BridgeError, backupTgz, deleteSitemapTxt } from './bridgeOps.ts';",
    "import { readFile, writeFile, sha256, BridgeError, backupTgz, deleteSitemapTxt, listDir } from './bridgeOps.ts';\n"
    "import { type CtlArticle, type LiveArticle, type LiveSnap, keepLiveLlmsSections, mergeArticles, mergedLlmsArticles, mergedSitemapXml, pageMeta, parseSitemap, sgToday } from './pageoneSitemapMerge.ts';")
old_sm = s[s.index('function sitemapXml(list: any[]) {'):s.index('async function currentSha(rel: string)')]
new_sm = '''// Controller articles in the shape the live merge needs (pageoneSitemapMerge.ts).
function ctlArticles(list: any[]): CtlArticle[] {
  return list.map((a) => ({ slug: String(a.slug), published: String(a.published_date || ''), lastmod: modDate(a), title: String(a.h1 || a.title || ''),
    desc: String(a.excerpt || a.meta_description || '') }));
}

// SITEMAP MERGE (Edwin 1 Dec 2026): static pages + Controller articles + what is live (night-runner articles, hand-added
// URLs such as /automotive-seo-singapore/). One <loc> per URL; lastmod = the page's own date, or the live lastmod when
// that is newer and not in the future; never the run time. Rules in pageoneSitemapMerge.ts.
export function sitemapXml(list: any[], live: LiveSnap, today = sgToday()) {
  const statics = STATIC_PAGES.map(([p, pr]) => [p, pr, PAGE_LASTMOD[p] || STATIC_LASTMOD] as [string, string, string]);
  return mergedSitemapXml(SITE, statics, mergeArticles(SITE, ctlArticles(list), live, today), live, today);
}

// llms.txt: generated sections + the merged article list; sections that exist only in the live file are kept.
export function llmsTxt(list: any[], live: LiveSnap, today = sgToday()) {
  const arts = mergeArticles(SITE, ctlArticles(list), live, today);
  const gen = arts.length ? LLMS_BASE + '\\n## Articles\\n' + mergedLlmsArticles(SITE, arts) + '\\n' : LLMS_BASE;
  return keepLiveLlmsSections(gen, live.llms || '', priced);
}

'''
s = s.replace(old_sm, new_sm)
rep('''async function currentSha(rel: string): Promise<string | null> {
  try { return (await readFile(SITE_KEY, rel)).sha256; } catch (e) { if (e instanceof BridgeError && e.status === 404) return null; throw e; }
}
''', '''async function currentSha(rel: string): Promise<string | null> {
  try { return (await readFile(SITE_KEY, rel)).sha256; } catch (e) { if (e instanceof BridgeError && e.status === 404) return null; throw e; }
}

// What is live, for the sitemap merge: sitemap.xml, the articles/ folders, and (only for slugs the Controller does not
// know) each page's own datePublished, title and description. Page reads are cached per folder mtime in
// PageOnePublishState ('live:<slug>'), so a normal hourly run costs 3 Bridge reads (sitemap.xml, llms.txt, the folder list). Any read error throws, and the
// caller then leaves sitemap.xml and llms.txt as they are instead of writing a shorter list.
async function liveSnapshot(list: any[], known: Map<string, any>, save: (key: string, value: any) => Promise<unknown>): Promise<LiveSnap> {
  let smText = '';
  try { const r: any = await readFile(SITE_KEY, 'sitemap.xml'); smText = String(r.content || ''); }
  catch (e) { if (!(e instanceof BridgeError && e.status === 404)) throw e; }
  let llms = '';
  try { const r: any = await readFile(SITE_KEY, 'llms.txt'); llms = String(r.content || ''); }
  catch (e) { if (!(e instanceof BridgeError && e.status === 404)) throw e; }
  const dir: any = await listDir(SITE_KEY, 'articles');
  const folders = (dir?.entries || []).filter((e: any) => e.type === 'folder' && !e.belongsToSite && slugOk(String(e.name)));
  const ctl = new Set(list.map((a) => String(a.slug)));
  const pages: Record<string, LiveArticle | null> = {};
  for (const f of folders) {
    const slug = String(f.name);
    if (ctl.has(slug)) continue;
    const key = 'live:' + slug, cached = known.get(key);
    if (cached && cached.mtime === f.modified && 'meta' in cached) { pages[slug] = cached.meta; continue; }
    let meta: LiveArticle | null = null;
    try { const r: any = await readFile(SITE_KEY, `articles/${slug}/index.html`); meta = pageMeta(slug, String(r.content || '')); }
    catch (e) { if (!(e instanceof BridgeError && e.status === 404)) throw e; }
    pages[slug] = meta;
    const value = { mtime: f.modified, meta };
    known.set(key, value);
    await save(key, value);
  }
  return { sitemap: parseSitemap(smText), articleSlugs: folders.map((f: any) => String(f.name)), pages, llms };
}
''')
rep('''  const shared: [string, string][] = [
    ['articles/index.html', indexPage(list)], ['sitemap.xml', sitemapXml(list)], ['llms.txt', llmsTxt(list)], // sitemaps are .xml only (Edwin 16 Nov 2026)
  ];
  for (const [rel, text] of shared) {
    if (held(rel)) { results.push({ path: rel, status: 'held' }); continue; }
''', '''  // SITEMAP MERGE (Edwin 1 Dec 2026): sitemap.xml and llms.txt merge in what is live; without a clean live read they are left alone.
  let live: LiveSnap | null = null;
  let liveError = '';
  try { live = await liveSnapshot(list, known, save); } catch (e) { liveError = (e instanceof Error ? e.message : String(e)).slice(0, 200); }
  const shared: [string, string | null][] = [
    ['articles/index.html', indexPage(list)], ['sitemap.xml', live ? sitemapXml(list, live) : null], ['llms.txt', live ? llmsTxt(list, live) : null], // sitemaps are .xml only (Edwin 16 Nov 2026)
  ];
  for (const [rel, text] of shared) {
    if (held(rel)) { results.push({ path: rel, status: 'held' }); continue; }
    if (text === null) { results.push({ path: rel, status: 'error', error: 'Live read for the sitemap merge failed, so it was left as it is: ' + liveError }); continue; }
''')
p.write_text(s)
t = root / 'tests/sitemapTxtCleanup.test.ts'
ts = t.read_text()
old = r"""yes(/\['articles\/index\.html', indexPage\(list\)\], \['sitemap\.xml', sitemapXml\(list\)\], \['llms\.txt', llmsTxt\(list\)\]/.test"""
new = r"""yes(/\['articles\/index\.html', indexPage\(list\)\], \['sitemap\.xml', live \? sitemapXml\(list, live\) : null\], \['llms\.txt', live \? llmsTxt\(list, live\) : null\]/.test"""
assert ts.count(old) == 1
t.write_text(ts.replace(old, new))
print('patched')
