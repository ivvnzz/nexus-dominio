# EFT — Informe de testing (Fase 3)
**Fecha de auditoría:** 13-12-2026 (UTC). **Versión técnica:** tags `eft` de los cuatro repositorios. **Origen live:** https://52-1-100-14.sslip.io.
Estados: CI aprobado = prueba automatizada con fixtures en el runner; evidencia live = captura y smoke test del despliegue; parcial = falta evidencia del escenario completo. No se repitió Fase 1. Las pruebas internas no equivalen a una prueba autenticada live.

| ID | Prueba | Request / contexto | Esperado | Obtenido (incluye HTTP si registrado) | Estado | Evidencia |
|---|---|---|---|---|---|---|
| T01 | Dominio + cargador | CI, PostgreSQL de servicio; IA simulada | 29 pytest + 6 unittest | 29 + 6 aprobadas; 2 warnings en pytest | CI aprobado | D |
| T02 | Gateway | CI con servicios stub: smoke.ps1, balanceo.ps1 | Ruteo, errores, reparto, caída y recuperación | Ambos scripts y nginx -t exitosos; con una réplica estable, 60 peticiones 200; con ambas detenidas, 502 estable | CI aprobado | G |
| T03 | Front | CI node --test | Pruebas de lógica y smoke de imagen | 30/30; 0 fallos; job imagen aprobado | CI aprobado | F |
| T04 | IA | CI pytest, notebooks y prueba de imagen | Pruebas de modelo, API y datos | 31 aprobadas, 1 warning. Tag #42 solo reetiqueta | CI aprobado | I / E05 |
| T05 | Health general | GET https://52-1-100-14.sslip.io/api/health | 2xx, status ok | JSON status ok; bd/ia/sagemaker/rabbitmq/worker ok; smoke exitoso. Código exacto no visible | Evidencia live | E01 / DEP |
| T06 | Health IA | GET https://52-1-100-14.sslip.io/api/ia/health | 2xx, estado ok | JSON estado ok; origen sagemaker:nexus-reco; código exacto no visible | Evidencia live | E03 / DEP |
| T07 | Métricas | GET https://52-1-100-14.sslip.io/api/metricas | 2xx + agregados | 488/370/118; 24,18 %; 14/11/3. Código exacto no visible | Evidencia live | E02 / DEP |
| T08 | Predicción válida | POST /predict con clave efímera y k=4 en loopback | HTTP 200, versión, lista | 200, ID 1, cuatro SKU, Boosting-corte-2026-08-01, origen modelo | CI y local | D, L |
| T09 | Entrada inválida | POST /predict {} con clave efímera | HTTP 422 | 422 en local. Falta repetir con credencial del origen | CI y local | D, L |
| T10 | Clave ausente e inválida | POST /api/predict sin clave y GET /api/campanas/0 con valor inválido | HTTP 401 | 401 en ambos controles del origen | CI y origen | D, P |
| T11 | Rate limiting | Cuatro POST al control de campañas sin clave en origen y cuota local con clave | HTTP 429, Retry-After 60 | Origen 401, 401, 401, 429. Local 202, 202, 202, 429. Ambos devuelven Retry-After 60 | CI, origen y local | D, P, L |
| T12 | Fallback SageMaker | CI IA POST /predict con fallo remoto simulado | origen fallback y motivo | origen fallback; puntajes nulos. Dominio con IA caída también pasa. Live forzado no realizado | CI aprobado | I: test_fallo_remoto_llega_al_plan_b; D |
| T13 | Persistencia | POST /predict, GET /predicciones/1 y SELECT en PostgreSQL local | HTTP 200 y registro consistente | 200 en POST y GET. ID 1, entrada, recomendaciones y versión idénticas en BD | CI y local | D, L |
| T14 | Excluir compras previas | POST /predict local con k=4 y consulta SQL del historial completo | Sin SKU previamente comprados | 0 de 4 SKU coinciden con las 3 compras distintas. CI de IA también cubre k=8 | CI y local | I, L |
| T15 | Consentimiento | CI POST /predicciones usuario excluido | fallback sin invocar IA | fallback con motivo historial; llamadas IA = 0 | CI aprobado | D: test_exclusion_de_perfilamiento_no_llama_a_la_ia |
| T16 | Stock | Fixture CI sin stock y validación SQL local | Excluir SKU sin stock | CI excluyó el SKU y renumeró puestos. Los 4 productos locales estaban activos y con stock | CI y local | D, L |
| T17 | LLM sin PII | CI contexto de Worker con HTTP simulado | Solo datos comerciales | Payload categoría y marca; valores sensibles de prueba ausentes | CI aprobado | D: test_contexto_llm_solo_contiene_datos_comerciales |
| T18 | Estado de campañas | POST /campanas/{usuario} y GET /campanas/1 antes y después del Worker local | 202, estado inicial y final consultables | 202 y dos GET 200. ID 1 pasó de pendiente a degradado. Cola simulada. E02 solo acredita totales en AWS | Local y E02 | L, E02 |
| T19 | LLM falla y recomendación sigue | Worker local, HTTP 429 simulado de NVIDIA y POST /predict posterior | 3 intentos; degradación y continuidad en una sola prueba | Tres intentos, texto de respaldo persistido y siguiente predicción 200 de modelo con cuatro productos | Local integrado | D, L |
| T20 | CloudFront | No ejecutado | Pruebas desde distribución | Bloqueado por permisos LabRole | Pendiente | Declaración de infraestructura |

## Fuentes de ejecución
- D: https://github.com/ivvnzz/nexus-dominio/actions/runs/49141286361
- G: https://github.com/ivvnzz/Api-GateWay-/actions/runs/49063843416
- I: https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064181505
- F: https://github.com/JaimeBarrales/frontnexusJ/actions/runs/49063847809
- DEP: https://github.com/ivvnzz/nexus-dominio/actions/runs/49141286372
- Tag IA: https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064409469
- E01–E06: originales adjuntos y manifiesto EFT-EVIDENCIAS.md.

- P indica [controles del origen](evidencias/cierre/publico.json). El 429 corresponde al límite de acceso a campañas. Las peticiones no crearon campañas ni solicitaron textos reales.
- L indica [pruebas locales](evidencias/cierre/pruebas-locales.json). Se usaron Dominio y Worker reales, PostgreSQL 16.16 y el recomendador del artefacto de CI con puntuación local. En T18 y T19 se sustituyeron el transporte de cola por una lista en memoria y el proveedor NVIDIA por HTTP 429. La prueba de continuidad fue secuencial. No se indujeron caídas.
- Los seis originales E01–E06 están en el paquete de auditoría del equipo. El repositorio incluye su manifiesto.

## Criterio de cierre

Los 96 casos contabilizados en los trabajos previos y los scripts Gateway se mantienen como antecedente de CI. Las comprobaciones de esta sesión amplían la evidencia y no se suman a esa cifra. T08, T09, T13, T14 y T18 siguen sin evidencia autenticada en AWS. T12 se conserva simulado. T19 verifica la continuidad local y T20 queda bloqueado. Véase [carga](EFT-LOAD-TEST.md).
