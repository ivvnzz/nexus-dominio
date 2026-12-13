#!/usr/bin/env python3
"""Carga moderada EFT; no imprime secretos ni cuerpos de respuesta."""
import os, time, json, csv, math, urllib.request, urllib.error, threading, pathlib, datetime, socket
BASE="https://52-1-100-14.sslip.io"
import argparse
parser=argparse.ArgumentParser(description="Carga moderada EFT. Sin redirecciones ni cuerpos guardados.")
parser.add_argument('--perfil',choices=['origen-lectura','local','origen-mixto'],required=True)
perfil=parser.parse_args().perfil
local=perfil=='local'
mixto=perfil!='origen-lectura'
if local: BASE='http://127.0.0.1:18765'
class Directo(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs): return None
opener=urllib.request.build_opener(Directo)
KEY=os.environ.get("CAMPANAS_API_KEY")
USER=os.environ.get("EFT_TEST_USER_ID")
if mixto and (not KEY or not USER):
    raise SystemExit("Falta configuración autorizada de prueba; no se ejecutó ninguna petición.")
DURATION=184
records=[]
lock=threading.Lock()
start=time.monotonic()
started=datetime.datetime.now(datetime.timezone.utc).isoformat()
def loop(path, interval, predict=False):
    due=start
    while due < start+DURATION:
        now=time.monotonic()
        if now>=start+DURATION: break
        if due>now: time.sleep(due-now)
        if time.monotonic()>=start+DURATION: break
        headers={"Accept":"application/json"}
        data=None
        if predict:
            headers.update({"Content-Type":"application/json","X-API-Key":KEY})
            data=json.dumps({"usuario_id":USER,"k":4}).encode()
        t=time.monotonic(); status=None; fallback=None; valid=None; error=None
        try:
            req=urllib.request.Request(BASE+(path[4:] if local else path),data=data,headers=headers,method="POST" if predict else "GET")
            with opener.open(req,timeout=12) as response:
                status=response.status
                body=json.loads(response.read())
                if predict:
                    fallback=body.get("origen")=="fallback" if body.get("origen") in ("fallback","modelo") else None
                    valid=fallback is not None and bool(body.get("version_modelo")) and isinstance(body.get("recomendaciones"),list) and len(body["recomendaciones"])==4 and bool(body.get("id"))
                else: valid=isinstance(body,dict) and all(isinstance(body.get(k),int) for k in ("predicciones_total","predicciones_modelo","predicciones_fallback","campanas_total"))
        except urllib.error.HTTPError as e: status=e.code
        except (urllib.error.URLError, TimeoutError, socket.timeout, OSError): error="transporte"
        except (ValueError, TypeError, AttributeError): error="respuesta_no_valida"
        with lock:
            records.append({"inicio_s":round(t-start,4),"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"endpoint":path[4:] if local else path,"status":status,"ms":round((time.monotonic()-t)*1000,2),"fallback":fallback,"schema_ok":valid,"error":error})
        # No recuperar tiempo perdido con una ráfaga.
        due=max(due+interval,time.monotonic())
threads=[threading.Thread(target=loop,args=("/api/predict",2.5,True)),threading.Thread(target=loop,args=("/api/metricas",2.0,False))]
if not mixto: threads=threads[1:]
for thread in threads: thread.start()
for thread in threads: thread.join()
remaining=start+DURATION-time.monotonic()
if remaining>0: time.sleep(remaining)
def pct(a,p): return sorted(a)[max(0,math.ceil(len(a)*p)-1)] if a else None
def summary(rows):
    lat=[r["ms"] for r in rows if r["status"] is not None]
    ok=sum(r["status"] is not None and 200<=r["status"]<300 and r["schema_ok"] is True for r in rows)
    return {"requests":len(rows),"ok":ok,"errors":len(rows)-ok,"429":sum(r["status"]==429 for r in rows),"fallback":sum(r["fallback"] is True for r in rows),"transport_errors":sum(r["error"]=="transporte" for r in rows),"p50_ms":pct(lat,.5),"p95_ms":pct(lat,.95),"p99_ms":pct(lat,.99)}
out=pathlib.Path.cwd()/perfil
out.mkdir(exist_ok=True)
stamp=started.replace(":","-")
with (out/f"requests-{stamp}.csv").open("w",newline="",encoding="utf-8") as f:
    fields=["inicio_s","utc","endpoint","status","ms","fallback","schema_ok","error"]; w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(records)
result={"perfil":perfil,"end_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"start_utc":started,"base_url":BASE,"planned_duration_s":DURATION,"elapsed_s":round(time.monotonic()-start,2),"overall":summary(records),"endpoints":{p:summary([r for r in records if r["endpoint"]==p]) for p in sorted({r["endpoint"] for r in records})}}
(out/f"summary-{stamp}.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))
