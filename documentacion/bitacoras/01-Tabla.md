# 01 · Probar una tabla existente
20 de diciembre de 2026 · Prueba funcional completada · Chat 01

## Encargo para copiar al abrir el chat
Lee Bitacora.md, Requerimientos.md, Arquitectura.md y esta ficha. Trabaja únicamente en fontend_dtf, solo prueba de integración. Probar TablaDinamica con datos fijos en una rama aislada. Inventariar imports, permisos SSH, CSS y llamadas de red. No modificar Facultades. Usa solo la demo DTF y datos ficticios. Antes de cambiar un contrato compartido, registra la propuesta para el chat principal. Deja intactos los proyectos de referencia.

**Dependencias.** Sin dependencias. Usar la muestra de ventas de Requerimientos.md.

**Primera entrega verificable.** Dos instancias filtran sin interferirse y compilan sin servicios externos. Registrar decisión entre submódulo fijado o visor compatible y ejemplo de JSON comprobado.

## Registro
- 20 de diciembre de 2026 · Alcance definido. Sin implementación ni pruebas de este segmento. La maqueta sirve de referencia visual.
- Próxima entrada · Fecha y responsable, cambio, rutas y revisión, pruebas y evidencia, bloqueo, decisión que afecta a otros chats y siguiente paso. Actualizar esta ficha y enviar resumen al principal. No anotar credenciales.

- 20 de diciembre de 2026 · [Entorno Docker listo](00-Entorno.md). Conservar el botón de prueba del grafo durante la integración de tablas.

## 20 de diciembre de 2026 · Chat 01 · Prueba funcional completada

**Decisión para el principal.** Usar un visor Vue de lectura con el subconjunto de JSON de Facultades. Conservar la API propia para previos privados. No incorporar los tres submódulos por ahora. DTF carece de .git, por lo que no hubo rama ni commit. Ensayo aislado por componentes y por importación diferida en desarrollo. Sin cambios de dependencias, contratos compartidos, Docker, Python, BD, VS Code ni Facultades. Sin producción.

### Compatibilidad

- Referencias de .gitmodules por SSH en GitHub. Gitlinks y HEAD locales coinciden para components b81d4c09b4c6b40a7c3bc671215c191259b60272, UCTV3_css 08184b7b419797411284fdfe54c6f0363b123720 y MODULOS_GLOBAL_UCT b1951d575e993eb4c0eac5d08ed50578cb19096c. Servicio Windows ssh-agent detenido. Lectura local disponible, permisos remotos sin comprobar. Para reconsiderar, verificar acceso en cada equipo y CI y fijar revisiones en un repositorio DTF.
- Prueba en web con el SFC original por entrada estándar y Vite en memoria, sin escribir fuentes en Facultades. Falló al resolver @/../axios-config.js. El montaje original no se completó. Además del alias @ a src se requieren Axios y configuración local, Vuex, user (token, perfil, rol), ReporteadorReactive (TablaBase, FormularioDinamicoADM), getters de tabla y formulario, acciones CargarDataTable y agregarRegistrosTabla, editor y vue3-json-editor, cabecera, cuerpo, pie, loader, botones, modales, SVG y recursos, Bootstrap y estilosUCTV3.css. El submódulo components por sí solo no aporta el store ni la configuración anfitriona.
- Referencias funcionales TB_UsuariosMontaCami y store/Facultades/TablaDemo.js. Este último permite simular el store por instancia pero no elimina los imports estáticos. ReporteadorServicios usa POST /TablasDinamicas/getDataTable con tablaBase.json_tabla y responde con data_table. Exportación opcional /Imprimibles/crear_excel. Dinamicos/TablasDinamicas.py depende de modelos.tablas, verificar_token, DB.conn y catálogo uc3g_v3 con tabla_dinamica y tabla_dinamica_modulo. No activar esas rutas ni publicar definiciones en esta demo.
- TablaBase y TablaBody usan filas con type label. Ejemplo comprobado para ventas, con registros separados y sin SQL. IDs 41 y 42 ficticios. El visor filtra una columna de texto, ordena valores locales y formatea importe en MXN. No implementa el protocolo completo de Vuex.

