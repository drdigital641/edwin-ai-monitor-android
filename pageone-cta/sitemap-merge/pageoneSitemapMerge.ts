// PAGE ONE SITEMAP MERGE (Edwin 1 Dec 2026, "PAGE ONE HOURLY PUBLISHER SITEMAP MERGE").
// The hourly publisher used to rebuild sitemap.xml and llms.txt from the Controller's Article list alone, so any
// article the night runner published straight to articles/<slug>/ (and its hand-added sitemap line) was dropped on
// the next rewrite. These pure helpers merge the generated list with what is live: the live sitemap.xml entries and
// the live articles/ folders. Rules:
// - one <loc> per URL after normalising (https, host lowercase without www, trailing slash on folder paths, no query);
// - lastmod is never the run time and never invented: Controller articles keep their own date, runner articles use
//   the page's own datePublished; the live sitemap's lastmod wins only when it is a real date, newer, and not in the
//   future (Singapore time); a runner page with neither gets no <lastmod>;
// - static/marketing URLs and any other live non-article URL (e.g. /automotive-seo-singapore/...) stay, with the
//   newer of the coded and live lastmod;
// - an /articles/<slug>/ URL whose page is no longer live is left out (it would 404).
// pageoneArticles.ts does the reading (Bridge) and the writing; everything here is side-effect free and tested.

export type SmEntry = { loc: string; lastmod: string; priority: string };
export type LiveArticle = { slug: string; published: string; title: string; desc: string };
// sitemap: the live sitemap.xml entries; articleSlugs: folders under live articles/; pages: meta read from
// articles/<slug>/index.html for slugs the Controller does not know (null = folder without a page).
export type LiveSnap = { sitemap: SmEntry[]; articleSlugs: string[]; pages: Record<string, LiveArticle | null> };
export type CtlArticle = { slug: string; published: string; lastmod: string; title: string; desc: string };
export type MergedArticle = { slug: string; published: string; lastmod: string; title: string; desc: string; runner: boolean };

const DAY = /^(\d{4})-(\d{2})-(\d{2})$/;

export function validDay(s: unknown): string {
  const m = DAY.exec(String(s ?? '').trim());
  if (!m) return '';
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] ? m[0] : '';
}

// A date or ISO date-time -> the Singapore calendar day (YYYY-MM-DD), or '' if it is not a real date.
export function sgDay(v: unknown): string {
  const s = String(v ?? '').trim();
  if (validDay(s)) return s;
  const m = /^(\d{4}-\d{2}-\d{2})T\d{2}:\d{2}(?::\d{2}(?:\.\d+)?)?(Z|[+-]\d{2}:?\d{2})?$/.exec(s);
  if (!m || !validDay(m[1])) return '';
  if (!m[2]) return m[1];
  const d = new Date(s);
  return isNaN(d.getTime()) ? '' : d.toLocaleDateString('en-CA', { timeZone: 'Asia/Singapore' });
}

export function sgToday(now = new Date()) { return now.toLocaleDateString('en-CA', { timeZone: 'Asia/Singapore' }); }

const later = (...days: string[]) => days.filter(Boolean).sort().pop() || '';

export function normLoc(site: string, raw: string): string {
  let u: URL;
  try { u = new URL(String(raw).trim(), site); } catch { return ''; }
  const host = new URL(site).hostname;
  if (u.hostname.toLowerCase().replace(/^www\./, '') !== host) return '';
  let p = u.pathname.replace(/\/{2,}/g, '/');
  if (p.endsWith('/index.html')) p = p.slice(0, -'index.html'.length);
  const last = p.split('/').pop() || '';
  if (!p.endsWith('/') && !/\.[a-z0-9]{1,5}$/i.test(last)) p += '/';
  return `https://${host}${p}`;
}

const unxml = (s: string) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/&amp;/g, '&');
const xmlEsc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export function parseSitemap(xml: string): SmEntry[] {
  const out: SmEntry[] = [];
  for (const m of String(xml || '').matchAll(/<url>([\s\S]*?)<\/url>/g)) {
    const tag = (t: string) => unxml((new RegExp(`<${t}>\\s*([^<]*?)\\s*</${t}>`).exec(m[1])?.[1]) || '');
    const loc = tag('loc');
    if (loc) out.push({ loc, lastmod: tag('lastmod'), priority: tag('priority') });
  }
  return out;
}

