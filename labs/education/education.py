"""Genesis public learning edition; generated from original summaries and the reproducible lab."""
import html
import json
import sys
from pathlib import Path
LABS=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(LABS/'evidence'))
from registry import experiment

def esc(value): return html.escape(str(value),quote=True)

QUESTIONS=[
    ("What does a close numerical match establish?",["The builders intended the scale","A numerical resemblance worth testing","A lost civilisation existed"],1,"A resemblance is an observation under the chosen assumptions, not evidence of intent by itself."),
    ("Why calculate two exact-fit scales?",["To see whether the same scale fits both targets exactly","To date the pyramid","To measure Earth's age"],0,"The two required scales differ. Rounded dimensions and dependent geometry limit the inference."),
    ("What is needed to evaluate coincidence?",["A more dramatic story","A predetermined comparison population and allowed scales","A larger scaling factor"],1,"A controlled comparison needs a sampling process, rules, uncertainties and a multiple-comparison-aware null model."),
    ("What does the Observatory currently model?",["Actual ancient local skies","The precise date of an astrological age","Mean celestial pole motion with three fixed reference stars"],2,"Stellar proper motion, nutation and local horizon geometry remain outside the current model."),
    ("Can a literary flood account prove a global flood?",["Not without independent physical evidence","Yes, if it has a long chronology","Yes, if other stories share motifs"],0,"Genre, variants, transmission and independent geological chronology are separate evidence."),
    ("What would distinguish a simulation hypothesis empirically?",["The existence of a computer","A specified prediction differing from alternatives","A philosophical argument alone"],1,"A conditional philosophical argument is not experimental detection.")
]

