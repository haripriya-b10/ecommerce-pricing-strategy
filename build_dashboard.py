import json, pandas as pd
cols = ['product_name','main_category','discount_percentage','discounted_price','rating','rating_count','discount_band']
df = pd.read_csv('data/clean.csv')
df['over'] = df.index.isin(df[(df.discount_percentage > 60) & (df.rating < 4) &
    (df.rating_count < df.groupby('main_category').rating_count.transform('median'))].index)
data = json.dumps(df[cols + ['over']].to_dict('records')).replace('<', '\\u003c')
html = '''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Discount strategy dashboard</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/plotly.js/2.35.2/plotly.min.js"></script>
<style>
:root{color-scheme:dark;--bg:#0f1020;--card:#191a31;--line:#2c2e50;--text:#e8e9f7;--acc:#818cf8;--hot:#fb7199}
*{box-sizing:border-box}
body{font-family:system-ui,sans-serif;margin:0 auto;max-width:1150px;padding:16px;background:var(--bg);color:var(--text)}
header{text-align:center;background:linear-gradient(120deg,#26246a,#4f46e5);color:#fff;padding:28px 16px;border-radius:14px}
h1{margin:0 0 6px;font-size:2.1rem}h2{margin:24px 0 12px;text-align:center}
label{display:block;text-align:center;margin:16px 0;font-weight:600}
select{font:inherit;padding:8px 12px;border-radius:8px;border:1px solid var(--acc);background:var(--card);color:var(--text)}
.k{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-bottom:14px}
.k span{background:var(--card);padding:16px;border-radius:14px;text-align:center;border-top:4px solid var(--acc)}.k b{display:block;font-size:2rem}
.g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.g>div{background:var(--card);border-radius:14px;overflow:hidden;min-width:0}
.g>div:first-child{grid-column:1/-1}
.t{background:var(--card);border-radius:14px;overflow:auto;max-height:440px}
table{border-collapse:collapse;width:100%;font-size:.85rem}th{position:sticky;top:0;background:#2b2a6b}
td,th{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}tr:hover td{background:#23244a}
td:nth-child(3){color:var(--hot);font-weight:700}
@media(max-width:700px){.g{grid-template-columns:minmax(0,1fr)}.k{grid-template-columns:repeat(2,1fr)}}
</style></head><body>
<header><h1>E-commerce Discount Strategy Analysis</h1><div>Where can we discount less? Demand is estimated from rating count, not units sold.</div></header>
<label>Category <select id="f"><option value="">All categories</option></select></label>
<div class="k" id="k"></div>
<div class="g"><div id="a"></div><div id="b"></div><div id="c"></div></div>
<h2>Over-discounted products</h2><div class="t"><table id="t"></table></div>
<script>
const D=__DATA__, B=['0-20%','20-40%','40-60%','60-80%','80%+'];
const med=a=>{a=[...a].sort((x,y)=>x-y);const n=a.length;return n?(a[(n-1)>>1]+a[n>>1])/2:null};
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length;
const esc=s=>String(s).replace(/[&<>"]/g,c=>'&#'+c.charCodeAt(0)+';');
const cats=[...new Set(D.map(d=>d.main_category))].sort();
cats.forEach(c=>f.add(new Option(c,c)));
const ax={automargin:true,gridcolor:'#2c2e50',zerolinecolor:'#44477a'};
const lay=t=>({title:{text:t},margin:{l:55,r:35,b:50,t:50},height:360,autosize:true,xaxis:{...ax},yaxis:{...ax},paper_bgcolor:'rgba(0,0,0,0)',plot_bgcolor:'rgba(0,0,0,0)',font:{color:'#e8e9f7'}});
const o={responsive:true,displayModeBar:false};
function draw(){
 const r=D.filter(d=>!f.value||d.main_category===f.value);
 k.innerHTML=[['Products',r.length],['Average discount',avg(r.map(d=>d.discount_percentage)).toFixed(1)+'%'],
  ['Median selling price','₹'+med(r.map(d=>d.discounted_price)).toLocaleString('en-IN')],
  ['Average rating',avg(r.map(d=>d.rating)).toFixed(2)]].map(x=>`<span>${x[0]}<b>${x[1]}</b></span>`).join('');
 const m=cats.map(c=>[c,med(D.filter(d=>d.main_category===c).map(d=>d.discount_percentage))]).sort((x,y)=>y[1]-x[1]);
 Plotly.react('a',[{type:'bar',x:m.map(x=>x[0]),y:m.map(x=>x[1]),marker:{color:m.map(x=>!f.value||x[0]===f.value?'#818cf8':'#3a3c66')}}],lay('Median discount % by category'),o);
 Plotly.react('b',[{x:B,y:B.map(b=>med(r.filter(d=>d.discount_band===b).map(d=>d.rating_count))),mode:'lines+markers',line:{color:'#818cf8',width:4},marker:{size:11},fill:'tozeroy',fillcolor:'rgba(129,140,248,.18)'}],lay('Median rating count by discount band'),o);
 Plotly.react('c',[{x:r.map(d=>d.discount_percentage),y:r.map(d=>d.rating),text:r.map(d=>esc(d.product_name.slice(0,60))),mode:'markers',type:'scatter',marker:{opacity:.5,size:8,color:'#fb7199'}}],lay('Discount % vs rating'),o);
 const v=r.filter(d=>d.over).sort((x,y)=>y.discount_percentage-x.discount_percentage);
 t.innerHTML='<tr><th>Product<th>Category<th>Discount<th>Rating<th>Rating count</tr>'+(v.map(d=>`<tr><td>${esc(d.product_name.slice(0,80))}<td>${esc(d.main_category)}<td>${d.discount_percentage}%<td>${d.rating}<td>${d.rating_count}</tr>`).join('')||'<tr><td colspan=5>No products match the rule in this category.</tr>');
}
f.onchange=draw;draw();
</script></body></html>'''
open('docs/index.html','w',encoding='utf-8').write(html.replace('__DATA__', data))
print('Wrote docs/index.html')
