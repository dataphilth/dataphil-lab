import re,json,csv
b=open('/tmp/ddi/body.html').read(); t=open('/tmp/ddi/tail.html').read()
def sub(s,old,new):
    assert old in s, old[:70]; return s.replace(old,new,1)
# --- sales by city
i=b.find('<p>From 2019 to 2025, restaurant sales grew 42% in Douglas County'); j=b.find('</p>',i)+4
b=b[:i]+"<p>Denver is a consolidated city and county, so Denver County's restaurant sales are the City of Denver's. The state also reports restaurant sales for the metro's larger cities. From 2019 to 2025 they grew 52% in Thornton, 38% in Arvada and 27% to 28% in Aurora, Centennial and Lakewood, against 22% in Denver and 12% in Boulder. Only Thornton beat the 45% rise in menu prices. At the county level Douglas grew fastest, at 42%, and Denver's share of metro restaurant sales slipped from 36.9% to 35.3%.</p>"+b[j:]
b=sub(b,'<p class="small mute">Denver-area menu prices rose 45% over the same years. Colorado Department of Revenue, NAICS 722, by county.</p>',
 '<p class="small mute">Denver-area menu prices rose 45% over the same years. Colorado Department of Revenue, retail sales in major cities by industry, NAICS 722 (food services and drinking places).</p>')
t=sub(t,'const CT=[["Douglas",41.6],["Adams",37.8],["Jefferson",32.3],["Arapahoe",24.7],["Denver",21.8],["Boulder",19.7]];',
 'const CT=[["Thornton",52.1],["Arvada",37.8],["Centennial",28.2],["Lakewood",27.9],["Aurora",27.1],["Westminster",22.9],["Denver",21.8],["Boulder",12.3]];')
t=sub(t,"bar(n,v,50,n==='Denver','+'+v+'%')","bar(n,v,55,n==='Denver','+'+v+'%')")
# --- turnover, Denver-specific
i=b.find('<div><h2>Turnover is back below 2019</h2>'); j=b.find('</div>\n</div></section>',i)+6
b=b[:i]+'''<div><h2>Denver restaurant staff are staying longer</h2>
<p>Census Bureau data for Denver's own restaurants and bars shows turnover falling. Among workers on steady jobs, 18% to 21% turned over each quarter from 2016 to 2019; in 2025 it was 14.4%, the lowest of the six metro counties. Restaurants also hire far less: about 43,300 hires in 2025 against 64,000 in 2019, a third fewer. Steady workers earned $3,509 a month in 2025, up 42% from 2019 and well above the suburban counties ($2,755 to $2,884).</p>
<h3 class="small mute" style="font-weight:600;margin:16px 0 0">Quarterly turnover, Denver restaurants and bars</h3>
<div class="bars" id="sep"></div>
<h3 class="small mute" style="font-weight:600;margin:16px 0 0">2025 quarterly turnover by metro county</h3>
<div class="bars" id="sepc"></div>
<p class="small mute">U.S. Census Bureau Quarterly Workforce Indicators, NAICS 722, private employers, turnover among stable jobs averaged across the year's quarters; 2025 covers January to September. Pay is what employers report to the state, including tips run through payroll. Nationally, BLS shows the same direction: restaurant and hotel separations fell from 79% of the workforce in 2019 to 65% in 2025.</p></div>'''+b[j:]
t=sub(t,'const SP=[[2016,74],[2017,72],[2018,75],[2019,79],[2020,134],[2021,85],[2022,84],[2023,75],[2024,65],[2025,65]];',
 'const SP=[[2016,18.6],[2017,18.4],[2018,18.2],[2019,20.7],[2020,18.2],[2021,20.6],[2022,19.1],[2023,18.1],[2024,15.8],[2025,14.4]];\nconst SPC=[["Douglas",15.8],["Adams",15.7],["Boulder",15.1],["Jefferson",15.1],["Arapahoe",14.8],["Denver",14.4]];')
t=sub(t,"$('sep').innerHTML=SP.map(([y,v])=>bar(y,v,140,y===2025,v+'%')).join('');",
 "$('sep').innerHTML=SP.map(([y,v])=>bar(y,v,22,y===2025,v.toFixed(1)+'%')).join('');\n$('sepc').innerHTML=SPC.map(([n,v])=>bar(n,v,22,n==='Denver',v.toFixed(1)+'%')).join('');")
# --- food: Denver groceries
i=b.find('<div><h2>Steak and seafood costs outran the menu</h2>'); k=b.find('</p>',i)+4
b=b[:k]+"\n<p>There is no Denver-only wholesale price; beef and seafood trade on national markets. Denver's grocery prices are the local check, and they rose 24% from 2019 to 2025, less than the U.S. average of 30%. Denver menu prices rose 45%. So food costs alone don't explain Denver's menu inflation; payroll climbing from 39% to 46% of sales points to labor.</p>"+b[k:]
# --- sources and downloads
b=sub(b,'<li><b>Turnover:</b>','<li><b>Denver turnover, hires and pay:</b> U.S. Census Bureau Quarterly Workforce Indicators (LEHD), Colorado county files, NAICS 722, private, 2016 to 2025.</li>\n<li><b>City sales:</b> Colorado Department of Revenue, retail sales in major cities by industry, NAICS 722, 2016 to September 2026.</li>\n<li><b>Denver groceries:</b> BLS CPI food at home, Denver-Aurora-Lakewood and U.S., annual averages.</li>\n<li><b>National turnover:</b>')
b=sub(b,'<a href="data/liquor_licenses_nov2026.csv">November 2026 liquor license counts</a>.','<a href="data/liquor_licenses_nov2026.csv">November 2026 liquor license counts</a>, <a href="data/cdor_city_sales_722.csv">monthly restaurant sales by city</a>, <a href="data/qwi_metro_722.csv">Denver and metro turnover, hires and pay</a>.')
b=b.replace("State sales data covers all of Denver County and every kind of restaurant and bar.","Denver is a consolidated city and county, so the county sales figures are the city's. State sales data covers every kind of restaurant and bar.",1)
open('/tmp/ddi/body.html','w').write(b);open('/tmp/ddi/tail.html','w').write(t)
# data files
import shutil
shutil.copy('/tmp/city/city722.csv','/tmp/ddi/out/data/cdor_city_sales_722.csv')
d=json.load(open('/tmp/qwi/qwi722.json'))
with open('/tmp/ddi/out/data/qwi_metro_722.csv','w',newline='') as f:
    w=csv.writer(f);ks=['TurnOvrS','EmpS','Emp','HirA','HirN','Sep','EarnS','EarnHirNS'];w.writerow(['county','quarter']+ks)
    for c,s in d.items():
        for q in sorted(s): w.writerow([c,q]+[s[q][k] for k in ks])
print('ok')
