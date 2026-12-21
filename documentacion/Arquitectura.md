# DTF · Decisiones técnicas propuestas
20 de diciembre de 2026 · Diseño previo al desarrollo

## Qué aprovechar

| Referencia inspeccionada | Hallazgo y decisión |
|---|---|
| C:\xampp\htdocs\DTF | Conservar fontend_dtf (así se llama), MODULOS/app, DB y compose.yaml. Hay Vue 3 + Vite, FastAPI + psycopg, /api/salud, /api/proyectos y una semilla de proyectos. No hay tienda ni acceso implementados. |
| C:\xampp\htdocs\UCTV3_Facultades\.gitmodules | components, UCTV3_css y MODULOS_GLOBAL_UCT usan Git por SSH. Evaluar permisos y dependencias en una rama aislada. DTF no tiene .git local en el corte. No copiar ni publicar repositorios privados. |
| frontend_facultades/src/components/TablaDinamica/TablaDinamica.vue | Importa Vuex, TablaBase, formularios, iconos, modales, axios-config y acciones reporteador/CargarDataTable. DTF solo declara Vue como dependencia de ejecución. |
| MODULOS_GLOBAL_UCT/Dinamicos/TablasDinamicas.py | El endpoint es compartido. Lo que se guarda por tabla es consulta y JSON. crearRegistroTabla inserta definición y asociación al módulo. getDataTable busca por id_tabla. Depende de conexión, middleware y esquema propios. |
| D:\UCT_PROYECTOS\Agentes | Adoptar la división router y schemas de MODULOS/EJECUCIONES y el patrón services/orquestacion/agentes/reporte_accidentes con estado, nodos, rutas y graph. Su ejemplo usa InMemorySaver, insuficiente para retomar tras reiniciar. |

**Prueba de reutilización.** Con una respuesta fija, montar solo lectura, un filtro y dos instancias independientes. Revisar red, recursos, permisos y compilación limpia. Si funciona sin traer la aplicación anfitriona, fijar revisión de componentes y estilos y encapsularlos en Vue. Si exige stores completos o servicios institucionales, construir un visor Vue pequeño compatible con el subconjunto JSON. Mantener backend local en ambos casos. No tocar módulos compartidos. Revisar identidad visual desde el primer ensayo y pulirla al final.

## Límites del proyecto

- fontend_dtf → acceso, chat, resumen seguro y pestañas. Solo conoce la API.
- MODULOS/app → autentica, controla acceso por tienda y propietario, conserva hilos, ejecuta consultas autorizadas y guarda previos.
- MODULOS_LANGCHAIN/ → servicio independiente de FastAPI. La API principal resuelve la identidad, autoriza el acceso y consulta PostgreSQL. El agente trabaja con el catálogo permitido y las muestras que la API le envía.
- DB → tiendas, usuarios (tienda, correo único, hash), productos (tienda, nombre, stock, mínimo), ventas (tienda, fecha, estado), detalle (venta, producto, cantidad, precio). Impedir referencias entre tiendas. Vistas permitidas ventas_pagadas y existencias con diccionario de columnas, unidades, relaciones y granularidad. El modelo solo ve ese catálogo y muestras ficticias acotadas.

## Recorrido de una ejecución

