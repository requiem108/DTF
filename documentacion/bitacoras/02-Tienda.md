# 02 · Crear la tienda de ejemplo
21 de diciembre de 2026 · Terminado · Chat 02

## Encargo para copiar al abrir el chat
Lee Bitacora.md, Requerimientos.md, Arquitectura.md y esta ficha. Trabaja únicamente en DB, datos y permisos. Preparar semilla y migración repetible con las dos tiendas, vistas de lectura, diccionario y permisos separados. Usa solo la demo DTF y datos ficticios. Antes de cambiar un contrato compartido, registra la propuesta para el chat principal. Deja intactos los proyectos de referencia.

**Dependencias.** 00 y 01 terminados. Usar fontend_dtf/src/ejemplos.js como referencia de los datos de Ana.

**Primera entrega verificable.** Ana suma $17,360 y tiene tres faltantes. Leo suma $240 y no tiene faltantes. Verificar cancelación, mes vacío, aislamiento y segunda ejecución.

## Registro
- 20 de diciembre de 2026 · Alcance definido. Sin implementación ni pruebas de este segmento. La maqueta sirve de referencia visual.
- Próxima entrada · Fecha y responsable, cambio, rutas y revisión, pruebas y evidencia, bloqueo, decisión que afecta a otros chats y siguiente paso. Actualizar esta ficha y enviar resumen al principal. No anotar credenciales.

- 20 de diciembre de 2026 · [Entorno Docker listo](00-Entorno.md). El volumen dtf_pgdata ya contiene proyectos. Preparar migración para el volumen existente y semilla para instalaciones nuevas.

- 21 de diciembre de 2026 · Etapa asignada al chat 02. Comprobar instalación limpia, actualización del volumen de DTF y segunda ejecución sin duplicados. Documentar vistas ventas_pagadas y existencias para 03 y 04.

## 21 de diciembre de 2026 · Chat 02

Implementación local en DB/02-tienda.sql, DB/control02.sql, DB/catalogo.json y DB/README.md. compose.yaml monta la migración después de proyectos. Para repetir desde la raíz usar el bloque PowerShell de DB/README.md. Sin cambios al visor ni a los servicios de aplicación.

- PostgreSQL 17 temporal con volumen en memoria e inicialización limpia correcta. Migración repetida y controles correctos también en dtf_pgdata. Tres proyectos conservados con idéntica huella antes y después.
- Noviembre 2026 en America/Mexico_City. Centro con ocho productos, 156 unidades y $17,360 MXN. Café, chocolate y té requieren 8, 7 y 2. Norte con ocho productos, dos cafés por $240 MXN en total y cero faltantes. Cancelaciones excluidas, octubre separado y diciembre vacío.
- Aislamiento por identidad de conexión, acceso directo a productos denegado y sin cambio al rol vecino. Compilación web y salud API correctas. Cuatro servicios activos sin reiniciar. No se repitieron pruebas interactivas de Edge, HMR ni puntos de interrupción.
- 03 debe vincular Ana a tiendas.id 1 y Leo a 2, configurar secretos y conexiones independientes dtf_centro y dtf_norte según sesión. 04 usa solo el catálogo JSON y las vistas ventas_pagadas y existencias. El propietario dtf no devuelve filas por esas vistas. El principal coordina integración, tablero y publicación.

- 21 de diciembre de 2026 · Cierre aceptado por el principal. DB/control02.sql pasó en la base Docker de DTF. Relevo al 03 para configurar sesiones y conexiones por tienda.
