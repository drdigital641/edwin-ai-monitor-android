// Sitemap merge for the Page One hourly publisher (Edwin 1 Dec 2026): pure helpers in shared/pageoneSitemapMerge.ts.
import { keepLiveLlmsSections, mergeArticles, mergedLlmsArticles, mergedSitemapXml, normLoc, pageMeta, parseSitemap, sgDay, type LiveSnap } from '../base44/shared/pageoneSitemapMerge.ts';

const SITE = 'https://pageonesingapore.com';
function eq(a: unknown, b: unknown, msg = '') { if (JSON.stringify(a) !== JSON.stringify(b)) throw new Error(`${msg}\n got ${JSON.stringify(a)}\nwant ${JSON.stringify(b)}`); }
function yes(v: unknown, msg: string) { if (!v) throw new Error(msg); }
const url = (loc: string, lastmod: string, priority = '0.6') => `  <url>\n    <loc>${loc}</loc>\n` + (lastmod ? `    <lastmod>${lastmod}</lastmod>\n` : '') + `    <priority>${priority}</priority>\n  </url>`;
const page = (pub: string, h1: string, desc: string) => `<html><head><title>T | Page One</title><meta content="${desc}" name="description">
<script type="application/ld+json">{"@type":"BlogPosting","headline":"x","datePublished":"${pub}","dateModified":"${pub}"}</script></head><body><h1 class="h">${h1}</h1></body></html>`;

Deno.test('normLoc: one form per URL (https, no www, folder slash, no index.html/query, own host only)', () => {
  for (const raw of ['https://pageonesingapore.com/articles/a/', 'http://www.pageonesingapore.com/articles/a', 'https://PageOneSingapore.com/articles/a/index.html',
    'https://pageonesingapore.com/articles/a/?utm=1#x', 'https://pageonesingapore.com//articles//a/']) eq(normLoc(SITE, raw), SITE + '/articles/a/', raw);
  eq(normLoc(SITE, 'https://pageonesingapore.com/llms.txt'), SITE + '/llms.txt');
  eq(normLoc(SITE, 'https://example.com/articles/a/'), '');
});

Deno.test('sgDay: Singapore calendar day, never an invalid date', () => {
  eq(sgDay('2026-12-01'), '2026-12-01');
  eq(sgDay('2026-12-01T00:10:00+08:00'), '2026-12-01');
  eq(sgDay('2026-11-30T17:10:56Z'), '2026-12-01');
  eq(sgDay('2026-11-30T09:00:00'), '2026-11-30');
  eq(sgDay('2026-02-30'), '');
  eq(sgDay('yesterday'), '');
  eq(sgDay(undefined), '');
});

Deno.test('pageMeta reads datePublished, h1 and description from the live page', () => {
  eq(pageMeta('s', page('2026-12-01T00:05:00+08:00', 'SEO landing <em>page</em> &amp; more', 'Desc &quot;q&quot;')),
    { slug: 's', published: '2026-12-01', title: 'SEO landing page & more', desc: 'Desc "q"' });
  eq(pageMeta('s', '<h1>Owner&#x27;s &#39;list&#39;</h1>').title, "Owner's 'list'");
  eq(pageMeta('s', '<meta property="article:published_time" content="2026-11-02"><title>Only title</title>').published, '2026-11-02');
  eq(pageMeta('s', '<p>nothing</p>'), { slug: 's', published: '', title: 's', desc: '' });
});

