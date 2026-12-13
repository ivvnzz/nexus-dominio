# Verificación EFT

## Estado comprobado

- El despliegue usa `docker compose -p equipo2` y no debe cambiarse el nombre:
  otro proyecto puede crear una red y volúmenes distintos.
- Las imágenes de la entrega se fijan por digest en `compose.yaml`.
- La instancia comprobada tiene 20 GiB gp3; el diagrama debe tratar los 30 GB
  como una configuración pendiente, no como un hecho desplegado.
- Las métricas públicas se exponen por `GET /api/metricas`. Se conserva
  `GET /api/dashboard` por compatibilidad.
- El front consulta `/api/metricas` para la vista de métricas.
- Caddy tiene límite de memoria de `64m`.
- La verificación live usa temporalmente `/home/ubuntu/nexus-dominio/compose.eft-local.yaml`
  con imágenes locales; el `compose.yaml` versionado conserva los digests de GHCR
  hasta que los PR y el tag `eft` sean promovidos.

## CloudFront

CloudFront no está incluido en esta entrega porque el `LabRole` del Learner Lab
rechaza `cloudfront:CreateDistribution`, `cloudfront:ListDistributions` y las
operaciones relacionadas. El origen existente continúa siendo:

```text
https://52-1-100-14.sslip.io
```

La URL `*.cloudfront.net` y las pruebas desde esa URL quedan pendientes de una
cuenta o rol autorizado por el curso.

## No afirmar sin nueva evidencia

- Una distribución CloudFront creada.
- Un deploy automático por SSH desde GitHub Actions.
- Métricas históricas fijas: cambian con cada petición y deben fecharse en las
  capturas del informe.
