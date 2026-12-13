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
| T08 | Predicción válida | POST /api/predict autenticado en AWS, k=4 | HTTP 200, ID, versión y cuatro recomendaciones | 200 en 4.395,69 ms con respaldo-dominio al superar la espera de IA. En local respondió el modelo. La carga AWS aportó 53 respuestas de modelo | AWS, CI y local | A08, D, L |
| T09 | Entrada inválida | POST /api/predict autenticado con {} | HTTP 422 | 422 en AWS y en local | AWS, CI y local | A09, D, L |
| T10 | Clave ausente e inválida | POST /api/predict sin clave y GET /api/campanas/0 con valor inválido | HTTP 401 | 401 en ambos controles del origen | CI y origen | D, P |
| T11 | Rate limiting | Cuatro POST al control de campañas sin clave en origen y cuota local con clave | HTTP 429, Retry-After 60 | Origen 401, 401, 401, 429. Local 202, 202, 202, 429. Ambos devuelven Retry-After 60 | CI, origen y local | D, P, L |
| T12 | Fallback SageMaker | CI con error remoto simulado y observación T08 | Origen de respaldo y motivo | CI verificó fallo remoto simulado. En AWS el Dominio agotó la espera a IA. No se atribuye el evento a una caída de SageMaker | CI y observación AWS | I, D, A08 |
| T13 | Persistencia | GET por ID y SQL en AWS. Contraste íntegro en local | HTTP 200 y predicción persistida | En AWS, GET 200, fila e ID correctos y campos presentes. La igualdad completa de entrada, resultado y versión se comprobó solo en local | AWS parcial, CI y local | A13, D, L |
| T14 | Excluir compras previas | Historial de compras frente a cuatro productos | Sin SKU ya comprado | AWS sin coincidencias en 4 productos de respaldo. Local sin coincidencias en 4 del modelo | AWS, CI y local | A14, I, L |
| T15 | Consentimiento | CI POST /predicciones usuario excluido | fallback sin invocar IA | fallback con motivo historial; llamadas IA = 0 | CI aprobado | D: test_exclusion_de_perfilamiento_no_llama_a_la_ia |
| T16 | Stock | Disponibilidad SQL y caso de CI sin stock | Productos activos con stock | 4/4 disponibles en AWS con respaldo y 4/4 en local con modelo. CI excluyó el SKU agotado | AWS, CI y local | A16, D, L |
| T17 | LLM sin PII | CI contexto de Worker con HTTP simulado | Solo datos comerciales | Payload categoría y marca; valores sensibles de prueba ausentes | CI aprobado | D: test_contexto_llm_solo_contiene_datos_comerciales |
| T18 | Estado de campañas | AWS GET de campaña existente. En local, POST y dos GET | Estado consultable | AWS 200, estado listo, texto presente, un intento. Sin nueva campaña en AWS. Local 202, dos GET 200 y transición a degradado con cola simulada | AWS lectura y local | A18, L, E02 |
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


- A08, A09, A13, A14, A16 y A18 identifican los JSON del equipo en la carpeta testing del ZIP de AWS. El [registro de auditoría](EFT-EVIDENCIAS.md) documenta una discrepancia de identificación. Se conservan los originales en el paquete del equipo.

## Criterio de cierre

El inventario histórico de CI contiene 96 casos con recuento y los scripts Gateway. Las repeticiones del PR no incrementan esa cifra. Se obtuvo evidencia autenticada para los seis controles anteriores. T08 valida una respuesta útil con respaldo. T13 confirma la presencia de campos en AWS sin probar igualdad completa de su contenido. T18 corresponde a una campaña ya existente. T19 continúa siendo local con proveedor simulado y T20 sigue pendiente. La [prueba mixta](EFT-LOAD-TEST.md) superó 180 s y dejó las metas de latencia y respaldo sin cumplir.
