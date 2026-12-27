"""Optional offline renderer. python render.py values.json output.html"""
import sys,re,json,html
from pathlib import Path
from urllib.parse import urlsplit
def render(v):
    t=Path(__file__).with_name('map.html').read_text()
    d=v['data']; n=d['nodes']; e=d['edges']; refs=d['refs']
    h=html.escape
    colors=d.get('palette',[v['color']]*len(d['cols']))
    if len(colors)<len(d['cols']) or not all(re.fullmatch(r'#[a-fA-F0-9]{6}',x) for x in [v['color'],*colors]):
        raise ValueError('Invalid palette')
    if any(urlsplit(url).scheme!='https' or not urlsplit(url).hostname for _,url in refs.values()):
        raise ValueError('Expected HTTPS source')
    if not __debug__:
        raise ValueError('Run validation without Python optimization')
    assert d['start'] in n and d['paths'] and set(d['paths'])<=set(n)
    assert len({(a['row'],a['col']) for a in n.values()})==len(n)
    assert len({tuple(sorted((a['a'],a['b']))) for a in e})==len(e)
    for a in e:
        l,r=n[a['a']],n[a['b']]
        assert a['why'] and a['t'] in ('P','S','R')
        assert l['row']<r['row'] or (a['t']=='R' and l['row']==r['row'] and l['col']<r['col']),a
    def link(k):
        label,url=refs[k]
        assert urlsplit(url).scheme=='https' and urlsplit(url).hostname
        return '<a class="ref" target="_blank" rel="noopener noreferrer" href="'+h(url)+'">'+h(label)+' ↗</a>'
    fallback=''
    for k,a in n.items():
        assert re.fullmatch('[1-9][0-9]*',k) and a['refs'] and a['task'] and a['desc']
        assert 0<=a['row']<len(d['stages']) and 0<=a['col']<len(d['cols'])
        rel=''
        for b in e:
            if k in [b['a'],b['b']]:
                rel+='<p>'+h(n[b['a']]['name']+{'P':' → 必須 → ','S':' → 推奨 → ','R':' ‥ 関連 ‥ '}[b['t']]+n[b['b']]['name']+'　'+b['why'])+'</p>'
        assert rel
        fallback+='<article><h3>'+h(k+' '+a['name']+'　'+d['stages'][a['row']]+'・'+a['role'])+'</h3>'+h(a['desc'])+'<p>課題　'+h(a['task'])+'</p>'+rel+''.join(map(link,a['refs']))+'</article>'
    vals={k:h(str(x)) for k,x in v.items() if k not in ['data','art','aux','fallback','refs']}
    vals.update(art=v.get('art',''),aux=v.get('aux',''),refs=''.join(map(link,refs)),fallback=fallback,data=json.dumps(d,ensure_ascii=False).replace('<',r'\u003c'))
    vals.setdefault('paper','#f2f6f6');vals.setdefault('en','')
    return re.sub('@@(\\w+)@@',lambda m:vals[m[1]],t)
if __name__=='__main__':
    Path(sys.argv[2]).write_text(render(json.loads(Path(sys.argv[1]).read_text(encoding='utf8'))),encoding='utf8')
