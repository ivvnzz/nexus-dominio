# EFT · Carga moderada del 13 de diciembre de 2026

Dos mediciones de 184 s verifican aspectos distintos del sistema. La primera prueba la lectura pública desde el equipo cliente. La segunda prueba el recorrido de la predicción en un entorno aislado. La predicción autenticada en AWS sigue sin medirse.

| Entorno y ruta | Válidas / total | Errores | P50 ms | P95 ms | P99 ms | 429 | Respaldo |
|---|---:|---:|---:|---:|---:|---:|---:|
| HTTPS GET /api/metricas | 92/92 | 0 | 440,84 | 536,89 | 610,22 | 0 | No aplica |
| Local POST /predict | 74/74 | 0 | 257,29 | 279,85 | 331,60 | 0 | 0/74 |
| Local GET /metricas | 92/92 | 0 | 16,76 | 27,02 | 31,65 | 0 | No aplica |

## Origen HTTPS

Entre 19:35:05 y 19:38:09 UTC, el cliente consultó https://52-1-100-14.sslip.io/api/metricas cada 2 s. Las 92 respuestas fueron HTTP 200 con campos agregados válidos. El tiempo incluye el trayecto de red y la negociación HTTPS de cada solicitud. No hubo errores de transporte. No se envió ninguna petición de inferencia durante este perfil. El cero de fallback del contador genérico para GET carece de denominador de predicciones.

## Carga mixta local

Entre 19:37:04 y 19:40:08 UTC se emitió un POST cada 2,5 s y un GET cada 2 s, sin recuperar retrasos con ráfagas. Cada POST usa cabecera X-API-Key efímera, k=4 y el mismo usuario del conjunto de prueba con compras, consentimiento y aceptación de marketing. El cliente exige ID, versión, origen válido y cuatro recomendaciones. PostgreSQL 16.16 registró 74 filas nuevas, todas de modelo, con cuatro productos y una versión. Las dos transacciones funcionales previas quedan fuera del conteo. Se calentó el modelo antes de la carga.

Dominio e IA se ejecutaron en dos procesos Uvicorn de Windows, Python 3.13.7, una réplica local, sin Gateway ni TLS. Los metadatos y el modelo proceden del [artefacto de CI de IA](https://github.com/Gaborilincio/modelo-nexus/actions/runs/49064181505) `16655118280`, con SHA-256 `d89927fa4b6a1ffb1a0c06b4e15d29171aa97ce0aef904542e785dd23b026c39`. El modelo Boosting local no utiliza el endpoint de SageMaker. La carga se solapó parcialmente con la prueba remota de lectura desde el mismo cliente.

## Interpretación

El P95 local de predicción superó en 79,85 ms la referencia de 200 ms. Esta comparación describe el entorno local. El P95 de métricas en AWS mide otra operación. Ninguna serie permite decidir la latencia del modelo remoto, la capacidad máxima, los arranques en frío ni el SLA mensual. La tasa de respaldo de 118/488 de E02 es histórica y queda separada de las 74 predicciones locales. CloudFront sigue pendiente.

Los percentiles se calcularon por rango más próximo sobre latencias de respuestas HTTP completas, por ruta, incluidos errores HTTP si los hubiera. El reloj monotónico midió la emisión y la espera hasta completar la ventana. Los tiempos de inicio de primera y última solicitud distan más de 180 s en ambos perfiles. [CSV, JSON, protocolos y verificador sin red](evidencias/load-test/).
