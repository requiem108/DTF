# DTF · Base para crear demos con Docker

DTF reúne una interfaz Vue, una API FastAPI, un agente LangGraph y PostgreSQL. Puedes ejecutar el conjunto desde la raíz, editar el código en tu equipo y depurar una solicitud que atraviesa tres servicios.

La demo requiere iniciar sesión para consultar reportes. Ana accede a Centro y Leo a Norte. LangGraph sigue disponible desde el panel autenticado.

## 1. Levantar la demo

Necesitas Docker Desktop con contenedores Linux o Docker Engine con Compose v2. Ejecuta desde la raíz del proyecto. VS Code es opcional.

1. Crea un archivo local `.env` ignorado por Git. Define `DTF_CENTRO_PASSWORD` y `DTF_NORTE_PASSWORD` con dos secretos aleatorios distintos, por ejemplo hexadecimales de 24 bytes. En instalaciones nuevas puedes definir también `DTF_DB_PASSWORD`. Para un volumen existente usa la contraseña actual del propietario.
2. Arranca los servicios y, si el volumen ya existía, aplica las migraciones según [DB/README.md](DB/README.md).

```powershell
docker compose up --build -d --wait
docker compose ps
```

3. Configura las contraseñas TCP de los roles desde psql mediante los comandos siguientes. Cuando psql las solicite, introduce los valores correspondientes de `.env`.

```text
docker compose exec db psql -X -U dtf -d dtf
\password dtf_centro
\password dtf_norte
\q
```

4. Crea las dos cuentas de la demo. Introduce y confirma una contraseña web distinta para cada cuenta. La operación conserva las cuentas que ya existen.

```powershell
docker compose exec api python -m app.cuentas_demo
```

