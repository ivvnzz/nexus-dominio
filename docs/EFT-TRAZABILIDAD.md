# Matriz de cierre EFT del 13 de diciembre de 2026

| Control | Estado del corte RC2 | Respaldo y límites |
|---|---|---|
| Arquitectura | Verificada | [C4](c4/FUENTE.md) y [BPMN](bpmn/FUENTE.md). Ocho páginas y revisión XML. |
| Despliegue | Evidencia del 13-12 | [Registro](EFT-EVIDENCIAS.md). Caddy 64 MiB, proyecto equipo2, EBS 20 GiB documentado. |
| CI y tags | Verificados | Seis ejecuciones con conclusión success y cuatro commits de tag confirmados. |
| Runner y entorno | Parcial | GitHub mostró nexus-eft online y sin trabajo. La API de production devolvió una lista vacía de reglas de protección. |
| EC2 y servicios | Observación puntual | Nueve servicios en ejecución, cuatro digests coincidentes, PostgreSQL saludable, ping RabbitMQ y SageMaker InService. Sin confirmación nueva de la clase de EC2. |
| Pruebas | Cobertura ampliada | [T01 a T20](EFT-TESTING.md). Seis casos con evidencia AWS. T13 sin igualdad completa de contenidos en AWS. T19 sigue siendo local. |
| Carga mínima | Tres corridas de 184 s | [Carga autenticada en AWS](EFT-LOAD-TEST.md) desde EC2, lectura desde cliente externo y ensayo local. El P95 y el respaldo excedieron las metas del caso. |
| CloudFront | Pendiente | Restricción de LabRole documentada. Sin distribución verificada ni mediciones. |
| Higiene del código | Sin hallazgos del escáner | Gitleaks 8.30.1 con reglas predeterminadas en el árbol de cada clon y su historial de ramas disponible. Cero rutas .pem. No equivale a garantía de ausencia de secretos. |
| Aportes | Parcial | El 01-12 a las 00:00 UTC inicia la ventana de observación. Se encontraron siete PR fusionados de Gaborilincio antes de esta rama. Sin otros PR fusionados del equipo en esa ventana. |
| Devolución EP3 | Pendiente | No se localizó la devolución textual ni la pauta EFT de ITY1102. Las correspondencias del anexo D son hipótesis técnicas. |
| Versión documental | RC2 | Revisión pendiente. El paquete de auditoría contiene los PDF y originales de Fase 1 con sus hashes. |

## Alcance de la auditoría Git

El [archivo de GitHub](evidencias/cierre/github.json) identifica las revisiones anteriores a esta rama. Se revisaron 71 commits de Dominio, 34 de Gateway, 39 de IA y 29 de Front. Se clonaron ramas sin crear tags locales y se consultaron los tags remotos por separado. El alcance excluye referencias inaccesibles o eliminadas, contenido de imágenes de contenedor y sistemas de secretos. Para cada repositorio se cotejaron los PR fusionados y los autores de los commits en main desde el 1 de diciembre. Un cambio documental posterior no acredita autoría del código previo.

## Riesgos y límites

- Las rutas heredadas de predicción y el proxy de IA no comparten todos los controles de la ruta principal. No se usaron para suplir credenciales. La revisión no modifica la aplicación.
- CI y despliegue se iniciaron a las 17:34:31 UTC. Los flujos independientes no garantizan que las pruebas terminen antes del despliegue. La etiqueta de IA reutiliza una imagen estable.
- Una sola EC2 limita la disponibilidad. La proporción acumulada de respaldo de E02 incluye posibles causas de negocio y no mide indisponibilidad.
- La medición mixta desde EC2 registró un P95 de 4.036,60 ms y 23,19 % de respaldo. La lectura externa de RC1 cubre solo métricas. Quedan pendientes la revisión de la entrega y el contraste con la pauta oficial.
