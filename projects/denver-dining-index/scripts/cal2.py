import sys,re
OLD_CSS_START='.cal{display:grid;'
NEW_CSS='''.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;margin:12px 0 18px}.cal-h{font-size:13px;color:var(--mute);padding:2px 4px}.cal-d{min-height:84px;padding:5px 6px;border-radius:4px;background:light-dark(#eef0f3,#1a1e25);font-size:12px;line-height:1.25;overflow:hidden}.cal-d b{display:flex;justify-content:space-between;font-size:13px;margin-bottom:3px}.cal-d b em{font-style:normal;font-weight:700;font-size:11px;opacity:.75}.cal-d span{display:block;overflow-wrap:anywhere;border-left:3px solid var(--c);padding-left:4px;margin:0 0 2px}.cal-d.l1{background:light-dark(#d6e4f2,#1d3550)}.cal-d.l2{background:light-dark(#9cbfe2,#2b5482)}.cal-d.l3{background:#0b4f8a;color:#fff}.cal-d.hol{box-shadow:inset 0 0 0 2px var(--red)}.cal-d.wk{font-weight:600}
.k-ar{--c:#e8a33d}.k-br{--c:#fb4f14}.k-cc{--c:#2e9e6b}.k-ss{--c:#a8b83a}.k-th{--c:#a56cc1}.k-ho{--c:var(--red)}
.calkey{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--mute);margin:10px 0 0}.calkey i{display:inline-block;width:14px;height:14px;border-radius:3px;vertical-align:-2px;margin-right:5px}.calkey .sw{border-left:4px solid var(--c);width:0;height:14px;border-radius:0}
@media(max-width:600px){.cal .cal-d{min-height:58px;padding:3px 4px}.cal .cal-d b{font-size:12px}.cal .cal-d span{font-size:0;line-height:0;height:5px;overflow:hidden;color:transparent;border-left:0;padding:0;border-radius:2px;background:var(--c);margin:3px 0 0}}
.caldet{min-height:22px;font-size:14px;margin:-8px 0 0;color:var(--ink)}.cal-d{cursor:pointer}.cal-d.sel{outline:2px solid var(--ink);outline-offset:1px}
.busy{list-style:none;padding:0;margin:8px 0 0}.busy li{display:grid;grid-template-columns:104px 30px 1fr;gap:8px;padding:7px 0;border-bottom:1px solid var(--line);font-size:14px}.busy li b{font-variant-numeric:tabular-nums}.busy li span{color:var(--mute)}'''
OLD_P='<p>Nuggets and Avalanche home games at Ball Arena, Colorado Convention Center shows and holidays, December 17 to February 14. Darker nights have more going on. Use it to plan staffing, prep and pre-theater seatings.</p>\n<div class="cal" id="cal" tabindex="-1"></div>'
NEW_P='''<p>Every home game, convention show, Stock Show day and touring Broadway run in and around downtown, December 17 to February 14. A day's shade is a count of how many of these are on at once. The number in each day's corner is that count. Holidays are outlined, not counted.</p>
<div class="calkey"><span><i style="background:light-dark(#eef0f3,#1a1e25)"></i>Nothing listed</span><span><i style="background:light-dark(#d6e4f2,#1d3550)"></i>1 thing on</span><span><i style="background:light-dark(#9cbfe2,#2b5482)"></i>2 things on</span><span><i style="background:#0b4f8a"></i>3 or more</span><span><i style="box-shadow:inset 0 0 0 2px var(--red)"></i>Holiday</span></div>
<div class="calkey"><span class="k-ar"><i class="sw"></i>Ball Arena game: Nuggets, Avalanche, Mammoth</span><span class="k-br"><i class="sw"></i>Broncos at Empower Field</span><span class="k-cc"><i class="sw"></i>Convention Center show</span><span class="k-ss"><i class="sw"></i>National Western Stock Show</span><span class="k-th"><i class="sw"></i>Broadway at the Buell</span></div>
<div class="cal" id="cal" tabindex="-1"></div>
<p class="caldet" id="caldet" aria-live="polite">Tap or click a day to see what\'s on.</p>
<h3 style="margin:22px 0 4px">The busiest days</h3>
<p class="small mute" style="margin:0">Every day with three or more things on, most first.</p>
<ul class="busy" id="busy"></ul>'''
OLD_CAP_RE=re.compile(r'<p class="small mute">Schedules as listed on December 16, 2026:.*?</p>',re.S)
NEW_CAP='<p class="small mute">Schedules as published: NBA.com (Nuggets), NHL.com (Avalanche, with start times), coloradomammoth.com, denverbroncos.com, nationalwestern.com (Stock Show, January 9 to 24), denvercenter.org (touring shows at the Buell Theatre) and denverconvention.com, checked December 16 to 18, 2026. Times are Mountain. Nuggets tip times aren\'t shown here. The Broncos\' last regular-season home game, against the Chargers, is January 9 or 10, with the date not yet set, so it isn\'t on the calendar. Convention days show the event\'s published dates; attendance isn\'t published. Concerts and the Denver Center\'s own plays aren\'t included.</p>'
OLD_H2='<h2>The next 60 nights downtown</h2>'
NEW_H2='<h2>What\'s on downtown, day by day</h2>'
OLD_SRC='<li><b>Events:</b> NBA.com Nuggets schedule, the Avalanche 2026-27 schedule checked against NHL.com, and the Colorado Convention Center calendar, December 16, 2026.</li>'
NEW_SRC='<li><b>Events:</b> NBA.com Nuggets schedule; NHL.com Avalanche schedule; coloradomammoth.com; denverbroncos.com 2026 home schedule; nationalwestern.com; Denver Center for the Performing Arts 2026-27 season; Colorado Convention Center calendar. Checked December 16 to 18, 2026.</li>'
JS_RE=re.compile(r'const NUG=.*?\$\(\'cal\'\)\.innerHTML=cells;',re.S)
NEW_JS=r'''const NUG={"12-17":"ATL","12-19":"LAL","12-27":"IND","12-28":"MIN","1-2":"NYK","1-3":"DET","1-5":"PHX","1-14":"MEM","1-16":"CHA","1-17":"ORL","1-19":"UTA","1-21":"WAS","1-23":"MIL","1-25":"SAC","1-31":"POR","2-2":"OKC","2-4":"DAL","2-5":"LAC","2-11":"CHI"};
const AVS={"12-18":["CAR","7 pm"],"12-20":["SEA","6 pm"],"12-29":["STL","7 pm"],"1-4":["VGK","7 pm"],"1-6":["OTT","7:30 pm"],"1-8":["SEA","7 pm"],"1-10":["NSH","6 pm"],"1-18":["VAN","1 pm"],"1-20":["BOS","7 pm"],"1-24":["DAL","3 pm"],"1-26":["EDM","7 pm"],"1-30":["BUF","3 pm"]};
const MAM={"1-1":"GA","1-9":"ROC","1-15":"SD","1-29":"TOR","2-6":"HFX"};
const BRO={"12-25":["BUF","2:30 pm"]};
const RUN=[["cc","Decadence",[2026,11,30],[2026,11,31]],["cc","Sportsmen's Show",[2027,0,7],[2027,0,10]],["cc","Cheer & Dance",[2027,0,16],[2027,0,17]],["cc","Rocky Mtn Dental",[2027,0,21],[2027,0,23]],["cc","ProGreen Expo",[2027,0,27],[2027,0,27]],["cc","Garden & Home Show",[2027,1,13],[2027,1,21]],["cc","ExhibitorLive",[2027,1,14],[2027,1,17]],
["ss","Stock Show",[2027,0,9],[2027,0,24]],
["th","Mannheim Steamroller",[2026,11,18],[2026,11,19]],["th","Elf",[2026,11,22],[2026,11,27]],["th","Book of Mormon",[2027,0,5],[2027,0,17]],["th","Legally Blonde",[2027,1,5],[2027,1,7]]];
const HOL={"12-24":"Christmas Eve","12-25":"Christmas","12-31":"New Year's Eve","1-1":"New Year's Day","1-18":"MLK Day","2-14":"Valentine's Day"};
const esc=x=>String(x).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
let cells='',d0=new Date(2026,11,17);const DAYS=[];
const WD=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
cells+=WD.map(w=>`<div class="cal-h">${w}</div>`).join('')+'<div></div>'.repeat(d0.getDay());
for(let k=0;k<60;k++){const d=new Date(2026,11,17+k),key=(d.getMonth()+1)+'-'+d.getDate(),tags=[];
if(NUG[key])tags.push(['ar','Nuggets v '+NUG[key]]);if(AVS[key])tags.push(['ar','Avs v '+AVS[key][0]+', '+AVS[key][1]]);if(MAM[key])tags.push(['ar','Mammoth v '+MAM[key]+', 7 pm']);if(BRO[key])tags.push(['br','Broncos v '+BRO[key][0]+', '+BRO[key][1]]);
RUN.forEach(([c,n,a,b])=>{const A=new Date(...a),B=new Date(...b);if(d>=A&&d<=B)tags.push([c,n])});
const n=tags.length,lv=Math.min(3,n),all=HOL[key]?[...tags,['ho',HOL[key]]]:tags;
DAYS.push([d,n,tags]);
const lab=d.toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'})+': '+(n?all.map(t=>t[1]).join(', '):'nothing listed'+(HOL[key]?', '+HOL[key]:''));
cells+=`<div class="cal-d l${lv}${HOL[key]?' hol':''}" title="${esc(lab)}" aria-label="${esc(lab)}"><b>${d.getDate()===1||k===0?d.toLocaleString('en-US',{month:'short'})+' ':''}${d.getDate()}${n?`<em>${n}</em>`:''}</b>${all.map(([c,x])=>`<span class="k-${c}">${esc(x)}</span>`).join('')}</div>`}
$('cal').innerHTML=cells;
$('cal').addEventListener('click',e=>{const c=e.target.closest('.cal-d');if(!c)return;document.querySelectorAll('.cal-d.sel').forEach(x=>x.classList.remove('sel'));c.classList.add('sel');$('caldet').textContent=c.title});
$('busy').innerHTML=DAYS.filter(x=>x[1]>=3).sort((a,b)=>b[1]-a[1]||a[0]-b[0]).map(([d,n,t])=>`<li><b>${d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'})}</b><b>${n}</b><span>${t.map(x=>esc(x[1])).join(' · ')}</span></li>`).join('');'''
for f in sys.argv[1:]:
    s=open(f).read();c=0
    m=re.search(r'\.cal\{display:grid;[^\n]*',s)
    if m: s=s[:m.start()]+NEW_CSS+s[m.end():];c+=1
    for a,b in [(OLD_P,NEW_P),(OLD_H2,NEW_H2),(OLD_SRC,NEW_SRC)]:
        if a in s: s=s.replace(a,b);c+=1
    s2,k=OLD_CAP_RE.subn(NEW_CAP,s);s=s2;c+=k
    s2,k=JS_RE.subn(lambda m:NEW_JS,s);s=s2;c+=k
    open(f,'w').write(s);print(f,c)
