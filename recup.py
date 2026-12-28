import urllib.request as u, gzip, io, csv
B='https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/HOR/H_42_'
K=['NUM_POSTE','AAAAMMJJHH','VV','QVV','T','TD','U','UN','UX','FF','DD','N','NBAS','GLO','RR1','WW','W1','INS','TSV','PMER']
out=gzip.open('donnees/brouillard.csv.gz','wt',newline='');w=csv.writer(out);w.writerow(K);n=0;v=0
for f in('2010-2019','previous-2020-2024','latest-2025-2026'):
    with u.urlopen(B+f+'.csv.gz',timeout=180) as r: tx=gzip.decompress(r.read()).decode('utf8','replace')
    R=csv.DictReader(io.StringIO(tx),delimiter=';')
    for r in R:
        r={k.strip():(x or '').strip() for k,x in r.items() if k}
        if r['NUM_POSTE'] in('42005001','42253001','42253002') and r['AAAAMMJJHH']>='2012': w.writerow([r.get(k,'') for k in K]);n+=1;v+=bool(r.get('VV'))
    print(f,n,v)
out.close()
P='latitude=45.565&longitude=4.065&timezone=UTC'
for nom,url in(('modele_brouillard',f'https://historical-forecast-api.open-meteo.com/v1/forecast?{P}&start_date=2022-01-01&end_date=2026-12-26&hourly=weather_code,visibility,cloud_cover_low,relative_humidity_2m,temperature_2m,dew_point_2m,wind_speed_10m,shortwave_radiation'),
 ('modele_boutheon','https://historical-forecast-api.open-meteo.com/v1/forecast?latitude=45.534&longitude=4.297&timezone=UTC&start_date=2022-01-01&end_date=2026-12-26&hourly=weather_code,visibility,cloud_cover_low,relative_humidity_2m,temperature_2m,dew_point_2m,wind_speed_10m,shortwave_radiation')):
    try: gzip.open(f'donnees/{nom}.json.gz','wb').write(u.urlopen(url,timeout=120).read())
    except Exception as e: print(nom,e,getattr(e,'read',lambda:b'')()[:300])
