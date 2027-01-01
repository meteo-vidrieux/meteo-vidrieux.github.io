import urllib.request as u, json, gzip, io, csv, time
log=[]
def get(url,n=4):
    for k in range(n):
        try:
            with u.urlopen(u.Request(url,headers={'User-Agent':'meteo-vidrieux etude'}),timeout=200) as r: return r.read()
        except Exception as e:
            d=getattr(e,'read',lambda:b'')()[:300]; err=f'{e} {d}'; time.sleep(12)
    log.append(f'ECHEC {url[:260]} : {err}'); return None
S={};O=[];vu=set()
L=[r['url'] for r in json.loads(get('https://www.data.gouv.fr/api/1/datasets/donnees-climatologiques-de-base-horaires/'))['resources'] if '_42_' in r['title'] or '_42_' in r['url']]
L=[x for x in L if 'csv' in x and any(y in x for y in('202',))];log.append('fichiers '+str(L))
for f in L:
    d=get(f)
    if not d: continue
    for r in csv.DictReader(io.StringIO(gzip.decompress(d).decode('utf8','replace')),delimiter=';'):
        r={k.strip():(v or '').strip() for k,v in r.items() if k}
        if r['AAAAMMJJHH']>='20240201' and (r.get('FXI') or r.get('FXI3S')):
            k=r['NUM_POSTE']
            if (k,r['AAAAMMJJHH']) in vu: continue
            vu.add((k,r['AAAAMMJJHH']));S.setdefault(k,[r['NOM_USUEL'],r['LAT'],r['LON'],r['ALTI'],0]);S[k][4]+=1
            O.append([k,r['AAAAMMJJHH'],r.get('FXI',''),r.get('FXI3S',''),r.get('FF',''),r.get('DD','')])
with gzip.open('donnees/rafales.csv.gz','wt',newline='') as f:
    w=csv.writer(f);w.writerow('poste h fxi fxi3s ff dd'.split());w.writerows(O)
log.append('stations '+json.dumps(S))
M=['best_match','icon_d2','icon_seamless','meteofrance_seamless','meteofrance_arome_france','meteofrance_arpege_europe','ecmwf_ifs025','knmi_seamless','ukmo_seamless','gfs_seamless']
P={k:v for k,v in S.items() if v[4]>12000};P['vidrieux']=['station',45.565,4.065,486,0]
R={}
for k,v in P.items():
    for a,b in(('2024-02-01','2024-12-31'),('2025-01-01','2025-12-31'),('2026-01-01','2026-12-31')):
        d=get(f'https://historical-forecast-api.open-meteo.com/v1/forecast?latitude={v[1]}&longitude={v[2]}&elevation={v[3]}&timezone=UTC&start_date={a}&end_date={b}&hourly=wind_gusts_10m&models={",".join(M)}')
        if d:
            h=json.loads(d)['hourly']
            for c,x in h.items(): R.setdefault(k,{}).setdefault(c.replace('wind_gusts_10m_',''),[]).extend(x)
        time.sleep(4)
    log.append(k+' '+str({c:sum(i is not None for i in x) for c,x in R.get(k,{}).items()}))
gzip.open('donnees/rafales_modeles.json.gz','wt').write(json.dumps(R))
open('donnees/log_vent.txt','w').write('\n'.join(log));print('\n'.join(log))
