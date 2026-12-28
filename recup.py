import urllib.request as u, gzip, json, time
V=['weather_code','visibility','cloud_cover_low','cloud_cover','relative_humidity_2m','temperature_2m','dew_point_2m','wind_speed_10m','shortwave_radiation']
H={}
for a in range(2022,2027):
    url=f'https://historical-forecast-api.open-meteo.com/v1/forecast?latitude=45.534&longitude=4.297&timezone=UTC&start_date={a}-01-01&end_date={a}-12-{26 if a==2026 else 31}&hourly={",".join(V)}'
    for k in range(4):
        try:
            with u.urlopen(url,timeout=240) as r: h=json.loads(r.read())['hourly']
            break
        except Exception as e: print(a,k,e,flush=True); time.sleep(10); h=None
    if h:
        for c,x in h.items(): H.setdefault(c,[]).extend(x)
        print(a,len(h['time']),flush=True)
gzip.open('donnees/modele_boutheon.json.gz','wt').write(json.dumps({'hourly':H}))
