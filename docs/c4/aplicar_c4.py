#!/usr/bin/env python3
"""Corrección documental conservadora del C4 exacto auditado. No modifica Git ni AWS."""
import sys, pathlib, hashlib, xml.etree.ElementTree as ET
if len(sys.argv)!=3: raise SystemExit('Uso: aplicar_c4.py origen.drawio salida.drawio (archivos distintos)')
src,dst=map(pathlib.Path,sys.argv[1:]);
if src.resolve()==dst.resolve():raise SystemExit('No sobrescribir el original.')
raw=src.read_bytes(); blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()
if blob!='858458de4075f287d9c1d146c2079335eb5b4e59':raise SystemExit('El original no coincide con el blob auditado; revisar manualmente la revisión de origen.')
s=raw.decode('utf-8'); cp='€\u0081‚ƒ„…†‡ˆ‰Š‹Œ\u008dŽ\u008f\u0090‘’“”•–—˜™š›œ\u009džŸ'
def byte(ch):
    n=ord(ch)
    return n if n<=255 else (128+cp.index(ch) if ch in cp else -1)
fixed=[];i=0;count=0
while i<len(s):
    b=byte(s[i]);n=2 if 194<=b<=223 else 3 if 224<=b<=239 else 4 if 240<=b<=244 else 0
    v=[byte(ch) for ch in s[i:i+n]] if n and i+n<=len(s) else []
    if v and all(128<=x<=191 for x in v[1:]):
        try:
            fixed.append(bytes(v).decode('utf-8'));i+=n;count+=1;continue
        except (UnicodeDecodeError,ValueError):pass
    fixed.append(s[i]);i+=1
s=''.join(fixed)
replacements=[('= 1.888 MB, más caddy (≈ 20 MB medidos) ≈ 1,9 GB.','= 1.888 MiB; más límite Caddy 64 MiB = 1.952 MiB. Consumo de Caddy ≈ 20 MB (medición anterior).'),('EC2 + IP + EBS 36,42 · SageMaker serverless 16,84 · CloudFront 2,35 · ECR + S3 + CloudWatch 0,75 · Training Job 0,01 · LLM 1,68  =  ≈ USD 58,05/mes (≈ $55.150 con dólar a $950).','Proyección sin CloudFront: USD 55,70/mes. Objetivo con CloudFront pendiente: + USD 2,35 = USD 58,05/mes. No es gasto real.'),('build → test → deploy en runner self-hosted de la EC2; imágenes fijadas por digest','CI y publicación GHCR; deploy por tag en runner self-hosted de la EC2; imágenes por digest. Workflows separados.')]
for old,new in replacements:
    if s.count(old)!=1:raise SystemExit(f'No coincide texto esperado: {old[:70]}')
    s=s.replace(old,new)
root=ET.fromstring(s);assert len(root.findall('diagram'))==5
if dst.exists():raise SystemExit('La salida ya existe; no se sobrescribe.')
dst.write_bytes(s.encode('utf-8'));print(f'Fuente corregida: {count} secuencias; 5 páginas; validar visualmente antes de integrar.')
