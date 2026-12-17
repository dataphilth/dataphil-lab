import re,json
P=json.load(open('/tmp/peer/peer.json'))
b=open('/tmp/ddi/body.html').read(); t=open('/tmp/ddi/tail.html').read()
sec='''<section class="band"><div class="wrap">
<h2>No big city lost more restaurant jobs than Denver</h2>
<p>Put Denver next to 12 other large metros and it stands out on all three counts. From 2019 to 2025, full-service restaurant jobs in Denver County fell 18%, the steepest drop of the 13. Weekly pay rose 50%, the most of any. And Denver menu prices rose 45%, second only to Boston. Phoenix, Miami, Houston and Tampa added full-service jobs over the same years (gray bars).</p>
<div class="grid2">
<div><h3 class="small mute" style="font-weight:600;margin:0">Change in full-service restaurant jobs, 2019 to 2025</h3>
<div class="bars" id="pjobs"></div></div>
<div><h3 class="small mute" style="font-weight:600;margin:0">Change in restaurant menu prices, 2019 to 2025</h3>
<div class="bars" id="pcpi"></div></div>
</div>
<details><summary>Show the numbers</summary><div class="scroll"><table id="ptbl"><thead><tr><th>Metro</th><th>County</th><th>Menu prices</th><th>Full-service jobs 2019</th><th>Full-service jobs 2025</th><th>Change</th><th>Weekly pay 2019</th><th>Weekly pay 2025</th><th>Change</th></tr></thead><tbody></tbody></table></div></details>
<p class="small mute">Jobs and pay are for each metro's core county (Denver, Maricopa, Dallas, Harris, Fulton, Miami-Dade, King, San Diego, Hennepin, Hillsborough, the District of Columbia, Suffolk and Cook), from BLS QCEW, NAICS 722511, private. Menu prices are BLS CPI food away from home for the whole metro area, annual averages. These are the large metros BLS publishes a restaurant price index for; Austin, Nashville and Charlotte don't have one.</p>
</div></section>

'''
m=re.search(r'<section class="band(?: alt)?"><div class="wrap grid2">\n<div><h2>Growth moved to the suburbs',b)
assert m, 'anchor'
b=b[:m.start()]+sec+b[m.start():]
b=b.replace('<li><b>Turnover:</b>','<li><b>Other cities:</b> BLS QCEW annual averages for each metro\'s core county, 2019 and 2025, and BLS CPI food away from home for 13 metro areas.</li>\n<li><b>Turnover:</b>',1)
i=0
def alt(mm):
    global i; i+=1
    return '<section class="band alt">' if i%2==1 else '<section class="band">'
b=re.sub(r'<section class="band(?: alt)?">',alt,b)
js='const PEER='+json.dumps(P)+''';
const sg=v=>(v>0?'+':v<0?'−':'')+Math.abs(v).toFixed(0)+'%';
const pb=(id,k)=>{const r=[...PEER].sort((a,c)=>a[k]-c[k]);const mx=Math.max(...r.map(a=>Math.abs(a[k])));$(id).innerHTML=r.map(a=>`<div class="bar${a[0]==='Denver'?' d':''}"><span>${a[0]}</span><div style="width:${Math.abs(a[k])/mx*100}%${a[k]>0?';background:#8a94a3':''}"></div><span>${sg(a[k])}</span></div>`).join('')};
pb('pjobs',3);(()=>{const r=[...PEER].sort((a,c)=>c[2]-a[2]);const mx=Math.max(...r.map(a=>a[2]));$('pcpi').innerHTML=r.map(a=>`<div class="bar${a[0]==='Denver'?' d':''}"><span>${a[0]}</span><div style="width:${a[2]/mx*100}%"></div><span>${sg(a[2])}</span></div>`).join('')})();
const CN={'08031':'Denver','04013':'Maricopa','48113':'Dallas','48201':'Harris','13121':'Fulton','12086':'Miami-Dade','53033':'King','06073':'San Diego','27053':'Hennepin','12057':'Hillsborough','11001':'District of Columbia','25025':'Suffolk','17031':'Cook'};
$('ptbl').tBodies[0].innerHTML=PEER.map(a=>`<tr><td>${a[0]}</td><td>${CN[a[1]]}</td><td>${sg(a[2])}</td><td>${fmt(a[5])}</td><td>${fmt(a[6])}</td><td>${sg(a[3])}</td><td>$${a[7]}</td><td>$${a[8]}</td><td>${sg(a[4])}</td></tr>`).join('');
const MG='''
t=t.replace('const MG=',js,1)
open('/tmp/ddi/body.html','w').write(b);open('/tmp/ddi/tail.html','w').write(t);print('ok')
