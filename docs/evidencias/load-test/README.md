# Registros de carga EFT del 13 de diciembre de 2026

El [informe de resultados](../../EFT-LOAD-TEST.md) distingue los tres perfiles de 184 s. Cada carpeta conserva el CSV de solicitudes y el JSON de resumen.

- `origen-mixto` contiene las peticiones HTTPS autenticadas de predicción y las lecturas de métricas que el equipo lanzó desde EC2.
- `origen-lectura` contiene la primera medición de métricas desde un cliente externo.
- `local` corresponde a Dominio e IA en loopback e incluye la conciliación SQL del entorno aislado.

Ejecutar `python verificar.py` sin optimizaciones desde esta carpeta para validar las huellas de la nueva serie y recalcular las estadísticas sin emitir tráfico. El campo `inicio_s` usa el tiempo monotónico desde el inicio y `utc` registra la finalización. Un campo `fallback` vacío significa que no aplica. La conciliación SQL de las 74 filas solo cubre el ensayo local.

El protocolo inicial `medir.py` se conserva como antecedente. Las corridas usan el formato de `medir_perfiles.py`. Este último emite tráfico según el perfil seleccionado y requiere autorización y credencial para inferencia remota. No hace falta ejecutarlo para auditar los datos.
