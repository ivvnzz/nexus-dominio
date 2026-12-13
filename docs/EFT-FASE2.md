# EFT — Auditoría arquitectónica de Fase 2
13-12-2026 · Revisión de main `4839d539391cbc1a710b6503b80600b093810197` y los tags técnicos eft.

## Verificado
- C4 contiene las cinco páginas: contexto, contenedores, componentes IA, código, despliegue/dimensionamiento. BPMN contiene AS-IS, TO-BE vitrina y TO-BE campañas; representa dolores, respaldo, persistencia y aprobación humana. Los originales están en `docs/c4/arquitectura-c4.drawio` y `docs/bpmn/bpmn-nexus.drawio`.
- Dockerfiles del tag eft: Python 3.13-slim en Dominio e IA, Nginx 1.30.5-alpine en Gateway. `compose.yaml` y el override de despliegue fijan Caddy 64m; el job usa equipo2 y `--no-deps`. EBS de 20 GiB según EFT-VERIFICACION, no 30 GB.
- La ruta /api/metricas está en Dominio y Gateway; E02 y smoke del run 49141286372 respaldan la disponibilidad al 13-12. El modelo real no se modifica.
- El workflow `deploy-eft.yml` usa runner self-hosted, no SSH, genera override por digest, hace smoke y rollback. La ejecución de CI y deploy se verificó exitosamente; ambos workflows se disparan por tag y no existe una dependencia interworkflow explícita de CI a deploy. Debe describirse como secuencia conceptual, no gate garantizado.
- CloudFront está marcado pendiente; la versión 1.1 distingue el acceso directo de la ruta propuesta. No hay URL CloudFront operativa.


## Corrección aplicada

La [revisión C4](c4/FUENTE.md) conserva el modelo original de cinco vistas y corrige texto, costos, memoria, ruta vigente y flujos independientes. El [BPMN](bpmn/FUENTE.md) se mantiene byte a byte con la advertencia sobre la latencia histórica de EP3. Las ocho páginas forman parte del apéndice gráfico del informe del equipo.
