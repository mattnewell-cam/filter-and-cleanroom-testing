"""Room PM2.5 by hour against the city's DEFRA monitors (outdoor_pm25.csv, UK-AIR SOS API, provisional)."""
import csv,statistics as st
O={r['hour_utc']:float(r['pm25']) for r in csv.DictReader(open('outdoor_pm25.csv'))}; R={}
for l in open('temtop_141_leg2.csv',encoding='utf-8').readlines()[1:]:
    p=l.split(','); k=p[0]+' '+p[1]
    if '2026-12-28 03:08'<=k<='2026-12-30 02:07': R.setdefault(k[8:13],[]).append(float(p[2]))
P=[(h,st.mean(v),O[h]) for h,v in R.items() if h in O]; q=[(r,o) for h,r,o in P if not '29 18'<=h<='29 23']
print('all but 18:00-24:00 on the 29th: %d h, room %.1f, outdoor %.1f, ratio %.2f, r %.2f'%(len(q),st.mean(r for r,_ in q),st.mean(o for _,o in q),sum(r for r,_ in q)/sum(o for _,o in q),st.correlation(*map(list,zip(*q)))))
for h,r,o in P: print(h,'%.1f %.1f'%(r,o),end=' | ')
