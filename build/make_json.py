# Build the dashboard data file from aggregated tables only (no plot records, no coordinates of plots)
import csv, json, collections
R=lambda p: list(csv.DictReader(open(p)))
sets={}
for km in (75,100,150):
  hx=sets[km]=[]
  for r in R(f'dash_hex{km}.csv'):
    f=lambda k,d=4 if km==100 else 7: round(float(r[k]),d)
    hx.append([round(float(r['cx'])/1000),round(float(r['cy'])/1000),int(r['n']),min(round(float(r['forest']),1), 4.9 if float(r['forest'])<5 else 100),round(float(r['acres'])/1000)]+[v for k in ('use','dev','ag','all') for v in (f(k+'_net'),f(k+'_se'))])
st=collections.defaultdict(dict)
for r in R('dash_state.csv'):
    st[r['state']][r['var']]=[int(r['ac']),int(r['se'])]; st[r['state']]['plots']=int(r['plots']); st[r['state']]['end']=int(r['end'])
rg=collections.defaultdict(dict)
for r in R('dash_region.csv'): rg[r['region']][r['var']]=[int(r['ac']),int(r['se'])]
# check against the earlier independent state table (netchange.R, matched to the US Forest Service online tool)
mx=0
for r in R('../forest_netchange_20261204/netchange_state.csv'):
    for k in ('gain','loss'):
        a=float(r[k]); b=st[r['state']][k][0]; mx=max(mx,abs(a-b)/max(a,1))
print('states',len(st),'max rel diff vs netchange_state.csv',mx)
SO="AL AR FL GA KY LA MS NC OK SC TN TX VA".split(); WE="AZ CA CO ID MT NV NM OR UT WA WY".split()
names={}
import re
ab={'alabama':'AL','arizona':'AZ','arkansas':'AR','california':'CA','colorado':'CO','connecticut':'CT','delaware':'DE','district of columbia':'DC','florida':'FL','georgia':'GA','idaho':'ID','illinois':'IL','indiana':'IN','iowa':'IA','kansas':'KS','kentucky':'KY','louisiana':'LA','maine':'ME','maryland':'MD','massachusetts':'MA','michigan':'MI','minnesota':'MN','mississippi':'MS','missouri':'MO','montana':'MT','nebraska':'NE','nevada':'NV','new hampshire':'NH','new jersey':'NJ','new mexico':'NM','new york':'NY','north carolina':'NC','north dakota':'ND','ohio':'OH','oklahoma':'OK','oregon':'OR','pennsylvania':'PA','rhode island':'RI','south carolina':'SC','south dakota':'SD','tennessee':'TN','texas':'TX','utah':'UT','vermont':'VT','virginia':'VA','washington':'WA','west virginia':'WV','wisconsin':'WI','wyoming':'WY'}
reg=lambda a: 'South' if a in SO else 'West' if a in WE else 'North'
groups=collections.OrderedDict()
for r in R('dash_states_xy.csv'): groups.setdefault(r['group'],[]).append((int(r['X']),int(r['Y']),ab[r['region']]))
edge=collections.defaultdict(set); seg={}
for g,p in groups.items():
    for a,b in zip(p,p[1:]):
        k=tuple(sorted([a[:2],b[:2]])); edge[k].add(reg(a[2])); seg[k]=k
borders=[[round(a[0]/1000),round(a[1]/1000),round(b[0]/1000),round(b[1]/1000)] for k,(a,b) in seg.items() if len(edge[k])>1]
out=[]
for g,p in groups.items():
    pts=[(round(x/1000),round(y/1000)) for x,y,_ in p]; keep=[pts[0]]
    for q in pts[1:]:
        if abs(q[0]-keep[-1][0])+abs(q[1]-keep[-1][1])>=6: keep.append(q)
    if len(keep)>=3: out.append([p[0][2],[c for q in keep for c in q]])
for a in st: st[a]['region']=reg(a)
hx=sets[100]
d={'hexalt':{'75':sets[75],'150':sets[150]},'hex':hx,'hexcols':['x_km','y_km','plots','forest_pct','land_kac','use_net','use_se','dev_net','dev_se','ag_net','ag_se','all_net','all_se'],'state':st,'region':rg,'outline':out,'borders':borders}
json.dump(d,open('dash_data.json','w'),separators=(',',':'))
import os; print(os.path.getsize('dash_data.json'),len(hx),len(out),len(borders))
tx=st['TX']['net_all'][0]; print('TX net_all',tx,'share of CONUS',tx/rg['CONUS']['net_all'][0])
print({k:st['ME'][k] for k in ('net_all','net_use','loss_dev','gain_ag','plots','end')})
