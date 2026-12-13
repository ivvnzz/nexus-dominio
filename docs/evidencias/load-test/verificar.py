"""Valida los CSV del corte EFT sin acceso a red. Ejecutar con Python 3."""
from pathlib import Path
from datetime import datetime
import csv,json,math
root=Path(__file__).resolve().parent
for perfil in ('origen-lectura','local','origen-mixto'):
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
    if perfil=='origen-mixto':
        import hashlib
        assert data['perfil']==perfil and data['planned_duration_s']==184
        assert data['base_url']=='https://52-1-100-14.sslip.io'
        assert hashlib.sha256(csv_file.read_bytes()).hexdigest()=='0c8972d7ff603091c3330cadb76bba0933b2bc1930930ae68d86acf4522453b0'
        assert hashlib.sha256(json_file.read_bytes()).hexdigest()=='44b2182fe9bcc1ebfa59475a68feeff64ccf5a2d53196361a66b1df667d3e442'
        assert len(rows)==161 and all(r['status']=='200' and not r['error'] and r['schema_ok']=='True' for r in rows)
        pred=sorted((r for r in rows if r['endpoint']=='/api/predict'),key=lambda r:float(r['inicio_s']))
        assert len(pred)==69 and sum(r['fallback']=='False' for r in pred)==53
        assert sum(r['fallback']=='True' for r in pred)==16
        assert all(r['fallback']=='True' for r in pred[:14]) and pred[14]['fallback']=='False'
        assert sum(float(r['ms'])>=4000 for r in pred)==7
        assert sum(float(r['ms'])<200 for r in pred)==46
        for flag,n,p95 in [('True',16,4269.03),('False',53,294.71)]:
            series=sorted(float(r['ms']) for r in pred if r['fallback']==flag)
            assert len(series)==n and series[math.ceil(.95*n)-1]==p95
        for ep in data['endpoints']:
            times=[float(r['inicio_s']) for r in rows if r['endpoint']==ep]
            assert max(times)-min(times)>=180
        print('Modelo 53, respaldo 16. Sin conciliación SQL de la serie remota.')
    if perfil=='local':
        pg=json.loads((root/perfil/'postgresql.json').read_text('utf8'))
        assert pg['filas']==pg['cuatro_productos']==pg['modelo']==data['endpoints']['/predict']['ok']
        assert pg['fallback']==data['endpoints']['/predict']['fallback']==0
