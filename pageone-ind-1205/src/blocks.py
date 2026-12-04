from engine import e, AUTHOR, PRICE_A
def P(*ps): return '\n'.join(f'<p class="reveal">{x}</p>' for x in ps)
def cards(items): return '<div class="cards two" style="margin-top:24px">'+''.join(f'<div class="card reveal"><h3>{e(t)}</h3><p>{d}</p></div>' for t,d in items)+'</div>'
def steps(items): return '<ol class="steps reveal">'+''.join(f'<li><span>{i+1}</span><div><h3>{e(t)}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(items))+'</ol>'
def table(head,rows,note=None):
    t='<div class="table-wrap reveal"><table class="rank-table"><thead><tr>'+''.join(f'<th>{e(h)}</th>' for h in head)+'</tr></thead><tbody>'
    for r in rows: t+='<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>'
    t+='</tbody></table></div>'
    if note: t+=f'<p class="auto-note reveal">{note}</p>'
    return t
def kpis(items): return '<div class="kpis reveal">'+''.join(f'<div class="kpi"><div class="label">{l}</div><div class="value">{v}</div><div class="delta">{d}</div></div>' for l,v,d in items)+'</div>'
def link(href,text,ext=False): return f'<a class="link" href="{href}"'+(' target="_blank" rel="noopener"' if ext else '')+f'>{text}</a>'
GSC='Google Search Console, 28 days 4 Nov to 1 Dec 2026'
COST_H='How much does it cost?'
