# Deploy EFT seguro

El despliegue se ejecuta desde un runner self-hosted de GitHub instalado en la
EC2. No se usa SSH desde runners públicos ni se almacenan claves privadas en
GitHub.

## Runner requerido

Registrar un runner del repositorio con estas etiquetas:

```text
self-hosted, linux, x64, nexus-eft
```

Debe ejecutarse como `ubuntu`, tener Docker y pertenecer al grupo `docker`. El
runner debe aceptar únicamente trabajos del repositorio y el workflow de tag
`eft`; nunca workflows de pull requests.

## Flujo

```text
tag eft → test/build/publicación GHCR → runner en EC2 → pull → override por digest
→ compose up --no-deps → health + metricas + IA → rollback si falla
```

El job conserva `equipo2` y no ejecuta `down -v`. PostgreSQL, RabbitMQ,
SageMaker y los volúmenes no se recrean.

El environment `production` debe configurarse con aprobación requerida antes de
permitir el primer deploy automático.