const liveXml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n` + [
  url(SITE + '/', '2026-11-22', '1.0'),
  url(SITE + '/pricing/', '2026-11-01', '0.9'),
  url(SITE + '/articles/', '2026-12-01', '0.7'),
  url(SITE + '/articles/ctl-a/', '2026-11-11'),
  url(SITE + '/articles/runner-today/', '2026-12-01'),
  url('https://www.pageonesingapore.com/articles/runner-today', '2026-12-01'),
  url(SITE + '/articles/runner-newer/', '2026-11-20'),
  url(SITE + '/articles/runner-future/', '2027-05-05'),
  url(SITE + '/articles/gone/', '2026-11-01'),
  url(SITE + '/automotive-seo-singapore/', '2026-11-22', '0.9'),
].join('\n') + '\n</urlset>\n';

function snap(): LiveSnap {
  return {
    sitemap: parseSitemap(liveXml),
    articleSlugs: ['ctl-a', 'ctl-b', 'runner-today', 'runner-newer', 'runner-future', 'runner-new', 'runner-nodate', 'empty-folder'],
    pages: {
      'runner-today': pageMeta('runner-today', page('2026-12-01T00:10:00+08:00', 'Today', 'today desc')),
      'runner-newer': pageMeta('runner-newer', page('2026-11-18', 'Newer', 'newer desc')),
      'runner-future': pageMeta('runner-future', page('2026-11-25', 'Future', 'future desc')),
      'runner-new': pageMeta('runner-new', page('2026-11-29', 'New', 'new desc')),
      'runner-nodate': pageMeta('runner-nodate', '<h1>No date</h1>'),
      'empty-folder': null,
    },
  };
}
const ctl = [
  { slug: 'ctl-a', published: '2026-11-09', lastmod: '2026-11-11', title: 'Ctl A', desc: 'a' },
  { slug: 'ctl-b', published: '2026-11-17', lastmod: '2026-11-17', title: 'Ctl B', desc: 'b' },
];
const statics: [string, string, string][] = [['/', '1.0', '2026-11-12'], ['/pricing/', '0.9', '2026-11-11']];
const TODAY = '2026-12-01';

Deno.test('merge keeps runner articles, static and extra live URLs, with the right lastmod and no duplicates', () => {
  const s = snap();
  const arts = mergeArticles(SITE, ctl, s, TODAY);
  const xml = mergedSitemapXml(SITE, statics, arts, s, TODAY);
  const got = parseSitemap(xml);
  const locs = got.map((e) => e.loc);
  eq(locs.length, new Set(locs).size, 'no duplicate <loc>');
  const lm = Object.fromEntries(got.map((e) => [e.loc.slice(SITE.length), e.lastmod]));
  eq(lm['/'], '2026-11-22', 'static: newer live lastmod kept');
  eq(lm['/pricing/'], '2026-11-11', 'static: coded lastmod when newer');
  eq(lm['/articles/ctl-a/'], '2026-11-11');
  eq(lm['/articles/ctl-b/'], '2026-11-17', 'Controller article not yet in the live sitemap is added');
  eq(lm['/articles/runner-today/'], '2026-12-01', 'runner article kept once with its own date');
  eq(lm['/articles/runner-newer/'], '2026-11-20', 'newer live lastmod wins over datePublished');
  eq(lm['/articles/runner-future/'], '2026-11-25', 'a future lastmod is not trusted');
  eq(lm['/articles/runner-new/'], '2026-11-29', 'runner page missing from the sitemap is added from datePublished');
  eq(lm['/articles/runner-nodate/'], '', 'no date found: no <lastmod>, never invented');
  eq(lm['/articles/'], '2026-12-01', 'hub = newest article');
  eq(lm['/automotive-seo-singapore/'], '2026-11-22', 'hand-added marketing URL kept');
  yes(!('/articles/gone/' in lm) && !('/articles/empty-folder/' in lm), 'article URLs with no live page are left out');
  yes(!xml.includes('<lastmod></lastmod>') && !xml.includes(TODAY + 'T'), 'no empty or run-time lastmod');
  eq(mergedSitemapXml(SITE, statics, mergeArticles(SITE, ctl, { ...s, sitemap: parseSitemap(xml) }, TODAY), { ...s, sitemap: parseSitemap(xml) }, TODAY), xml, 'second run is a no-op');
});

Deno.test('llms article list includes runner articles once', () => {
  const s = snap();
  const txt = mergedLlmsArticles(SITE, mergeArticles(SITE, ctl, s, TODAY));
  yes(txt.includes(`- [Today](${SITE}/articles/runner-today/): today desc`), 'runner line');
  yes(txt.includes(`- [Ctl B](${SITE}/articles/ctl-b/): b`), 'controller line');
  eq(txt.split('\n').filter((l) => l.includes('/runner-today/')).length, 1);
  yes(!txt.includes('/gone/') && !txt.includes('/empty-folder/'), 'no dead pages');
});

Deno.test('the publisher merges live data into sitemap.xml and llms.txt and never writes them from a failed live read', async () => {
  const src = await Deno.readTextFile(new URL('../base44/shared/pageoneArticles.ts', import.meta.url));
  yes(/live = await liveSnapshot\(list, known, save\)/.test(src), 'publisher reads the live snapshot');
  yes(/if \(text === null\) \{ results\.push\(\{ path: rel, status: 'error'/.test(src), 'no write without a live read');
  yes(!/sitemap\.txt', /.test(src.slice(src.indexOf('const shared'), src.indexOf('const shared') + 400)), 'still no sitemap.txt');
});

Deno.test('llms.txt keeps sections that exist only in the live file, in place, and regenerates the rest', () => {
  const gen = '# P\n\n> x\n\n## At a glance\n- Price: %%PLAN%%\n\n## Prices\n- p\n\n## Articles\n- [New](u)\n';
  const live = '# P\n\n> x\n\n## At a glance\n- Price: S$100\n\n## Automotive SEO\n- hub\n\n## Prices\n- old p\n\n## Articles\n- [Old](u)\n';
  const norm = (s: string) => s.replace(/%%PLAN%%/g, 'S$100');
  eq(keepLiveLlmsSections(gen, live, norm), '# P\n\n> x\n\n## At a glance\n- Price: %%PLAN%%\n\n## Automotive SEO\n- hub\n\n## Prices\n- p\n\n## Articles\n- [New](u)\n');
  eq(keepLiveLlmsSections(gen, '', norm), gen);
  eq(keepLiveLlmsSections(gen, live + '\n## Late\n- z\n', norm).endsWith('## Articles\n- [New](u)\n\n## Late\n- z\n'), true, 'section after Articles stays after it');
  const twice = keepLiveLlmsSections(gen, live, norm);
  eq(keepLiveLlmsSections(gen, norm(twice), norm), twice, 'stable once written');
});
