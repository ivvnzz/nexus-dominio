"""Valida los CSV del corte EFT sin acceso a red. Ejecutar con Python 3."""
from pathlib import Path
from datetime import datetime
import csv,json,math
root=Path(__file__).resolve().parent
for perfil in ('origen-lectura','local'):
    [csv_file]=list((root/perfil).glob('requests-*.csv'))
    [json_file]=list((root/perfil).glob('summary-*.json'))
    with csv_file.open(encoding='utf8',newline='') as f: rows=list(csv.DictReader(f))
    data=json.loads(json_file.read_text('utf8'))
    elapsed=(datetime.fromisoformat(data['end_utc'])-datetime.fromisoformat(data['start_utc'])).total_seconds()
    assert abs(elapsed-data['elapsed_s'])<.1 and elapsed>=180
    assert max(float(r['inicio_s']) for r in rows)-min(float(r['inicio_s']) for r in rows)>=180
    assert set(r['endpoint'] for r in rows)==set(data['endpoints'])
    assert all(0<=float(r['inicio_s'])<=elapsed and float(r['ms'])>0 for r in rows)
    for ep,s in [('*',data['overall']),*data['endpoints'].items()]:
        x=[r for r in rows if ep=='*' or r['endpoint']==ep]
        ms=sorted(float(r['ms']) for r in x if r['status'])
        assert len(x)==s['requests'] and len(x)==s['ok']+s['errors']
        assert sum(r['status']=='200' and r['schema_ok']=='True' for r in x)==s['ok']
        assert sum(r['error']=='transporte' for r in x)==s['transport_errors']
        assert sum(r['status']=='429' for r in x)==s['429']
        assert sum(r['fallback']=='True' for r in x)==s['fallback']
        assert all(r['fallback']=='' for r in x if r['endpoint'].endswith('metricas'))
        assert all(ms[math.ceil(len(ms)*p/100)-1]==s['p%d_ms'%p] for p in [50,95,99])
        print(perfil,ep,len(x),'OK')
    if perfil=='local':
        pg=json.loads((root/perfil/'postgresql.json').read_text('utf8'))
        assert pg['filas']==pg['cuatro_productos']==pg['modelo']==data['endpoints']['/predict']['ok']
        assert pg['fallback']==data['endpoints']['/predict']['fallback']==0