def publication():
    result=experiment()
    seed=json.loads((LABS/'evidence'/'seed.json').read_text(encoding='utf-8'))
    refs=''.join(f'<li><strong>{esc(s["id"])} — {esc(s["title"])}</strong>: {esc(s["kind"])}. {esc(s["scope"])}. <a href="{esc(s["url"])}">Source</a></li>' for s in seed['source'])
    rows=''.join(f'<tr><th scope="row">{label}</th><td>{value:,.3f}</td></tr>' for label,value in [
        ('Scaled height (km)',result['scaled_height_km']),('Scaled perimeter (km)',result['scaled_perimeter_km']),
        ('Polar radius reference (km)',result['reference_polar_km']),('Equatorial circumference reference (km)',result['reference_equatorial_km']),
        ('Height relative difference (%)',result['radius_error_pct']),('Perimeter relative difference (%)',result['perimeter_error_pct']),
        ('Exact-fit height scale',result['radius_exact_scale']),('Exact-fit perimeter scale',result['perimeter_exact_scale'])])
    return f'''<p class="tag">Genesis Publications · First digital learning edition · 2 December 2026</p>
<h1>Operation 43,200</h1><p><strong>Investigating the geometry of civilisation</strong></p><p>Free educational reading edition. Original explanatory text and schematic; independent scholarly and editorial review pending. Not a peer-reviewed paper or an offer for sale.</p>
<p><a href="/research/academy.html">Take the learning course</a> · <a href="/research/documentary.html">Read the documentary treatment</a></p>
<article class="panel"><h2>1 · A question written in stone</h2><p>A number can open an investigation, but it cannot tell us by itself why a monument was built. The immediate source of this particular 43,200 proposal is Doug Keenan's guest article on Graham Hancock's website (S01), rather than a directly inspected passage of Hancock's book. We ask whether a resemblance to Earth's dimensions requires deliberate encoding or has other explanations.</p><p>The Egyptian ministry's monument summary (S02) gives an original height of about 146.5 metres. The approximate 230.3-metre base side (S04) comes from a secondary summary. Both are rounded inputs, not an independently verified survey with uncertainty bounds.</p></article>
<article class="panel"><h2>2 · Measure before interpreting</h2>
<svg viewBox="0 0 480 210" role="img" aria-label="Schematic triangle with height 146.5 metres and base 230.3 metres, beside a square with perimeter four times its side" style="width:100%;max-width:620px;height:auto"><path d="M30 155 L135 24 L240 155Z" fill="#263b4e" stroke="#e5ca92" stroke-width="2"/><path d="M135 24V155" stroke="#e5ca92" stroke-dasharray="5 5"/><text x="145" y="90" fill="#eee8da" font-size="13">146.5 m</text><text x="135" y="178" text-anchor="middle" fill="#eee8da" font-size="13">230.3 m</text><rect x="310" y="36" width="118" height="118" fill="#263b4e" stroke="#e5ca92" stroke-width="2"/><text x="369" y="176" text-anchor="middle" fill="#eee8da" font-size="13">4 × 230.3 m</text></svg>
<p class="muted">Original schematic, not a survey or scale drawing.</p><p>Multiply height and base perimeter by the proposed scale, then divide by 1,000 to convert metres into kilometres. Compare the first with polar radius and the second with equatorial circumference. The experiment derives circumference from the indexed reference equatorial radius using 2πr (S03); the original NASA table still needs direct rechecking.</p>
<table style="width:100%;border-collapse:collapse;text-align:left">{rows}</table>
<p>The two exact-fit scales are different. The quantities share monument geometry, and neither their numerical closeness nor their combination establishes intent. <a href="/#lab">Change the calculator inputs</a> or <a href="/research/data/experiment.json">inspect the exact lab output</a>.</p></article>
<article class="panel"><h2>3 · Three explanations</h2><p><strong>Intentional encoding:</strong> Did the builders deliberately select a scale and Earth targets? Seek independent contemporary evidence. <strong>Architectural design:</strong> Could local construction conventions explain the proportions? Bartlett's alternative interpretation (S05) requires full-text review. <strong>Selection:</strong> Could the match emerge from choosing the monument, units, scale and tolerances after seeing the results? An exact-fit scale can always be calculated for a chosen positive length and target.</p><p>None of these hypotheses is resolved by the current experiment. <a href="/research/evidence.html">Inspect the evidence registry</a>.</p></article>
<article class="panel"><h2>4 · Design a fair comparison</h2><p>Before acquiring comparison data, record the monument population, inclusion rules, source surveys, acceptable scales, target quantities, uncertainties, loss function and statistical controls. Keep the original 43,200 observation labelled exploratory. Test new predictions on held-out monuments and publish negative results. No chance probability is assigned by this edition.</p><p>Exercise: change the scale once, record both errors, then explain why choosing the better fit afterward changes the interpretation.</p></article>
<article class="panel"><h2>5 · From Earth to the sky</h2><p>Precession is a separate astronomical phenomenon, not evidence that the builders encoded Earth. The Observatory implements long-term mean-pole motion with three fixed J2000 reference stars. It omits proper motion, nutation and local horizon geometry. A model comparison with one reference vector is not an independent historical sky reconstruction.</p><p><a href="/research/observatory.html">Explore the changing north</a> · <a href="/research/atlas.html">Explore seven research programmes</a>.</p></article>
<article class="panel"><h2>6 · What remains unknown</h2><p>The current result is numerical proximity under rounded assumptions. Ancient intention, statistical significance, precise monument alignment and independent archaeological validation remain unresolved. A responsible learning product must remain open to correction even when its central question is commercially attractive.</p><h3>Source notes</h3><ol>{refs}</ol><p><a href="/research/academy.html">Test your understanding</a></p></article>'''

def academy():
    modules=[
        ('01','Evidence before interpretation','Distinguish a source from a claim and a hypothesis.','/research/evidence.html'),
        ('02','Geometry and units','Reproduce height and perimeter scaling and record both errors.','/research/publication.html'),
        ('03','Competing explanations','Design a comparison before selecting results.','/research/graph.html'),
        ('04','The changing sky','Select two epochs and explain the fixed-star limitation.','/research/observatory.html'),
        ('05','Civilisations and ancient texts','Compare source types, provenance and uncertainty across programmes.','/research/atlas.html'),
        ('06','Scientific reasoning','Identify what evidence would distinguish a hypothesis from alternatives.','/research/atlas-graph.html')
    ]
    cards=''.join(f'<article class="panel"><p class="tag">Module {i}</p><h2>{esc(t)}</h2><p>{esc(d)}</p><a href="{u}">Open learning material</a></article>' for i,t,d,u in modules)
    qhtml=[]
    for i,(q,options,answer,explanation) in enumerate(QUESTIONS):
        choices=''.join(f'<label style="display:block;padding:6px"><input type="radio" name="q{i}" value="{j}"> {esc(v)}</label>' for j,v in enumerate(options))
        qhtml.append(f'<fieldset class="panel"><legend>{i+1}. {esc(q)}</legend>{choices}<p id="feedback{i}" aria-live="polite"></p></fieldset>')
    data=json.dumps([{'answer':a,'explanation':e} for _,_,a,e in QUESTIONS],ensure_ascii=True).replace('<','\\u003c')
    return '<p class="tag">Genesis Academy · Free self-directed learning</p><h1>Learn to test a claim.</h1><p>Six learning modules and a six-question knowledge check. No account, data collection, accreditation or certification.</p><div class="grid">'+cards+'</div><h2>Knowledge check</h2><form id="quiz">'+''.join(qhtml)+'<button type="submit" style="padding:12px">Check answers</button><button type="reset" style="padding:12px">Reset</button><p id="score" role="status"></p></form><script>const answers='+data+''';const form=document.getElementById('quiz');form.addEventListener('submit',e=>{e.preventDefault();let score=0;answers.forEach((a,i)=>{const selected=form.querySelector('input[name="q'+i+'"]:checked');const feedback=document.getElementById('feedback'+i);const correct=selected!==null&&Number(selected.value)===a.answer;if(correct)score++;feedback.textContent=selected?(correct?'Correct. ':'Review. ')+a.explanation:'Unanswered. Select an answer to receive feedback.'});document.getElementById('score').textContent=score+' / '+answers.length+' correct. Self-check only.'});const clearFeedback=()=>{document.getElementById('score').textContent='';answers.forEach((a,i)=>document.getElementById('feedback'+i).textContent='')};form.addEventListener('change',clearFeedback);form.addEventListener('reset',clearFeedback);</script>'''

