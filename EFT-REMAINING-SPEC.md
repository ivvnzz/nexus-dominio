# Especificación: cierre EFT sin CloudFront

## Objetivo

Cerrar los requisitos del EFT que sí pueden resolverse dentro del Learner Lab,
sin modificar secretos, volúmenes ni la arquitectura SageMaker existente.
CloudFront queda explícitamente fuera por falta de permisos del `LabRole`.

## Capacidades y orden

1. **Métricas API**: exponer `GET /api/metricas` conservando `/api/dashboard`
   como compatibilidad; enrutarlo por gateway y consumirlo desde el front.
2. **Entrega reproducible**: permitir el tag `eft` en CI/CD, sin afirmar que el
   workflow despliega por SSH si esa capacidad no existe aún.
3. **Documentación**: copiar los `.drawio` al repositorio con compose y ajustar
   las afirmaciones verificables (Compose `equipo2`, disco, digests y métricas).
4. **Operación**: agregar límite de memoria a Caddy y probar el despliegue sin
   cambiar el nombre del proyecto Compose.

## Criterios de aceptación

- `GET /api/metricas` responde 200 por el gateway y devuelve el mismo contrato
  agregado que `/api/dashboard`.
- El front carga la vista mediante `/api/metricas`.
- Existen pruebas para dominio, gateway y front, y pasan sus suites actuales.
- Los workflows aceptan `eft`; no se publican secretos.
- `docs/c4/*.drawio` y `docs/bpmn/*.drawio` quedan rastreados en el repositorio
  de compose.
- `compose.yaml` limita Caddy a `64m` y conserva `equipo2` en el runbook.
- Ningún cambio toca `SAGEMAKER_*`, volúmenes, contraseñas o la imagen IA
  pendiente en el working tree.

## Límites

- No crear CloudFront: `LabRole` no permite `cloudfront:CreateDistribution`.
- No borrar ni restaurar cambios preexistentes.
- No crear usuarios o access keys IAM.
- No crear un workflow SSH ficticio; si no hay credenciales/host seguro en CI,
  se deja documentado como pendiente.

## Verificación

- Tests existentes de cada repositorio.
- Smoke tests locales de `/api/metricas`.
- Verificación remota del endpoint existente y del compose después de publicar.

## Pendiente fuera de alcance

- Distribución CloudFront y URL `*.cloudfront.net`.
- PDF arc42 completo, presentación y anexos que no están en esta carpeta.
