# Fuente editable existente
https://github.com/ivvnzz/nexus-dominio/blob/4839d539391cbc1a710b6503b80600b093810197/docs/bpmn/bpmn-nexus.drawio
La copia original vive en GitHub; no se reconstruye ni se reemplaza por una imagen.

## Verificación del 13 de diciembre

Se conserva el blob `364fc8e065bdd4a059b20877a93362b5d88b9ee1`. Draw.io Desktop 32.8.0 exportó tres páginas. En total hay 111 vértices y 59 aristas, sin identificadores repetidos por página ni referencias a padres o extremos inexistentes. El [registro](../evidencias/cierre/diagramas.json) contiene el SHA-256.

- El AS-IS registra selección manual, productos agotados, campañas genéricas y falta de trazabilidad.
- La vitrina TO-BE separa consentimiento, recomendación, respaldo, stock y registro. **La anotación «p95 198 ms» corresponde al tiempo interno de EP3**. El cliente de EP3 midió 450 ms. El umbral de 200 ms es una meta. Los resultados EFT se consultan en [la medición](../EFT-LOAD-TEST.md).
- El TO-BE de campañas contempla autorización, cola, tres intentos, degradación y revisión humana. La aprobación y el envío externo son pasos de negocio. No se demostró el envío a Mailchimp.

La revisión fue visual y estructural. La fuente es un modelo gráfico de draw.io sin semántica BPMN 2.0 ejecutable.
