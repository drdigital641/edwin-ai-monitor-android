"""llms.txt merge (4 Dec 2026). The build writes llms.txt with today's counts and "Last updated"; the Bridge autoSitemap adds a
"## Recent pages" section on live for pages published outside the build (guides by Grok, Hon Win articles, new hubs).
  python3 src/llms_merge.py <live llms.txt> [build llms.txt] [out]
keeps the build file and appends live's "## Recent pages" lines whose URL the build file does not already list."""
import re
import sys


def merge(live, build):
    i = live.find('## Recent pages')
    if i < 0:
        return build
    have = set(re.findall(r'\((https://[^)\s]+)\)', build))
    keep = []
    for ln in live[i:].split('\n')[1:]:
        m = re.search(r'\((https://[^)\s]+)\)', ln)
        if m and m.group(1) not in have:
            keep.append(ln); have.add(m.group(1))
    return build.rstrip('\n') + ('\n\n## Recent pages\n' + '\n'.join(keep) + '\n' if keep else '\n')


if __name__ == '__main__':
    live = open(sys.argv[1], encoding='utf-8').read()
    bp = sys.argv[2] if len(sys.argv) > 2 else 'site-live/llms.txt'
    out = sys.argv[3] if len(sys.argv) > 3 else bp
    open(out, 'w', encoding='utf-8').write(merge(live, open(bp, encoding='utf-8').read()))
    print('wrote', out)