const unhtml = (s: string) => s.replace(/<[^>]*>/g, '').replace(/&nbsp;/g, ' ').replace(/&#0?39;|&apos;/g, "'").replace(/&quot;/g, '"')
  .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

function metaContent(html: string, key: string): string {
  for (const t of html.matchAll(/<meta\b[^>]*>/gi)) {
    const attrs: Record<string, string> = {};
    for (const a of t[0].matchAll(/([a-zA-Z:-]+)\s*=\s*("([^"]*)"|'([^']*)')/g)) attrs[a[1].toLowerCase()] = a[3] ?? a[4] ?? '';
    if ((attrs.name || attrs.property || '').toLowerCase() === key) return unhtml(attrs.content || '');
  }
  return '';
}

// Reads the article's own publish date, title and description from its live HTML.
export function pageMeta(slug: string, html: string): LiveArticle {
  const ld = /"datePublished"\s*:\s*"([^"]+)"/.exec(html)?.[1];
  const published = sgDay(ld) || sgDay(metaContent(html, 'article:published_time'));
  const h1 = /<h1\b[^>]*>([\s\S]*?)<\/h1>/i.exec(html)?.[1];
  const title = (h1 && unhtml(h1)) || metaContent(html, 'og:title') || unhtml(/<title>([\s\S]*?)<\/title>/i.exec(html)?.[1] || '') || slug;
  const desc = metaContent(html, 'description') || metaContent(html, 'og:description');
  return { slug, published, title, desc };
}

export function mergeArticles(site: string, ctl: CtlArticle[], snap: LiveSnap, today: string): MergedArticle[] {
  const liveLm = new Map<string, string>();
  for (const e of snap.sitemap) { const k = normLoc(site, e.loc); if (k && !liveLm.has(k)) liveLm.set(k, e.lastmod); }
  const okLive = (loc: string) => { const d = validDay(liveLm.get(loc)); return d && d <= today ? d : ''; };
  const seen = new Set<string>();
  const out: MergedArticle[] = [];
  for (const a of ctl) {
    if (seen.has(a.slug)) continue;
    seen.add(a.slug);
    out.push({ ...a, lastmod: later(validDay(a.lastmod), okLive(`${site}/articles/${a.slug}/`)), runner: false });
  }
  for (const slug of snap.articleSlugs) {
    const meta = snap.pages[slug];
    if (seen.has(slug) || !meta) continue;
    seen.add(slug);
    const live = okLive(`${site}/articles/${slug}/`);
    out.push({ slug, published: meta.published, title: meta.title, desc: meta.desc, runner: true,
      lastmod: later(meta.published, live && (!meta.published || live >= meta.published) ? live : '') });
  }
  return out.sort((x, y) => (y.published || y.lastmod).localeCompare(x.published || x.lastmod) || x.slug.localeCompare(y.slug));
}

// statics: [path, priority, coded lastmod] in sitemap order.
export function mergedSitemapXml(site: string, statics: [string, string, string][], arts: MergedArticle[], snap: LiveSnap, today: string): string {
  const live = new Map<string, SmEntry>();
  for (const e of snap.sitemap) { const k = normLoc(site, e.loc); if (k && !live.has(k)) live.set(k, e); }
  const okLive = (loc: string) => { const d = validDay(live.get(loc)?.lastmod); return d && d <= today ? d : ''; };
  const out = new Map<string, SmEntry>();
  const add = (loc: string, lastmod: string, priority: string) => { if (loc && !out.has(loc)) out.set(loc, { loc, lastmod, priority }); };
  for (const [p, pr, lm] of statics) { const loc = normLoc(site, site + p); add(loc, later(validDay(lm), okLive(loc)), pr); }
  const hub = `${site}/articles/`;
  add(hub, later(okLive(hub), ...arts.map((a) => a.lastmod)), '0.7');
  for (const a of arts) add(`${site}/articles/${a.slug}/`, a.lastmod, '0.6');
  // Any other live URL that is not an article page stays exactly as it is (its own lastmod and priority).
  for (const [loc, e] of live) if (!/\/articles\/[^/]+\/$/.test(loc.slice(site.length))) add(loc, e.lastmod, e.priority);
  const rows = [...out.values()].map((e) => `  <url>\n    <loc>${xmlEsc(e.loc)}</loc>\n` + (e.lastmod ? `    <lastmod>${xmlEsc(e.lastmod)}</lastmod>\n` : '')
    + (e.priority ? `    <priority>${xmlEsc(e.priority)}</priority>\n` : '') + '  </url>');
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${rows.join('\n')}\n</urlset>\n`;
}

export function mergedLlmsArticles(site: string, arts: MergedArticle[]): string {
  return arts.slice(0, 100).map((a) => `- [${a.title}](${site}/articles/${a.slug}/): ${String(a.desc || '').replace(/\s+/g, ' ').trim()}`).join('\n');
}
