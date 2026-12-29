"""Build dashboard.html from netflix_cleaned.csv.  Run: python build_dashboard.py"""
import json
import pandas as pd
from plotly.offline import get_plotlyjs

df = pd.read_csv("netflix_cleaned.csv")
cols = ["type", "country", "year_added", "audience", "listed_in"]
data = json.dumps(df[cols].values.tolist()).replace("</", "<\\/")
top = df.loc[df.country != "Unknown", "country"].value_counts().head(15).index
options = "".join(f"<option>{c}</option>" for c in top)

page = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Netflix catalogue dashboard</title>
<style>
:root{color-scheme:light;--ink:#1d2433;--bg:#eef1f4;--card:#fff;--hi:#b3202a}
body{margin:0;padding:24px;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}
main{max-width:1100px;margin:auto}h1{margin:0;border-left:8px solid var(--hi);padding-left:12px}
select{font:inherit;padding:6px;margin:0 16px 12px 6px}
#kpi{font-size:20px;margin:8px 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:12px}
.grid div,section{background:var(--card);border-radius:4px;min-width:0}section{padding:8px 20px;margin-top:12px}
</style><script>__PLOTLY__</script></head><body><main>
<h1>Netflix catalogue dashboard</h1><p>Titles added up to 25 September 2021.</p>
<label>Type<select id="t"><option value="">All</option><option>Movie</option><option>TV Show</option></select></label>
<label>Country<select id="c"><option value="">All</option>__OPTIONS__</select></label>
<p id="kpi" aria-live="polite"></p>
<div class="grid"><div id="a"></div><div id="b"></div><div id="g"></div><div id="d"></div></div>
<section><h2>Predictive models</h2>
<p><b>Trend:</b> a flat last-value estimate (about 953 titles per release year, 2021-2023) beat the trend models on 2018-2020. Uncertainty is high.</p>
<p><b>Classification:</b> Random Forest predicts Movie or TV Show with 79% test accuracy (baseline 70%), but finds only 44% of TV shows.</p>
<p>These results are for the whole dataset and do not change with the filters.</p></section>
<section><h2>Recommendations</h2><ol>
<li>Collect viewing and rating data before making content investment decisions; this catalogue cannot show demand.</li>
<li>Fill in missing directors and countries to improve search and reporting.</li>
<li>Add title descriptions so recommendations can match on subject, not only genre.</li>
<li>Review why most TV shows have one season, comparing renewals against viewing data.</li></ol></section>
</main><script>
const R=__DATA__;
const count=a=>a.reduce((m,k)=>(m[k]=(m[k]||0)+1,m),{});
function bar(id,title,pairs,horizontal){
  const k=pairs.map(p=>p[0]),v=pairs.map(p=>p[1]);
  Plotly.react(id,[{type:"bar",x:horizontal?v:k,y:horizontal?k:v,orientation:horizontal?"h":"v",marker:{color:"#b3202a"}}],
    {title:{text:title},height:340,margin:{l:horizontal?170:45,r:15,t:50,b:40},yaxis:{autorange:horizontal?"reversed":true}},
    {responsive:true,displayModeBar:false});
}
const top=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,10);
function draw(){
  const t=document.getElementById("t").value,c=document.getElementById("c").value;
  const r=R.filter(x=>(!t||x[0]===t)&&(!c||x[1]===c));
  const movies=r.filter(x=>x[0]==="Movie").length;
  document.getElementById("kpi").textContent=`${r.length} titles: ${movies} movies and ${r.length-movies} TV shows`;
  bar("a","Titles added per year (2021 partial)",Object.entries(count(r.map(x=>x[2]))));
  bar("b","Audience group",top(count(r.map(x=>x[3]))));
  bar("g","Top genres",top(count(r.flatMap(x=>x[4].split(", ")))),true);
  bar("d","Top countries",top(count(r.map(x=>x[1]).filter(x=>x!=="Unknown"))),true);
}
document.querySelectorAll("select").forEach(s=>s.onchange=draw);draw();
</script></body></html>"""
page = page.replace("__OPTIONS__", options).replace("__DATA__", data).replace("__PLOTLY__", get_plotlyjs())
open("dashboard.html", "w", encoding="utf-8").write(page)
print("Saved dashboard.html")
