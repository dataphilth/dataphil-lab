import csv,glob,collections,json,sys
D='/tmp/ddi/'
sales=collections.defaultdict(float); nmo=collections.Counter()
for r in csv.DictReader(open(D+'data_cdor.csv')):
    if r['county']=='Denver' and r['naics']=='722' and r['sales']:
        sales[int(r['year'])]+=float(r['sales']); nmo[int(r['year'])]+=1
cpi={}
for r in csv.DictReader(open(D+'data_bls_ts.csv')):
    if r['series']=='CUURS48BSEFV' and r['period']=='Annual': cpi[int(r['year'])]=float(r['value'])
q={}
for f in sorted(glob.glob(D+'raw/qcew/a_*.csv')):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        if r['own_code']=='5' and r['industry_code'] in ('722','722511'):
            q[(int(r['year']),r['industry_code'])]=dict(estabs=int(r['annual_avg_estabs']),emp=int(r['annual_avg_emplvl']),wages=float(r['total_annual_wages']),wk=int(r['annual_avg_wkly_wage']))
rows=[]
base=cpi[2025]
for y in range(2016,2026):
    a=q[(y,'722')]; f=q[(y,'722511')]
    real=sales[y]*base/cpi[y]
    rows.append(dict(year=y,months=nmo[y],sales_nominal=round(sales[y]),fafh_cpi_denver=cpi[y],sales_real_2025=round(real),
      estabs_722=a['estabs'],emp_722=a['emp'],wkly_wage_722=a['wk'],payroll_722=round(a['wages']),
      estabs_fsr=f['estabs'],emp_fsr=f['emp'],wkly_wage_fsr=f['wk'],
      real_sales_per_estab=round(real/a['estabs']),real_sales_per_worker=round(real/a['emp']),payroll_pct_sales=round(100*a['wages']/sales[y],1)))
w=csv.DictWriter(open(sys.argv[1],'w',newline=''),fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows: print(r['year'],r['sales_nominal']//10**6,r['sales_real_2025']//10**6,r['estabs_722'],r['emp_722'],r['emp_fsr'],r['wkly_wage_fsr'],r['real_sales_per_estab'],r['real_sales_per_worker'],r['payroll_pct_sales'])