5. Abre [el panel local](http://127.0.0.1:5173). Usa `ana@centro.example` o `leo@norte.example` y su contraseña web. Prueba las dos cuentas a la vez en una ventana normal y otra privada. El botón **Probar LangGraph** debe devolver el saludo del grafo.

`DTF_SESSION_SECONDS` controla la duración en segundos desde el inicio de sesión (28800 por defecto). `DTF_ORIGINS` admite orígenes exactos separados por comas y por defecto permite localhost y 127.0.0.1 en el puerto 5173. Configura `DTF_COOKIE_SECURE=true` para un acceso HTTPS. Codespaces activa la cookie segura y agrega su origen automáticamente. Después de modificar variables, ejecuta de nuevo Compose con el archivo de desarrollo o depuración que estés usando.

[Salud](http://127.0.0.1:5173/api/salud) es pública. Los endpoints de reportes, proyectos y prueba del grafo requieren sesión. Consulta [Pruebas.md](documentacion/Pruebas.md) para verificar acceso y aislamiento. Para detener la demo y conservar los datos ejecuta `docker compose down`.

## 2. Cómo se comunican los servicios

```mermaid
flowchart LR
    navegador["Navegador"] -->|"127.0.0.1:5173"| web["web · Vue y Vite"]
    web -->|"/api/*"| api["api · FastAPI"]
    api -->|"db:5432"| db[("db · PostgreSQL 17")]
    api -->|"agentes:8000/prueba"| agentes["agentes · FastAPI y LangGraph"]
    db --- volumen[("pgdata")]
```

El navegador descarga Vue y pide rutas relativas como `/api/proyectos`. [Vite](fontend_dtf/vite.config.js) reenvía esas llamadas a `http://api:8000`. La API elige entre consultar la base y llamar al agente. El botón Probar LangGraph usa un saludo local. La prueba del proveedor de IA se ejecuta desde la terminal.

Compose crea una red donde cada servicio se encuentra por su nombre. **Dentro de un contenedor, `localhost` apunta a ese mismo contenedor.** Por eso `DB_HOST=db` y `AGENTES_URL=http://agentes:8000`. Tanto la API como el agente pueden escuchar en el puerto interno 8000 sin competir. En desarrollo normal solo se publica la web en la interfaz local.

| Servicio | Punto de entrada | Qué cambiar en otra demo |
|---|---|---|
| `web` | [App.vue](fontend_dtf/src/App.vue) | Pantallas, botones y solicitudes a la API |
| `api` | [main.py](MODULOS/app/main.py) | Rutas, validación, permisos y consultas |
| `agentes` | [main.py](MODULOS_LANGCHAIN/main.py) | Estado, nodos, decisiones y llamadas al modelo cuando se incorpore |
| `db` | [init.sql](DB/init.sql) | Esquema inicial y datos ficticios |

La carpeta del frontend se llama `fontend_dtf`. Conserva esa escritura o actualiza también Compose y VS Code. La API espera a que PostgreSQL esté listo y la web espera a la API. El agente se inicia en paralelo. Si falla, el panel de proyectos puede seguir funcionando.

## 3. Editar y depurar

Cada Dockerfile define el entorno y el proceso de su servicio. Compose conecta esos procesos, define variables y comparte carpetas locales con los contenedores. Los montajes de código son de solo lectura desde el contenedor. Edita los archivos en tu equipo.

| Si cambias… | Qué sucede |
|---|---|
| `fontend_dtf/src/` | Vite detecta el cambio y actualiza la página. `DTF_POLL=true` activa la detección periódica para Docker Desktop. |
| `MODULOS/app/` o los archivos Python de `MODULOS_LANGCHAIN/main.py`, `MODULOS_LANGCHAIN/MODULOS/` y `MODULOS_LANGCHAIN/services/` | Uvicorn reinicia el proceso correspondiente. El estado que solo estaba en memoria se pierde. |
| Dependencias o Dockerfiles | Reconstruye con `docker compose up --build -d --wait`. En Vue mantén sincronizados `package.json` y `package-lock.json` porque la imagen usa `npm ci`. |
| `DB/init.sql` | PostgreSQL lo ejecuta al inicializar un volumen vacío. Para una base ya creada aplica una migración. Reconstruir la imagen no modifica sus tablas. |

### Seguir una petición con F5

1. Abre en VS Code la raíz completa del proyecto. Instala las [extensiones recomendadas](.vscode/extensions.json). La configuración del navegador usa Edge.
2. En [App.vue](fontend_dtf/src/App.vue) marca el `fetch` de `probarAgente`. En [la API](MODULOS/app/main.py) marca la asignación de `url` en `probar_agente`. En [el agente](MODULOS_LANGCHAIN/services/orquestacion/agentes/consultas/nodos.py) marca el `return` de `responder`.
3. En **Ejecutar y depurar** elige **DTF · Completo** y pulsa **F5**. Espera a que se conecten los depuradores y pulsa **Probar LangGraph**. Continúa con F5 en cada pausa.
4. Con **Mayús+F5** cierras la sesión de depuración. Para dejar los servicios activos sin puertos de depuración, ejecuta la tarea **DTF · Desarrollo sin debugger**. Para apagarlos, usa **DTF · Detener**.

[launch.json](.vscode/launch.json) relaciona las rutas locales con `/app/app` en cada servicio Python. [tasks.json](.vscode/tasks.json) arranca Docker antes de conectar los depuradores. La tarea de F5 equivale al siguiente comando de arranque, seguido de la conexión desde VS Code.

```sh
docker compose -f compose.yaml -f compose.debug.yaml up --build -d --wait
```

[compose.debug.yaml](compose.debug.yaml) añade debugpy en `127.0.0.1:5678` para la API y `127.0.0.1:5679` para el agente. Mantén ambos puertos privados. Consulta la [guía de depuración](documentacion/bitacoras/00-Entorno.md) para más detalles.

### Elegir Qwen u OpenAI para los nodos de LangGraph

Añade este bloque al `.env` local de la raíz conservando las variables de acceso existentes. Completa los campos del proveedor elegido. El servicio `agentes` recibe la configuración al recrearse.

```dotenv
DTF_LLM_PROVIDER=qwen
QWEN_TIER=hard
QWEN_URL_HARD=
QWEN_URL_LITE=
QWEN_TOKEN=
QWEN_MODEL=
OPENAI_MODEL=gpt-6-luna
OPENAI_API_KEY=
```

- Qwen usa la URL completa del servidor interno con autorización Bearer. Elige `hard` o `lite`. Deja `QWEN_MODEL` vacío cuando el servidor decide el modelo por ruta. Configúralo solo si el servidor admite un identificador explícito.
- Para OpenAI escribe la clave oficial en `OPENAI_API_KEY` y cambia `DTF_LLM_PROVIDER=openai`. [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) usa `gpt-6-luna`. El adaptador envía el texto al endpoint oficial Responses con `store=false`. El uso se factura a la cuenta de la API.
- Para volver al servidor interno basta con `DTF_LLM_PROVIDER=qwen`. Un fallo del proveedor termina la llamada. El selector se controla en el servidor.

Tras editar el archivo, aplica el cambio y prueba con un saludo. Desde la raíz, en modo depuración:

```sh
docker compose -f compose.yaml -f compose.debug.yaml up -d --no-deps --wait agentes
docker compose exec -T agentes python -m services.proveedor
```

En desarrollo normal usa `docker compose up -d --no-deps --wait agentes` para el primer comando. Si acabas de descargar cambios en las dependencias, añade `--build`. El segundo comando hace una petición real al proveedor activo. En el chat 04, importar `modelo` desde `services.proveedor` e invocar `modelo.invoke(texto)` o `await modelo.ainvoke(texto)` desde el nodo pertinente. Validar la salida estructurada en el dominio de consultas.

## 4. Crear tu propia demo a partir de DTF

Ejemplo de adaptación para una librería con una pantalla de existencias y un asistente que sugiere qué reponer.

1. **Aísla tu copia antes del primer arranque.** Copia el proyecto con sus carpetas ocultas, sin credenciales ni volúmenes. En tu copia cambia `name: dtf` por `name: libreria` en Compose. Así tendrás red, contenedores y volumen propios. Copiar solo la carpeta con otro nombre conserva el nombre explícito de Compose y puede afectar a la demo original.
2. **Evita conflictos de puertos.** Si ejecutas las dos demos al mismo tiempo, cambia en tu copia el puerto del equipo, por ejemplo `127.0.0.1:5174:5173`. Ajusta la URL de Edge en todas las configuraciones de lanzamiento. Si depuras ambas, cambia también los puertos del equipo de `compose.debug.yaml` y sus correspondientes conexiones en `launch.json`.
3. **Prepara un ejemplo comprobable.** En `DB/init.sql` define libros con título, existencia y mínimo. Incluye un libro con 2 unidades y mínimo 5, y otro con 5 y mínimo 5. El primer libro necesita 3 unidades y el segundo ninguna.
4. **Expón los datos.** En la API crea `GET /api/libros` siguiendo el patrón de `/api/proyectos`. Comprueba la respuesta desde el navegador antes de cambiar la pantalla.
5. **Conecta la vista.** En Vue actualiza la ruta de consulta y los campos de las tarjetas. Usa rutas relativas para conservar el mismo código en distintos entornos.
6. **Añade el agente cuando aporte valor.** Para el ejemplo, la API puede pasar existencias y mínimos al grafo para explicar una recomendación. Define qué recibe y devuelve cada nodo. Si tu demo solo lista libros, puedes retirar el agente, su ruta, el botón y sus referencias de depuración.
7. **Ensaya desde una copia limpia.** Verifica que otra persona puede seguir el arranque, obtener los resultados esperados y reiniciar sin perder datos. Documenta las variables nuevas con valores ficticios.

## 5. Pasar de desarrollo a exhibición y producción

**Los cuatro servicios ya se ejecutan en contenedores.** Para distribuir la demo hay que construir imágenes que incluyan la aplicación y puedan arrancar sin las carpetas de tu PC. El Compose actual está preparado para desarrollo. El archivo de exhibición y las imágenes de producción quedan por implementar.

| Componente | Desarrollo actual | Preparación para desplegar |
|---|---|---|
| Web | [Node y Vite](fontend_dtf/Dockerfile) con `npm run dev` | Compilar con `npm ci` y `npm run build` en una etapa de construcción. Servir `dist/` desde un servidor web y reenviar `/api/` a FastAPI conservando el prefijo. |
| API y agente | [API](MODULOS/Dockerfile) y [agente](MODULOS_LANGCHAIN/Dockerfile) con recarga | Copiar el código en cada imagen, separar dependencias de depuración y ejecutar Uvicorn sin `--reload`. Retirar rutas de prueba y ajustar tiempos de espera. |
| PostgreSQL | Volumen local y ejemplos ficticios | Usar un volumen o instancia independiente, migraciones versionadas y credenciales propias. En producción, separar roles y verificar la restauración de respaldos. |
| Red y configuración | Montajes de código y puertos locales | Publicar solo la entrada web con HTTPS. Mantener internos API, agente y base. Inyectar secretos en ejecución y conservar las comprobaciones de salud. |
| Entrega | Construcción local desde las fuentes | Publicar imágenes versionadas en un registro autorizado y fijar las versiones en un Compose de despliegue independiente. |

**Orden sugerido para el primer despliegue**

1. Construir y probar las imágenes con versiones identificables. Conservar la versión anterior para poder volver atrás.
2. Preparar un archivo independiente, por ejemplo `compose.exhibicion.yaml`, sin heredar montajes ni depuradores de desarrollo. Prever cómo inicializar la base desde el paquete de entrega.
3. Arrancar en otro equipo con datos ficticios y verificar la web, las rutas de negocio, la persistencia y la recuperación ante fallos del agente.
4. Antes de recibir usuarios o datos reales, implementar autenticación y autorización, límites de consumo, registros sin secretos, monitoreo y un procedimiento probado de actualización y recuperación.

Si usas un proveedor externo, configura su clave solo en el servicio que lo consume. Si eliges alojar un modelo local, calcula por separado sus requisitos de memoria, disco y GPU. La contraseña de ejemplo de PostgreSQL es exclusiva para desarrollo.

## 6. Diagnóstico rápido

```sh
docker compose config --quiet
docker compose ps
docker compose logs --tail 60 web api agentes db
```

- **El navegador no abre el panel.** Comprueba el puerto 5173 y los registros de `web`. Si cambiaste el puerto, utiliza la URL nueva.
- **La API responde, pero no hay proyectos.** Comprueba los registros de `db` y la versión del esquema del volumen existente.
- **El botón devuelve un error 503.** Revisa `agentes` y que `AGENTES_URL` use el nombre del servicio.
- **El punto de interrupción aparece gris.** Abre la raíz correcta y comprueba que el proceso terminó de recargar. Si hace falta, vuelve a conectar con F5.

## 7. Opcional · GitHub Codespaces

Si tienes autorización para alojar el código en GitHub, crea un repositorio **privado** llamado DTF en la cuenta autorizada.
Sube el contenido de la carpeta DTF como raíz del repositorio, incluida
`.devcontainer`. En GitHub: **Code → Codespaces → Create codespace on main**.
Para retomar desde otra PC, abre el mismo espacio desde https://github.com/codespaces.
Guarda tu trabajo con commit y push; los cambios no enviados no están respaldados en el repositorio.
Ejecuta los comandos de arranque del apartado 1 en la terminal del espacio. En la pestaña **Ports**, deja el puerto **5173** en **Private** y abre su enlace.

Si prefieres crear y subir el repositorio desde la terminal, usa GitHub CLI
con la cuenta autorizada. Estos comandos son para un repo **nuevo**:

```sh
gh auth status
git init -b main
git add .
git commit -m "Demo inicial de DTF"
gh repo create DTF --private --source=. --push
```

Si el repositorio ya existe, comprueba que es el correcto y que es privado
antes de configurarlo como remoto; no uses los comandos para crearlo de nuevo.


Mantén los puertos privados. Guarda los datos que necesites antes de borrar el Codespace y detén el espacio al terminar para evitar consumo adicional. La vista previa es solo para desarrollo.
