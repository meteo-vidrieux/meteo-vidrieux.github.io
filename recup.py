import urllib.request as u, gzip, json
P='latitude=45.565&longitude=4.065&timezone=UTC'
v=','.join(['precipitation']+[f'precipitation_previous_day{k}' for k in range(1,8)])
with u.urlopen(f'https://previous-runs-api.open-meteo.com/v1/forecast?{P}&start_date=2024-02-01&end_date=2026-12-26&hourly={v}',timeout=120) as r: b=r.read()
gzip.open('donnees/avance.json.gz','wb').write(b)
print({k:sum(x is not None for x in z) for k,z in json.loads(b)['hourly'].items()})
