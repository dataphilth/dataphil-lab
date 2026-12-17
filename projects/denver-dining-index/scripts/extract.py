import sys, openpyxl, csv
out={}
def num(x):
    try: return float(x)
    except: return None
for p in sys.argv[2:]:
    wb = openpyxl.load_workbook(p, read_only=True, data_only=True)
    for ws in wb.worksheets:
        hdr=None
        for r in ws.iter_rows(values_only=True):
            if hdr is None:
                if r and r[0]=='Month': hdr=[str(c).strip() if c else c for c in r]
                continue
            if not isinstance(r[0],(int,float)): continue
            code=str(r[3]).replace('.0','').strip()
            if code not in ('722','721'): continue
            y,m=int(r[1]),int(r[0])
            if hdr[5]=='County':
                k=(y,m,code,r[5]); out[k]=dict(sales=num(r[8]),retailers=num(r[6]))
            else:
                for i,c in enumerate(hdr[5:],5):
                    if c and i<len(r): out[(y,m,code,c)]=dict(sales=num(r[i]),retailers=None)
w=csv.writer(open(sys.argv[1],'w',newline='')); w.writerow(['year','month','naics','county','sales','retailers'])
for k in sorted(out): w.writerow(list(k)+[out[k]['sales'],out[k]['retailers']])
print(len(out))
