import sys,re,html,csv
F=re.S|re.I
w=csv.writer(open(sys.argv[1],'w',newline='')); w.writerow(['series','year','period','value'])
for p in sys.argv[2:]:
    t=open(p,encoding='utf-8',errors='ignore').read()
    sid=re.search(r'Series Id:</th><td class="catalog">([^<]+)',t).group(1).strip()
    m=re.search(r'(Series Title|Industry):</th><td class="catalog">([^<]+)',t); title=m.group(2).strip() if m else ''
    tab=re.search(r'<table id="table0"[^>]*>(.*?)</table>',t,F).group(1)
    head=[re.sub('<[^>]+>','',h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>',re.search(r'<thead>(.*?)</thead>',tab,F).group(1),F)]
    n=0
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>',re.search(r'<tbody>(.*?)</tbody>',tab,F).group(1),F):
        cells=[html.unescape(re.sub('<[^>]+>','',c)).strip() for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>',tr,F)]
        for h,v in zip(head[1:],cells[1:]):
            v=v.replace('(P)','').strip()
            if v: w.writerow([sid,cells[0],h,v]); n+=1
    print(sid,'|',title,'|',head,n)
