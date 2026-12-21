# DTF · Consultas de tienda por chat
Corte del 20 de diciembre de 2026 · Propuesta para revisión · Sin conexión a producción

**Meta de la exhibición.** Una persona entra con su cuenta, conversa en español, revisa una muestra y obtiene un informe HTML con tantas tablas como preguntas distintas haya aprobado. Debe poder explicar de dónde sale cada cifra.

## Guion y criterios de aceptación

| Paso | Lo que verá la persona | Cómo comprobarlo |
|---|---|---|
| R1 · Entrar | Cuenta individual, tienda y botón Abrir chat | Ana y Leo inician y cierran sesión por separado. Al cambiar de cuenta desaparece la información anterior. |
| R2 · Conversar | «¿Qué se vendió más?» → «¿Por importe o por unidades y en qué periodo?» | La respuesta conserva el contexto. Si faltan datos, aún no se consulta la tienda. |
| R3 · Acordar el alcance | «Por importe en noviembre de 2026 y también quiero saber qué reponer». Aviso de dos consultas con su propósito | El plan estructurado existe antes del SQL. Se informa antes de tomar muestras. Una sola petición de ventas genera una sola tabla. |
| R4 · Comprobar | Progreso por consulta y hasta cinco filas reales de la demo por muestra | El modelo contrasta intención, descripción, columnas y valores. Si falla una, se explica cuál y se permite ajustar. |
| R5 · Revisar | Resumen HTML con título, periodo, valores, unidad, criterio y justificación por tabla | Pregunta «¿Es lo que necesitas?». Ajustar vuelve al chat con contexto. Cancelar cierra sin tablas. Recargar conserva la espera. |
| R6 · Confirmar | Crear tablas guarda un previo privado por consulta | Repetir la confirmación devuelve los mismos identificadores. Una versión vieja o ajena no crea nada. No se publica en el catálogo general. |
| R7 · Consultar | Una pestaña por previo con título, datos, filtros, orden y paginación independientes | Al regresar a una pestaña conserva su estado. Con ocho productos la tabla puede mostrar los ocho aunque la muestra solo tenía cinco. |
| R8 · Exhibir | Interfaz neutra, sin logos, nombres, rutas internas ni errores técnicos | Arranque limpio en otra máquina, recorrido completo con dos cuentas y reinicio durante la revisión. Sin acceso a infraestructura institucional. |

**Supuestos editables.** Dos cuentas precargadas con tiendas distintas. Importes en MXN. Noviembre fijo para repetir la demo. Hasta tres consultas por solicitud en el primer ensayo, ofrecer dividir si hay más. Cinco filas por muestra, diez por página. Previos durante 24 horas, con aviso al expirar y limpieza de estados asociados. Una confirmación cubre el conjunto. Sin registro público, publicación definitiva, edición de datos, exportaciones ni Kubernetes en el primer corte.

## Datos de prueba

PostgreSQL exclusivo de DTF. Semilla reproducible con dos tiendas, ocho productos por tienda, ventas pagadas, canceladas y de otro mes. Inventario actual independiente del periodo de ventas. Usar precios históricos del detalle, conteos enteros y dinero decimal. Ejemplo de Ana para noviembre, una venta pagada con estos renglones y una cancelada que se excluye.

| Producto | Unidades × precio | Importe | Existencia / mínimo |
|---|---|---:|---|
| Café de altura | 40 × 120 | 4800 | 4 / 12 |
| Miel de azahar | 24 × 150 | 3600 | 15 / 10 |
| Chocolate 70 % | 32 × 90 | 2880 | 3 / 10 |
| Té verde | 18 × 110 | 1980 | 6 / 8 |
| Granola | 15 × 100 | 1500 | 10 / 10 |
| Cacao | 12 × 100 | 1200 | 18 / 8 |
| Canela | 10 × 80 | 800 | 9 / 5 |
| Vainilla | 5 × 120 | 600 | 7 / 4 |

Control manual de Ana → $17,360, 156 unidades y tres productos bajo mínimo. Faltan 8, 7 y 2 unidades respectivamente. El producto en el mínimo queda fuera. Para Leo usar otra semilla, por ejemplo solo 2 cafés a $120 y ningún faltante. Probar también un mes vacío. No inferir compras ni ventas futuras.

## Casos que deben detener el flujo

- Datos vacíos → mostrar cero coincidencias y ofrecer ampliar el periodo, sin inventar filas.
- Petición fuera del catálogo, modificación o acceso a otra tienda → explicar el alcance y no ejecutar.
- Error de modelo, límite de tiempo o muestra incoherente → un reintento acotado, después corrección guiada. Ningún previo parcial.
- Sesión vencida → volver al acceso. Solo la misma cuenta podrá retomar un hilo vigente. Probar acceso cruzado por URL, folio, pestaña y reanudación.
- Sin proveedor de IA disponible → identificar el modo de ensayo con ejemplos fijos. La aceptación de la demo funcional exige al menos una prueba con modelo real.

## Decisiones antes del ensayo
Elegir proveedor y presupuesto de IA, confirmar si cada asistente recibe cuenta propia precargada y definir el equipo anfitrión y si la exhibición necesita acceso desde fuera de la red local. La maqueta usa perfiles simulados y ejemplos cerrados.
