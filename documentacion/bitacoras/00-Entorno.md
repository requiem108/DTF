# 00 · Trabajar en Docker desde VS Code
20 de diciembre de 2026 · Entorno de desarrollo preparado en Windows. Requiere Docker Desktop con contenedores Linux y VS Code con Python Debugger y Edge. Vue Official recomendado. Abrir la carpeta completa C:\xampp\htdocs\DTF. La copia en Drive contiene la documentación, no el código.

## Cada día
1. Iniciar Docker Desktop. En VS Code abrir Ejecutar y depurar (Ctrl+Mayús+D), seleccionar **DTF · Completo** y pulsar F5. La tarea previa construye y espera a los cuatro servicios. Si Windows solicita confiar en el espacio, verificar la ruta del proyecto.
2. Para probar toda la cadena, colocar puntos de interrupción en las tres instrucciones indicadas abajo. Esperar a que ambos depuradores estén conectados y pulsar **Probar LangGraph** en Edge. Usar F5 para continuar en cada pausa. Evitar pausas superiores a cinco minutos.
3. Editar y guardar. Vue actualiza la página mediante Vite y Uvicorn reinicia cada proceso Python modificado. Al reiniciar, esperar a que se reconecte el subproceso antes de volver a probar. Si una sesión quedó desconectada, detener la depuración y repetir F5.
4. Mayús+F5 desconecta la sesión. Los contenedores siguen activos. En Terminal → Ejecutar tarea elegir **DTF · Desarrollo sin debugger** para cerrar los puertos de depuración o **DTF · Detener** para apagar el proyecto conservando los datos.

| Selección individual | Archivo | Instrucción para el punto de interrupción |
|---|---|---|
| DTF · Frontend | fontend_dtf/src/App.vue | fetch de /api/agentes/prueba en probarAgente |
| DTF · FastAPI | MODULOS/app/main.py | asignación de url en probar_agente |
| DTF · LangGraph | MODULOS_LANGCHAIN/services/orquestacion/agentes/consultas/nodos.py | return dentro de responder |

Al elegir solo Python, abrir http://127.0.0.1:5173 manualmente. Todas las configuraciones F5 usan la misma tarea de Docker y conectan solo los depuradores seleccionados. El botón de prueba se muestra solo en desarrollo. El endpoint de prueba debe excluirse al preparar la exhibición.

## Comandos equivalentes desde la raíz
```powershell
# Desarrollo con recarga, sin conexiones de depuración
docker compose up --build -d --wait

# Desarrollo con depuradores disponibles para VS Code
docker compose -f compose.yaml -f compose.debug.yaml up --build -d --wait

# Comprobaciones
docker compose ps
Invoke-RestMethod http://127.0.0.1:5173/api/salud
Invoke-RestMethod http://127.0.0.1:5173/api/agentes/prueba
docker compose logs --tail 40 api agentes web

# Detener y conservar el volumen
docker compose down
```

Guardar cambios en las carpetas src o app no requiere reconstruir. Repetir la construcción al cambiar dependencias, Dockerfiles o configuración de Compose. El volumen dtf_pgdata ya se inicializó con proyectos. DB/init.sql solo se ejecuta en el primer arranque de un volumen vacío. Aplicar migraciones al añadir la tienda y conservar los datos existentes.

## Verificaciones y límites
- Cuatro contenedores. Web en 127.0.0.1:5173. PostgreSQL solo en la red interna. El archivo adicional publica debugpy para api en 127.0.0.1:5678 y agentes en 127.0.0.1:5679. No compartir ni reenviar esos puertos.
- Docker informó 317 MB para web, 270 MB para api, 328 MB para agentes y 439 MB para PostgreSQL. Los tamaños de imagen no miden el uso real con cachés, volumen y capas compartidas.
- Edge sin interfaz verificó el botón, un punto de interrupción en probarAgente y la recarga del título tras cambiarlo y restaurarlo. El protocolo DAP comprobó puntos de interrupción de ambos procesos Python y la continuación de la misma solicitud con rutas Windows. Uvicorn detectó cambios en ambos main.py. Compilación de Vue y pip check del agente correctos. Falta comprobar F5 desde la interfaz de VS Code.
- El grafo local devuelve un saludo fijo. No hay inferencia, chat, acceso por usuario ni tablas de tienda en esta etapa.

## Prompt para el siguiente chat
Abre el proyecto C:\xampp\htdocs\DTF y toma el segmento 01, Probar una tabla existente. Lee documentacion/Bitacora.md, documentacion/Arquitectura.md, documentacion/Sistema.html y las fichas 00 y 01 de documentacion/bitacoras. Trabaja con los cuatro servicios Docker existentes. Prueba dos instancias de la tabla con datos ficticios y filtros independientes. Revisa dependencias y decide si conviene usar los submódulos o un visor compatible. Conserva el botón Probar LangGraph, la recarga y el debugger. No modifiques Facultades ni conectes a producción. Registra resultados, archivos, pruebas y pendientes en la ficha 01, sincroniza esa ficha con G:\My Drive\ENSAMBLE\DTF\bitacoras y devuelve un resumen al chat principal con el prompt del siguiente segmento.
