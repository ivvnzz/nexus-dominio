# EFT — Registro de versión técnica y congelación
**Corte documental RC2 para auditoría. Aprobación definitiva pendiente.** Consulta de GitHub: 13-12-2026. Tags existentes, no modificados.

| Repositorio | Tag | SHA Git |
|---|---|---|
| ivvnzz/nexus-dominio | eft | `e3493a0b67612b7b79c72dd750e719b9af5418e2` |
| ivvnzz/Api-GateWay- | eft | `f3ab1ca608993a9159e866689f15fd8a3bd31487` |
| Gaborilincio/modelo-nexus | eft | `bed4706741450c7c7eb000fcf65fabba5bf8706d` |
| JaimeBarrales/frontnexusJ | eft | `b7d9b36fa7988daae2c9f4aa59e281f1f509b294` |

Dominio: main observado `4839d539391cbc1a710b6503b80600b093810197`, un commit documental por delante de eft (C4 y EFT-VERIFICACION). No mover tags.

Los digests observados y el manifiesto de la primera fase están en [EFT-EVIDENCIAS](EFT-EVIDENCIAS.md). El corte no modifica el despliegue. [Trazabilidad](EFT-TRAZABILIDAD.md) separa lo verificado de lo pendiente.

La rama documental docs/eft-cierre-20261213 parte de la base indicada arriba. El flujo de CI de un PR construye sin publicar imágenes. Una fusión en main activaría la publicación y podría mover latest. La entrega conserva main y todos los tags sin cambios.


## Actualización desde RC1

El commit 8ab146d conserva el primer corte. RC2 incorpora la carga autenticada desde EC2, seis verificaciones funcionales y el estado posterior de los servicios. Los registros de la primera fase y las dos corridas previas se conservan. Las metas de P95 inferior a 200 ms y de respaldo inferior al 10 % no se alcanzaron. La revisión académica, la devolución EP3 y CloudFront siguen pendientes.
