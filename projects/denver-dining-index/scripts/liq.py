import openpyxl,collections,json,sys
D='/tmp/liq/'
def rows(f):
    ws=openpyxl.load_workbook(D+f,read_only=True).worksheets[0]
    it=ws.iter_rows(values_only=True);h=next(it)
    return [dict(zip(h,r)) for r in it if any(r)]
A=rows('9592b596-All_State_LIQ_Licenses_Nov_26.xlsx')
R=rows('11c9eb96-Recently_Approved_Liquor_Licenses_Nov_26.xlsx')
X=rows('7af541b7-Recently_Expired_and_Surrendered_Licenses_Nov_26.xlsx')
ON=('Hotel & Restaurant','Tavern','Brew Pub','Beer & Wine','Distillery Pub','Vintner','Lodging & Entertainment')
on=lambda t:t and t.startswith(ON)
def grp(t):
    for k in ON:
        if t.startswith(k):return k
METRO=['Denver','Aurora','Lakewood','Boulder','Arvada','Westminster','Englewood','Centennial','Golden','Wheat Ridge','Edgewater','Littleton','Thornton','Commerce City','Greenwood Village','Broomfield','Castle Rock','Parker','Highlands Ranch','Lone Tree']
city=lambda c:(c or '').strip().title()
a=[r for r in A if on(r['LICENSE TYPE'])]
print('statewide on-prem active',len(a))
cc=collections.Counter(city(r['CITY']) for r in a)
print([(c,cc[c]) for c in METRO])
den=[r for r in a if city(r['CITY'])=='Denver']
print('Denver by type',collections.Counter(grp(r['LICENSE TYPE']) for r in den))
z=collections.Counter(str(r['ZIP'])[:5] for r in den);print('Denver ZIP',z.most_common(15))
# airport
print('80249',z['80249'])
r=[x for x in R if on(x['LICENSE TYPE'])];x=[y for y in X if on(y['License Type'])]
print('Nov approvals on-prem',len(r),'Nov exp/surr on-prem',len(x))
rc=collections.Counter(city(y['CITY']) for y in r);xc=collections.Counter(city(y['City']) for y in x)
print('approved by city',rc.most_common(20));print('closed by city',xc.most_common(20))
for y in r:
    if city(y['CITY']) in METRO: print('NEW',city(y['CITY']),y['LICENSEE NAME'],'|',y['DOING BUSINESS AS'],'|',y['LICENSE TYPE'],y['ZIP'])
for y in x:
    print('OUT',city(y['City']),y['Company Name'],'|',y['DBA'],'|',y['License Type'],y['License Status'],y['Zip'])
print(collections.Counter(grp(y['LICENSE TYPE']) for y in r), collections.Counter(grp(y['License Type']) for y in x))
# Denver new licenses: are they in All-state? check license no prefix
print('Approved license nos sample',[y['LICENSE NO'] for y in r][:10])

import re
def nm(y):
    a,b=y['LICENSEE NAME'] or '',y['DOING BUSINESS AS'] or ''
    ent=lambda s:bool(re.search(r'\b(LLC|L\.L\.C|INC|LLP|LP|CORP|ENTERPRISES|HOLDINGS|PROPERTIES)\b\.?',s,re.I))
    n=a if (ent(b) or not b) and not ent(a) else (b if not ent(b) else a)
    return n.title() if n.isupper() else n
M=['Denver','Aurora','Boulder','Lakewood','Littleton','Westminster','Arvada','Centennial','Parker','Greenwood Village','Golden','Englewood','Wheat Ridge','Edgewater']
cityc=sorted([[c,cc[c]] for c in M],key=lambda x:-x[1])
zips=[[('80249 (airport)' if k=='80249' else k),v] for k,v in z.most_common(10)]
new=sorted([[nm(y),city(y['CITY']),str(y['ZIP'])[:5],grp(y['LICENSE TYPE'])] for y in r if city(y['CITY']) in METRO],key=lambda q:(q[1]!='Denver',q[1],q[0]))
json.dump({'city':cityc,'zip':zips,'new':new},open('/tmp/ddi/liq.json','w'))
for q in new: print(q)
