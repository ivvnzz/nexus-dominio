# EFT · Pruebas de carga del 13 de diciembre de 2026

## Prueba mixta en AWS

Desde la propia EC2, el equipo envió solicitudes al origen HTTPS público https://52-1-100-14.sslip.io entre las 20:41:36 y las 20:44:40 UTC. La ventana duró 184,002 s y superó el mínimo de tres minutos. Se completaron 161 solicitudes válidas con HTTP 200 a un ritmo conjunto de 0,875 solicitudes por segundo. Hubo cero respuestas 429, errores de transporte o fallos de esquema. CloudFront sigue pendiente.

| Operación | Válidas | Solicitudes/s | Mín. ms | Media ms | P50 ms | P95 ms | P99 ms | Máx. ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| POST /api/predict | 69/69 | 0,375 | 115,84 | 808,52 | 142,96 | 4.036,60 | 4.269,03 | 4.269,03 |
| GET /api/metricas | 92/92 | 0,500 | 10,50 | 21,93 | 11,89 | 75,90 | 208,92 | 208,92 |

El protocolo prevé una secuencia POST autenticada cada 2,5 s con k=4 y una secuencia GET cada 2 s. Cada secuencia espera su respuesta antes de continuar. Si una predicción tarda más de 2,5 s, desplaza el siguiente inicio. Los primeros y últimos inicios distan 183,179 s en POST y 181,995 s en GET. El generador compartió la instancia con el sistema. Los resultados describen este recorrido por HTTPS y esta carga moderada. No miden la latencia de un cliente externo ni la capacidad máxima.

### Rendimiento según el origen de la recomendación

| Respuesta de predicción | Cantidad | Proporción | P50 ms | P95 ms | Menos de 200 ms |
|---|---:|---:|---:|---:|---:|
| Modelo | 53 | 76,81 % | 136,96 | 294,71 | 44 |
| Respaldo | 16 | 23,19 % | 3.366,17 | 4.269,03 | 2 |
| Todas | 69 | 100 % | 142,96 | 4.036,60 | 46 |

El servicio respondió en todas las solicitudes. El P95 de predicción excedió la meta de 200 ms y el 23,19 % de respaldo superó el objetivo de menos del 10 %. Incluso el P95 de las 53 respuestas del modelo excedió la referencia. Estas latencias incluyen el recorrido de la petición y no aíslan el tiempo de inferencia.

Las primeras 14 solicitudes de predicción usaron respaldo. La primera que obtuvo resultado del modelo comenzó a los 48,18 s. Las siete solicitudes de al menos cuatro segundos tuvieron respaldo, pero otras nueve respuestas de respaldo tardaron menos. El CSV no contiene el motivo por petición. Los arranques en frío y las causas de la degradación quedan sin determinar. T08 documenta un tiempo de espera agotado en una petición posterior, fuera de esta muestra.

La captura E02 anterior a las pruebas mostraba un acumulado de 118 respaldos en 488 predicciones. El dato no forma parte de la tasa de la corrida. El recuento posterior de 558 en PostgreSQL carece de detalle individual para atribuir las 69 filas a la carga. T13 confirma la persistencia de un caso funcional posterior.

## Controles de referencia conservados de RC1

| Entorno y ruta | Válidas / total | Errores | P50 ms | P95 ms | P99 ms | 429 | Respaldo |
|---|---:|---:|---:|---:|---:|---:|---:|
| HTTPS GET /api/metricas | 92/92 | 0 | 440,84 | 536,89 | 610,22 | 0 | No aplica |
| Local POST /predict | 74/74 | 0 | 257,29 | 279,85 | 331,60 | 0 | 0/74 |
| Local GET /metricas | 92/92 | 0 | 16,76 | 27,02 | 31,65 | 0 | No aplica |

### Lectura HTTPS desde el cliente externo

Entre 19:35:05 y 19:38:09 UTC, el cliente consultó https://52-1-100-14.sslip.io/api/metricas cada 2 s. Las 92 respuestas fueron HTTP 200 con campos agregados válidos. El tiempo incluye el trayecto de red y la negociación HTTPS de cada solicitud. No hubo errores de transporte. No se envió ninguna petición de inferencia durante este perfil. El cero de fallback del contador genérico para GET carece de denominador de predicciones.

### Carga mixta local

Entre 19:37:04 y 19:40:08 UTC se emitió un POST cada 2,5 s y un GET cada 2 s, sin recuperar retrasos con ráfagas. Cada POST usa cabecera X-API-Key efímera, k=4 y el mismo usuario del conjunto de prueba con compras, consentimiento y aceptación de marketing. El cliente exige ID, versión, origen válido y cuatro recomendaciones. PostgreSQL 16.16 registró 74 filas nuevas, todas de modelo, con cuatro productos y una versión. Las dos transacciones funcionales previas quedan fuera del conteo. Se calentó el modelo antes de la carga.

Dominio e IA se ejecutaron en dos procesos Uvicorn de Windows, Python 3.13.7, una réplica local, sin Gateway ni TLS. Los metadatos y el modelo proceden del [artefacto de CI de IA](https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064181505) `16655118280`, con SHA-256 `d89927fa4b6a1ffb1a0c06b4e15d29171aa97ce0aef904542e785dd23b026c39`. El modelo Boosting local no utiliza el endpoint de SageMaker. La carga se solapó parcialmente con la prueba remota de lectura desde el mismo cliente.

## Reproducción sin tráfico

El P95 es el valor en la posición ⌈0,95 × n⌉ de la serie ordenada por latencia. Se incluyen todas las respuestas HTTP completas de cada ruta. En las 69 predicciones corresponde a la posición 66. Se aplicó el mismo método a P50 y P99. El [verificador](evidencias/load-test/verificar.py) coteja los tres perfiles. Los [archivos originales de carga mixta](evidencias/load-test/origen-mixto/) coinciden con los SHA-256 del equipo. La prueba remota no demuestra un SLA mensual.
