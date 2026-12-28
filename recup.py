import urllib.request as u, json, gzip, io, csv, os, time
os.makedirs('donnees',exist_ok=True); log=[]
def get(url,n=3):
    for k in range(n):
        try:
            with u.urlopen(u.Request(url,headers={'User-Agent':'meteo-vidrieux etude'}),timeout=120) as r: return r.read()
        except Exception as e:
            d=getattr(e,'read',lambda:b'')()[:300]; err=f'{e} {d}'; time.sleep(5)
    log.append(f'ECHEC {url[:200]} : {err}'); return None
P='latitude=45.565&longitude=4.065&timezone=UTC'
def om(nom,url):
    b=get(url)
    if b:
        gzip.open(f'donnees/{nom}.json.gz','wb').write(b); j=json.loads(b); h=j['hourly']
        log.append(f"{nom} {len(h['time'])} h, alt {j.get('elevation')}, non vides "+str({k:sum(x is not None for x in v) for k,v in h.items() if k!='time'}))
om('archive',f'https://archive-api.open-meteo.com/v1/archive?{P}&start_date=2015-01-01&end_date=2026-12-20&hourly=pressure_msl,precipitation,temperature_2m,relative_humidity_2m,wind_direction_10m,wind_speed_10m')
om('prevu',f'https://historical-forecast-api.open-meteo.com/v1/forecast?{P}&start_date=2022-01-01&end_date=2026-12-26&hourly=precipitation_probability,precipitation')
om('veille',f'https://previous-runs-api.open-meteo.com/v1/forecast?{P}&start_date=2024-02-01&end_date=2026-12-26&hourly=precipitation_probability,precipitation,precipitation_probability_previous_day1,precipitation_previous_day1')
b=get('https://www.data.gouv.fr/api/1/datasets/donnees-climatologiques-de-base-horaires/')
if b:
    R=[(r['title'],r['url']) for r in json.loads(b)['resources']]
    R=[r for r in R if '_42_' in r[0] or '_42_' in r[1]]; log.append('MF '+str(R))
    K=['NUM_POSTE','NOM_USUEL','LAT','LON','ALTI','AAAAMMJJHH','RR1','PMER','PSTAT','T','U','DD','FF']
    out=gzip.open('donnees/mf42.csv.gz','wt',newline=''); w=csv.writer(out); w.writerow(K); n=0
    for t,url in R:
        if 'csv' not in url: continue
        d=get(url)
        if not d: continue
        try: tx=gzip.decompress(d).decode('utf8','replace')
        except Exception: tx=d.decode('utf8','replace')
        for r in csv.DictReader(io.StringIO(tx),delimiter=';'):
            r={k.strip():(v or '').strip() for k,v in r.items() if k}
            if r['AAAAMMJJHH']>='2015' and (r.get('RR1') or r.get('PMER')): w.writerow([r.get(k,'') for k in K]); n+=1
    out.close(); log.append(f'MF lignes {n}, {os.path.getsize("donnees/mf42.csv.gz")} octets')
open('donnees/log.txt','w').write('\n'.join(log)); print('\n'.join(log))
