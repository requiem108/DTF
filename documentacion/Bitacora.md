# DTF · Bitácora principal
21 de diciembre de 2026 · 03 terminado. Sigue 04.

**Abrir primero [Plan.html](Plan.html)** desde una carpeta local o sincronizada. Los archivos Markdown se pueden leer en el editor. Para presentar solo el diseño abrir [Maqueta.html](Maqueta.html) en el navegador. Todo el ejemplo funciona sin internet.

## Estado vigente · 21 de diciembre de 2026
01 aceptado. El visor Vue usa un subconjunto del JSON de Facultades y datos ficticios. Se verificaron la compilación y los filtros independientes de Ventas y Por reponer en Edge. Cuatro servicios activos. Para 06 y 07 usar previos de 24 horas y una carpeta por solicitud aprobada con nombre inicial Reporte AAAA-MM-DD y edición local. Ocultarla al caducar.
02 terminado. PostgreSQL pasó el control de tiendas, importes y permisos en el volumen local. El visor de 01 utilizó ejemplos fijos hasta integrar el acceso.
03 aceptado. El visor obtiene las ventas y existencias de PostgreSQL por sesión. El principal verificó la compilación, dos sesiones simultáneas en Edge, la recarga, totales por tienda, el saludo del agente y el rechazo del acceso anónimo y tras salir. [Registrar la validación personal](Validacion03.html).
04 es el siguiente segmento. Usar el catálogo de DB/catalogo.json para planificar consultas y el contexto autenticado de la API. Proveedor definido en el servicio de agentes.

## Entorno · 20 de diciembre de 2026
[00 · Desarrollo Docker, F5 y prompt para el chat 01](bitacoras/00-Entorno.md). Cuatro contenedores desde el inicio por decisión de trabajar en Docker y depurar LangGraph de forma independiente. Reemplaza la propuesta inicial de integrar el grafo en la API. Se probaron recarga, comunicación y puntos de interrupción por protocolo. La base ya tiene volumen y semilla de proyectos. No hay tienda ni IA real todavía. Los cortes siguientes describen el historial.

## Relevo al siguiente chat
Objetivo → generar tablas privadas desde una conversación sobre ventas e inventario, con muestras verificadas y aprobación humana. Leer [requerimientos](Requerimientos.md), [arquitectura](Arquitectura.md) y la ficha del segmento. El chat principal coordina contratos, integra resultados y mueve manualmente las tarjetas del plan. Cada chat auxiliar actualiza solo su ficha. Trabajar en ramas separadas si se comparten archivos. No depender del historial del chat.

**Siguiente paso recomendado** → abrir [04 · Chat](bitacoras/04-Chat.md) y copiar su encargo. Después seguir las dependencias del tablero. Para abrir otro chat copiar el encargo de su ficha y darle acceso a la documentación y al código. Drive guarda documentación. Para continuar en otra PC se necesita también el proyecto DTF y, si se eligen, permisos sobre los submódulos.

## Corte inicial
- Código de partida en C:\xampp\htdocs\DTF. Documentación en documentacion y copia de entrega en G:\My Drive\ENSAMBLE\DTF. Usar Drive como referencia para el relevo y conciliar cambios antes de volver a copiar.
- Se inspeccionaron Compose, semilla de proyectos, API, dependencias de Vue, referencias de Facultades y grafo de Agentes. Compose enumera db, api y web. docker compose ps sin servicios activos. No se inició la aplicación ni se accedió a bases reales.
- Diseño propuesto → Docker con recarga desde ahora, opción de depuración nativa y Compose separado para exhibir. Paquete hermano MODULOS_LANGCHAIN. Modelo y alojamiento por decidir. No se incorporaron submódulos.
- Ensayo visual → Ana → Abrir chat → Ambas → Enviar → Ver muestras → Ajustar o Crear tablas. Alternar pestañas, filtrar Café y salir. Con Leo probar reposición vacía. Los botones simulan el flujo. El paso Ver muestras permite detener la explicación en público. En la aplicación bastará el aviso automático previo.
- Pendientes de validación real → autenticación, SQL y JSON, permisos entre usuarios, inferencia, pausa durable, tablas dinámicas y despliegue. No se ha hecho una prueba de compatibilidad de submódulos ni una demostración con IA.

## Historial de segmentos
- [01 · Probar una tabla existente](bitacoras/01-Tabla.md) · terminado
- [02 · Crear la tienda de ejemplo](bitacoras/02-Tienda.md) · terminado
- [03 · Entrar con cuenta propia](bitacoras/03-Acceso.md) · terminado
- [04 · Entender la pregunta](bitacoras/04-Chat.md) · siguiente
- [05 · Revisar los primeros resultados](bitacoras/05-Muestras.md) · pendiente
- [06 · Guardar solo lo aprobado](bitacoras/06-Previos.md) · pendiente
- [07 · Mostrar una pestaña por tabla](bitacoras/07-Pantallas.md) · pendiente
- [08 · Encender la demo en otro equipo](bitacoras/08-Exhibicion.md) · pendiente

## Formato de cierre por sesión
Fecha · chat · estado · archivos y commit si existe · decisión y motivo · prueba ejecutada y resultado · pendientes · siguiente responsable. Adjuntar solo evidencia sin secretos. Al cerrar, actualizar también estado y conteos del tablero.
Verificación del prototipo · Node con DOM simulado. Pasaron enlaces locales, una y dos tablas, conservación del filtro, cuenta sin faltantes y suma de ventas. Paleta de 20 variables. Falta inspección visual en navegador.

## 20 de diciembre de 2026 · Ampliación de análisis
[Modelo de datos y servicios](Sistema.html) enlazado desde el plan. Diez tablas funcionales propuestas, dos vistas y almacenamiento técnico separado. Chats 02 a 06 deben revisar las relaciones y 08 las variantes de despliegue. Diagramas Tablas.svg y Contenedores.svg. No se ejecutó DDL ni se modificó Compose.

- 21 de diciembre de 2026 · El usuario confirmó que la validación 03 pasó. Se conserva la plantilla de revisión mediante la skill validacion-manual-html. El servicio agentes ya sigue la estructura simplificada de Agentes. La planificación del chat corresponde al 04.

## Proveedor para 04

El nodo de planificación usará el Runnable de LangChain `modelo` de `services.proveedor`. Qwen HARD respondió al saludo real. El servidor elige el modelo por ruta y queda por confirmar la versión 3.5. OpenAI Responses usa `gpt-6-luna` con clave oficial local. Se comprobó el selector con respuestas simuladas. Consultar README.md para cambiar DTF_LLM_PROVIDER y recrear agentes. Mantener el diagnóstico /prueba independiente del consumo de IA. El chat 04 debe validar el JSON del plan y resolver aclaraciones.
