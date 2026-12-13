# Evidencias EFT — Fase 1 (13-12-2026)
Capturas originales recibidas el 13-12-2026; no se repitieron las pruebas. Salvo E06, no hay hora individual visible. Se conservan los bytes originales. Las capturas JSON no muestran el código HTTP ni la URL en la barra de navegación.

| ID | Archivo | Resultado visible | SHA-256 |
|---|---|---|---|
| E01 | `01-health.png` | Health agregado: status ok; bd, ia, sagemaker, rabbitmq y worker ok; llm delegado_al_worker. | `2301cc68273441c24ba1796fb3a4b231c4aec4ccd48f3afe81db228aace48a5c` |
| E02 | `02-metricas.png` | 488 predicciones: 370 modelo, 118 fallback (24,18 %); 14 campañas: 11 listas, 3 degradadas. | `ea6bd3a92712b7f5a10abd1d329c268d946888f69f3557b18ee48d151af0ceba` |
| E03 | `03-ia-health.png` | estado ok; Boosting; origen_puntajes sagemaker:nexus-reco; 2.000 usuarios con historial; 597 SKU recomendables; 50 SKU fallback. | `1de7fa4f5255d9ef4bff69ba724a6bfbe5682e11b66569130d3cbe7befcd0aca` |
| E04 | `04-front-metricas.webp` | Frontend cargado; indicadores aún en revisión y métricas cargando. No demuestra recomendaciones ni tablero poblado. | `7b9ba64b389d0f660ae787aab7c6884797752aee4897d76bdabc299410bb7c0c` |
| E05 | `05-pipeline-eft.webp` | Run #42 de IA: reetiquetado eft exitoso, 25 s; pruebas y publicación se omitieron en este run de tag. | `dc4b262c06d3aafea73450d8646bc3204f458a65cbe6dabae82f5efa1fb174d8` |
| E06 | `06-runner-y-sagemaker.webp` | Runner nexus-eft active/running y conectado; job Succeeded a las 17:52:34 UTC; SageMaker InService. Captura del 13-12-2026. | `c276bc0c9f7244f702bd4a3794c30017e12683b85c00c81b5b7b843ae41bd1bd` |

## Registros de GitHub consultados el 13-12-2026
- CI Dominio/carga: https://github.com/ivvnzz/nexus-dominio/actions/runs/49141286361
- CI Gateway: https://github.com/ivvnzz/Api-GateWay-/actions/runs/49063843416
- CI IA (pruebas): https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064181505
- CI IA (tag): https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064409469
- CI Front: https://github.com/JaimeBarrales/frontnexusJ/actions/runs/49063847809
- Deploy y smoke tests: https://github.com/ivvnzz/nexus-dominio/actions/runs/49141286372

## Digests observados en los logs de deploy
- Gateway: `sha256:e685ddea9babfae00eab6968e1831739cbace6b2f0c9704dc289dfc1171c4279`
- Front: `sha256:5e87f7ed1ef812fcc43d578b9536970f33809defe0155e62b61d86249e501e4c`
- Dominio y Worker: `sha256:d1841890cce38adee4a98f1f798616b890574086fb3d4112572d76389bafe1af`
- IA: `sha256:b0b277df392b7e5acba265e30a61d00f0a34e99cef480ab9a0c068f5a9555510`

Los cuatro digests del despliegue coinciden con la observación de los contenedores enviada por el equipo. La imagen de carga no fue descargada por ese job.

## Comprobaciones del cierre

Se verificaron los seis SHA-256 sobre los originales del ZIP, sin repetir Fase 1. Los originales se conservan en la copia privada de auditoría del equipo. Este repositorio público incluye los hashes y los resultados agregados. Las capturas no se publican.

| Registro | Alcance |
|---|---|
| [GitHub](evidencias/cierre/github.json) | Ramas, tags resueltos a commits, PR, runs, reglas de producción, estado del runner y recuentos del escaneo |
| [Diagramas](evidencias/cierre/diagramas.json) | SHA-256, vértices y aristas por vista |
| [Origen HTTPS](evidencias/cierre/publico.json) | Seis controles negativos. Se guarda el hash del cuerpo sin incluir su contenido |
| [Entorno aislado](evidencias/cierre/pruebas-locales.json) | Validación, persistencia, stock, historial, campañas y continuidad del recomendador |
| [Carga](evidencias/load-test/) | Tres ventanas de 184 s, CSV y JSON por perfil, conciliación SQL local y verificador |


## Evidencias AWS incorporadas en RC2

El equipo aportó un ZIP con 24 archivos y su manifiesto. Coinciden las 24 huellas. Se publican los [registros de rendimiento sin cuerpos ni identificadores de clientes](evidencias/load-test/origen-mixto/). El paquete del equipo conserva los controles funcionales y los registros de infraestructura originales.

- **Carga mixta, 20:41:36 a 20:44:40 UTC.** El resumen y las 161 filas del CSV concuerdan. Las 69 predicciones incluyen 53 resultados del modelo y 16 de respaldo.
- **Infraestructura, 20:45:41 UTC.** Nueve contenedores en ejecución. Siete informaron estado healthy. Worker y Caddy figuraban en ejecución sin valor de salud. El cargador había terminado con código cero. PostgreSQL aparecía saludable, RabbitMQ respondió al ping y el runner estaba activo. SageMaker informó InService. El sistema de archivos raíz marcó 19G, con 3,8G disponibles y 80 % de uso. El tipo de instancia quedó vacío en la consulta. El tamaño del volumen y la clase de EC2 se mantienen como antecedentes documentales. Este corte carece de serie de recursos antes y durante la carga.
- **Control posterior, 20:46:27 UTC.** Los JSON de T08, T13, T14 y T16 coinciden en la misma predicción. El resumen narrativo cita un identificador diferente. Se adoptó la referencia de los cuatro JSON, que además comparten fecha en T08 y T13. El registro posterior a la carga precede a esta petición. No se sumó el control al CSV.
- **Campaña.** T18 acredita el estado de una campaña previa con texto y un intento. No se generó una campaña nueva. Los controles no prueban envío de correos ni aprobación externa.

La captura E06 sigue representando su instante original. La evidencia adicional es textual y estructurada. Ninguna de las dos acredita disponibilidad continua.