1. La API obtiene identidad desde sesión, asigna hilo y versión y guarda mensaje. LangChain genera [salida estructurada](https://docs.langchain.com/oss/python/langchain/structured-output) validada. Si falta información, preguntar y retomar. El número se deriva de consultas.length. Ejemplo de plan lógico previo al SQL.

```json
{
  "version": 1,
  "pregunta_pendiente": null,
  "consultas": [
    {"clave":"ventas","titulo":"Ventas por producto","necesidad":"Identificar mayor ingreso","descripcion":"Sumar ventas pagadas por producto","fuente":"ventas_pagadas","desde":"2026-11-01","hasta_exclusivo":"2026-12-01","orden":"importe_desc","justificacion":"El precio cobrado conserva el ingreso histórico"},
    {"clave":"stock","titulo":"Por reponer","necesidad":"Detectar faltantes actuales","descripcion":"Existencia menor al mínimo","fuente":"existencias","orden":"faltante_desc","justificacion":"La diferencia indica cuánto falta para alcanzar el mínimo"}
  ]
}
```

2. Publicar estado y propósitos al chat antes de ejecutar. Para la demo, compilar cada intención admitida con plantillas auditadas y parámetros enlazados. Ventas agrupa por producto y suma cantidad × precio, stock calcula mínimo menos existencia. Desempate por ID estable. El servidor fija tienda, rangos, filtros, operadores y columnas permitidas. Rechazar campos desconocidos. Sin SQL libre del cliente ni del modelo.
3. Rol separado de lectura solo sobre vistas de tienda con aislamiento de filas efectivo y probado, transacción de lectura, tiempo máximo propuesto de 3 s y límite exterior de cinco. Identidad de tienda de sesión por transacción. Nunca usar el propietario del contenedor para las muestras. Comprobar tipos, alias, orden y reglas de negocio. El segundo paso de modelo compara necesidad, descripción y muestra como datos y devuelve conforme, motivo y ajuste. Una muestra no acredita exhaustividad. Probar totales contra semilla.
4. Renderizar resumen HTML en Vue con interpolación escapada, sin inyectar HTML del modelo. Mostrar valores, alcance y justificación. Guardar estado en PostgreSQL con checkpoint por hilo. Aislar la [pausa de LangGraph](https://docs.langchain.com/oss/python/langgraph/interrupts) en un nodo sin escrituras. Reanudar con Command(resume=...) y el mismo thread_id tras comprobar propietario, estado, vigencia y versión.
5. Ajustar invalida versión y vuelve a planificar. Cancelar termina sin previos. Aprobar guarda todo en una transacción posterior, con unicidad por propietario, hilo, versión y clave. Doble clic devuelve lo ya creado. Separar rol de escritura de metadatos. Conservar fecha, estado y motivo de error sin contraseñas ni muestras en logs.
6. Devolver lista ordenada de identificadores y títulos. Un componente por ID cargado bajo demanda con estado propio. Reejecutar la definición validada con paginación y conteo del mismo filtro, sin el límite de muestra. Marcar cuándo se consultaron datos que pueden cambiar.

## Contrato mínimo propuesto

| Operación | Entrada y salida |
|---|---|
| POST /api/acceso/login · GET /api/acceso/sesion · POST /api/acceso/logout | Acceso y cierre con cookie HttpOnly, caducidad y control CSRF. Las operaciones POST exigen Origin permitido y X-DTF-CSRF: 1. |
| POST /api/hilos · POST /api/hilos/{id}/mensajes | Texto → 202 con hilo y versión. Proceso en segundo plano. |
| GET /api/hilos/{id} | Consultar progreso por sondeo hasta aclaración, revisión, listo, cancelación o error. Devuelve plan público, muestras o pestañas según estado. |
| POST /api/hilos/{id}/decision | Versión, acción aprobar/ajustar/cancelar y comentario opcional → estado o pestañas. Versión obsoleta 409. |
| GET /api/previos/{id} · POST /api/previos/{id}/datos | Metadatos públicos y página de registros con total. Sesión ausente 401, recurso ajeno 404. |

**Persistencia.** Hilo con propietario, tienda, versión, estado y vencimiento. Mensajes por hilo. Checkpoints privados. tabla_dinamica_previa con id_tabla, hilo, propietario, tienda, versión, clave, posición, nombre_tabla, descripción, consulta parametrizada, parámetros internos, json, estado y vencimiento. Ninguna inserción en tabla_dinamica ni tabla_dinamica_modulo en la demo. Una publicación futura requeriría ambas y control de permisos.

Ejemplo parcial de respuesta pública de una pestaña. Validar nombres de controles con TablaBase en la prueba de integración. filas son definiciones de celdas. Los registros viajan aparte. Alias únicos y en el mismo orden. data y where nunca autorizan cambiar de tienda.

```json
{"id_tabla":41,"nombre_tabla":"ventas","columnas":[{"titulo":"Producto","campo_nombre":"producto","filtro":true,"ordenable":true},{"titulo":"Importe","campo_nombre":"importe","filtro":false,"ordenable":true}],"filas":[{"control":"texto","type":"text"},{"control":"numero","type":"number"}],"data":[],"where":[]}
```

## Operación gradual

1. Desarrollo recomendado con Compose actual y recarga local desde el editor. Tras implementar, usar docker compose up --build -d y comprobar docker compose ps, http://127.0.0.1:5173 y /api/salud por proxy. docker compose down conserva volumen. DB/init.sql solo inicializa volúmenes nuevos. Usar migraciones para los existentes.
2. Solo como alternativa futura para ejecutar fuera de Docker se podría añadir compose.local.yaml fuera del arranque normal, publicar solo db en 127.0.0.1:55432, iniciar db con ambos archivos y ajustar conexión para DB_PORT (hoy no se lee), DB_HOST, DB_NAME, DB_USER y DB_PASSWORD. API local en 8000, DTF_API_TARGET apuntando a ella y Vite en 5173. No duplicar servicios en los mismos puertos.
3. Exhibición con compose.exhibicion.yaml autónomo, proyecto y volumen distintos, imágenes versionadas, Vue compilado servido por proxy, API sin recarga, PostgreSQL interno, semilla y migraciones, secretos externos y comprobaciones de salud. Sin montajes de código ni claves SSH. Solo el proxy expuesto, TLS si hay red externa. Ensayar arranque limpio, caída de IA y recuperación del hilo. Para reiniciar la muestra usar un volumen nuevo sin borrar el anterior.
4. Kubernetes queda para un entorno que lo requiera. Reutilizar imágenes, Deployments web y API, Service interno, Ingress, Secrets, Job de migración y PostgreSQL con almacenamiento persistente. Evitar varias réplicas del trabajador hasta tener cola y coordinación.

## Modelo de datos y servicios
Ver [diagramas y flujo](Sistema.html). La propuesta detallada normaliza el propietario, hilo, tienda y versión del previo por plan_id → planes → hilos. La unicidad por plan y clave sustituye la clave redundante descrita arriba. Usar cuatro servicios desde el inicio. Ver [entorno de desarrollo](bitacoras/00-Entorno.md).

## Servicio de agentes · Estructura para 04

Referencia de lectura en D:/UCT_PROYECTOS/Agentes/Infografias_Agentes_UCT.html. Implementación propia en MODULOS_LANGCHAIN.

- main.py registra routers. MODULOS/salud.py conserva GET /salud.
- MODULOS/CONSULTAS/router.py expone GET /prueba y ejecuta el grafo. schemas.py define el contrato HTTP.
- services/orquestacion/agentes/consultas/ contiene estado.py (datos entre pasos), nodos.py (operaciones) y graph.py (conexiones y compilación). El grafo de diagnóstico usa START → responder → END.
- En 04 incorporar schemas.py de dominio para el plan estructurado y rutas.py para decidir entre aclaración y plan. Integrar LangChain en el nodo que invoque el modelo. En la revisión posterior, aislar interrupt en su propio nodo con estado persistente. Mantener los contratos HTTP fuera de la lógica del grafo.

## Proveedor para 04

El nodo de planificación usará el Runnable de LangChain `modelo` de `services.proveedor`. Qwen HARD respondió al saludo real. El servidor elige el modelo por ruta y queda por confirmar la versión 3.5. OpenAI Responses usa `gpt-6-luna` con clave oficial local. Se comprobó el selector con respuestas simuladas. Consultar README.md para cambiar DTF_LLM_PROVIDER y recrear agentes. Mantener el diagnóstico /prueba independiente del consumo de IA. El chat 04 debe validar el JSON del plan y resolver aclaraciones.
