# Carga del 13 de diciembre de 2026

Las dos carpetas contienen registros de solicitudes y resúmenes reales. El perfil de lectura midió el origen HTTPS. El perfil mixto midió Dominio e IA en loopback. El único perfil con inferencias fue el local.

Ejecutar `python verificar.py` desde esta carpeta para cotejar duración, recuentos, percentiles y persistencia sin emitir tráfico. Cada CSV usa `inicio_s` desde el inicio del reloj monotónico y `utc` al finalizar cada solicitud. `fallback` vacío significa que el indicador no aplica.

El protocolo original `medir.py` requiere autenticación y se conserva sin ejecutar. `medir_perfiles.py` deriva de ese archivo. Exige elegir un perfil, rechaza redirecciones, mide 184 segundos y guarda resultados en el directorio de ejecución. La modalidad `origen-mixto` queda sin ejecutar y requiere una clave ya autorizada y un usuario de prueba consentido. La modalidad `local` utiliza exclusivamente 127.0.0.1 y credenciales de prueba efímeras. Véase [el informe](../../EFT-LOAD-TEST.md).