```json
{"id_tabla":41,"nombre_tabla":"ventas","columnas":[{"campo_nombre":"producto","titulo":"Producto","filtro":true,"control":"texto","type":"texto","ordenable":true},{"campo_nombre":"unidades","titulo":"Unidades","filtro":false,"control":"number","type":"number","ordenable":true},{"campo_nombre":"importe","titulo":"Importe (MXN)","filtro":false,"control":"number","type":"number","ordenable":true}],"filas":[{"type":"label","componente":null,"data":{}},{"type":"label","componente":null,"data":{}},{"type":"label","componente":null,"data":{}}],"data":[],"where":[]}
```

### Archivos y reproducción

En fontend_dtf/src se modificó App.vue y se agregaron EnsayoTablas.vue (montaje al visitar y conservación por ID), TablaLectura.vue (estado de cada instancia) y ejemplos.js (muestra de Ana). Única ficha modificada en documentación, bitacoras/01-Tabla.md.

1. Abrir http://127.0.0.1:5173 en desarrollo. Node verificó 8 productos de ventas por 156 unidades y $17,360 MXN, con faltantes 8, 7 y 2. Son valores fijos, sin consulta a tienda.
2. Edge sin interfaz verificó Ventas → ordenar Importe ascendente → 2 por página → Siguiente → Cacao. Por reponer → tres filas → buscar te verde → una fila. Volver a Ventas mantiene Cacao en página 2. Buscar cafe muestra solo Café de altura por $4,800. Volver a inventario conserva te verde. Buscar xxx muestra vacío. Limpiar devuelve tres filas y Ventas conserva cafe. Sin errores JS ni peticiones externas. Solo /api/proyectos y /api/agentes/prueba como llamadas API.
3. Pasaron npm run build en web y compilación Vite explícita de EnsayoTablas.vue en memoria (el build normal excluye el ensayo). Edge recibió evento HMR de EnsayoTablas.vue. Los cuatro servicios siguen activos, salud ok, proyectos conectados y Probar LangGraph devolvió «LangGraph recibió “Hola desde DTF”». Puertos locales 5678 y 5679 publicados. No se repitieron F5, breakpoints ni recarga Python de 00.

**Relevo.** Principal y chats 06/07 deben acordar metadatos, campos y formatos, paginación y filtros en servidor, acceso por propietario y hora de consulta. Chat 02 puede iniciar según su ficha con la migración y semilla de ambas tiendas. El principal actualiza el tablero.
 
## 21 de diciembre de 2026 · Estilo Insight
App.vue, EnsayoTablas.vue y TablaLectura.vue adoptan cabecera de Ensamble Digital, selector lateral adaptable, SVG propios y total global independiente del filtro. Proyectos queda plegado. En desarrollo las tablas aparecen antes de Probar LangGraph. Docker con debug activo, cuatro servicios saludables, build correcto. Edge comprobó selección, filtro conservado, ancho móvil de 360 px sin desbordamiento de página y respuesta de LangGraph.

## 21 de diciembre de 2026 · Carpeta y filtros por columna
EnsayoTablas.vue agrupa las dos tablas en Reporte AAAA-MM-DD (fecha local de primera apertura de la muestra), permite plegar y renombrar con el lápiz. Persistencia solo local de una carpeta ficticia. TablaLectura.vue y ejemplos.js sustituyen el filtro único por filtros combinados bajo cada encabezado, texto parcial y números exactos. Actualizados mockups/index.html, pantallas.html y 05/06.png. Edge verificó renombrado tras recargar, plegado, filtros combinados e independientes, limpieza, ancho móvil de 360 px y LangGraph.
Propuesta para principal y 04/06/07: una carpeta por plan aprobado con ID estable, nombre editable independiente de la fecha y títulos por intención. Falta acordar almacenamiento por usuario, vigencia frente a los previos de 24 horas y filtros en servidor.


## Decisión confirmada · Vigencia y nombre del reporte
- 06 · Cada previo aprobado conserva la vigencia de 24 horas prevista para la demostración.
- 07 · Una carpeta por solicitud aprobada, con nombre inicial Reporte AAAA-MM-DD según la fecha de creación. El nombre editado se guarda solo en el navegador. Al vencer los previos, la carpeta deja de mostrarse.
- Siguiente actividad · 02, tienda de ejemplo. El chat principal coordina la semilla, las vistas y los permisos. Los segmentos 06 y 07 incorporarán la vigencia y la presentación de las carpetas.