def documentary():
    scenes=[
        ('00:00–00:40','The question','Original schematic of a pyramid and Earth.','A numerical resemblance invites a question, not an answer.','Label artistic visuals and distinguish the monument from the schematic.'),
        ('00:40–01:40','The experiment','Screen capture of the calculator and source notes.','Show the two calculated distances and the assumptions behind them.','Use rounded dimensions and cite the source limitations.'),
        ('01:40–02:35','The alternatives','Three research cards from the knowledge graph.','Compare deliberate encoding, architectural design and selection effects.','No hypothesis is declared proven.'),
        ('02:35–03:25','The sky changes','Screen capture of the Observatory timeline.','Earth’s mean pole moves; the lab demonstrates the model with three fixed stars.','No ancient alignment reconstruction or direct connection to the pyramid.'),
        ('03:25–04:15','What would convince us?','Research atlas and an empty comparison worksheet.','Define a fair test and invite viewers to reproduce the calculation.','State the unanswered questions and proposed controls.')
    ]
    return '<p class="tag">Genesis Documentary · Production treatment</p><h1>Geometry of civilisation</h1><p>Original 4 minute 15 second documentary treatment. This is a storyboard and narration outline, not a completed film. No new media rights or production expenditure are claimed.</p>'+''.join(f'<article class="panel"><p class="tag">{esc(t)}</p><h2>{esc(title)}</h2><p><strong>Visual:</strong> {esc(v)}</p><p><strong>Narration direction:</strong> {esc(n)}</p><p><strong>Evidence control:</strong> {esc(c)}</p></article>' for t,title,v,n,c in scenes)+'<p><a href="/heritage.html">Explore the existing cinematic heritage</a> · <a href="/research/publication.html">Read the research edition</a></p>'

def collections():
    gates=['Independent editorial and scientific review','Original art and third-party rights clearance','Demand evidence from voluntary reader feedback','Format, sample, print quality and supplier quotes','Landed costs, sustainable margin and fulfilment','Merchant, tax, privacy, safety and returns compliance','Hosting eligibility, payment testing and owner launch decision']
    return '<p class="tag">Genesis Collections · Product qualification</p><h1>Objects that extend discovery.</h1><p>Free digital reading edition available in this release candidate. Proposed print learning guide and companion geometry worksheet: unqualified concepts, not offers for sale. No checkout, price, preorder, payment, inventory or supplier commitment.</p><article class="panel"><h2>Operation 43,200 · learning guide</h2><p>Proposed physical edition of the free original educational text, with diagrams and exercises. Research conclusions remain independent of sales.</p><a href="/research/publication.html">Read the digital learning edition</a><h3>Qualification gates — pending</h3><ul>'+''.join(f'<li>{esc(g)}</li>' for g in gates)+'</ul><p>Commercial validation has not been performed. No tracking or collection of visitor details is implemented.</p></article><p><a href="/#collections">Explore the wider collection concepts</a></p>'

PAGES={'publication.html':('Operation 43,200',publication),'academy.html':('Genesis Academy',academy),'documentary.html':('Documentary treatment',documentary),'collections.html':('Collections qualification',collections)}
