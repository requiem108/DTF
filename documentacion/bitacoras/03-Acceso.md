# 03 · Entrar con cuenta propia
21 de diciembre de 2026 · Terminado · Chat 03

## Encargo para copiar al abrir el chat
Trabaja en C:/xampp/htdocs/DTF como chat 03. Lee documentacion/Bitacora.md, Requerimientos.md, Arquitectura.md, Pruebas.md y las fichas 02 y 03 de documentacion/bitacoras. Revisa DB/README.md y DB/catalogo.json.

Implementa login, consulta de sesión y cierre en FastAPI y Vue. Añade migraciones repetibles de usuarios y sesiones para instalaciones nuevas y el volumen existente. Conserva los datos. Usa contraseñas con hash, cookies HttpOnly, caducidad, revocación y protección CSRF. Documenta la creación de cuentas y configuración local de secretos fuera de Git.

Asocia Ana a Centro (1, dtf_centro) y Leo a Norte (2, dtf_norte). La API elige la conexión según la sesión. Usa conexiones independientes porque las vistas filtran por session_user. Evita SET ROLE desde dtf. Verifica el aislamiento con datos de ambas vistas desde la API. Evita mostrar la muestra fija de Ana a Leo. Conserva el estilo, Docker, recarga y depuración. Trabaja solo con DTF y datos ficticios.

Ejecuta las pruebas de acceso de Pruebas.md, documenta resultados y pendientes en la ficha 03 local y en G:/My Drive/ENSAMBLE/DTF/bitacoras. Entrega al principal archivos, instrucciones de prueba y decisiones para 04. El principal coordina tablero y publicación.

**Dependencias.** 02 terminado. Leer DB/README.md y DB/catalogo.json en el proyecto.

**Primera entrega verificable.** Probar dos sesiones, caducidad y acceso cruzado por identificador. Documentar cómo crear cuentas sin anotar claves.

## Registro
- 20 de diciembre de 2026 · Alcance definido. Sin implementación ni pruebas de este segmento. La maqueta sirve de referencia visual.
- Próxima entrada · Fecha y responsable, cambio, rutas y revisión, pruebas y evidencia, bloqueo, decisión que afecta a otros chats y siguiente paso. Actualizar esta ficha y enviar resumen al principal. No anotar credenciales.

- 20 de diciembre de 2026 · [Entorno Docker listo](00-Entorno.md). Agregar el acceso al servicio api existente. No exponer la base.

- 21 de diciembre de 2026 · Asignado por el principal. Pendientes implementación y pruebas de aceptación.

## 21 de diciembre de 2026 · Entrega del chat 03

- PostgreSQL 17. DB/03-acceso.sql crea usuarios y sesiones. Compose monta la migración para un volumen nuevo. DB/README.md documenta cómo aplicarla sobre un volumen existente. Dos ejecuciones sobre DTF conservaron la huella de proyectos. Una instalación PostgreSQL temporal sin red arrancó con tres proyectos, dos tiendas y las tablas de acceso vacías. El control 02 terminó en ROLLBACK sin errores.
- FastAPI. MODULOS/app/acceso.py expone login, sesión y logout bajo /api/acceso. Usa Argon2id, token aleatorio con huella en la base, cookie HttpOnly y SameSite=Lax, vencimiento absoluto y revocación. Las operaciones POST exigen Origin permitido y el encabezado X-DTF-CSRF. MODULOS/app/db.py selecciona el rol de lectura según la tienda de la sesión. main.py protege resumen, proyectos y prueba de LangGraph. cuentas_demo.py crea las dos cuentas desde una terminal interactiva.
- Vue. App.vue muestra el login de Ensamble Insight, identidad y salida. EnsayoTablas.vue conserva el visor de lectura y reportes.js lo alimenta con las filas de la API. El nombre local de la carpeta se guarda por usuario. Se retiró ejemplos.js con los datos de Centro que antes iban en el frontend.
- Verificación HTTP. Pasaron credenciales válidas e incorrectas, 401 en rutas privadas, dos cookies simultáneas, consultas repetidas con las mismas cookies, CSRF 403, salida, rechazo de la cookie revocada, cambio Ana a Leo en el mismo cliente y caducidad. Para comprobar caducidad del servidor se adelantó el vencimiento de una sola sesión de prueba y se reutilizó su cookie. Centro devolvió 17 360 MXN, 156 unidades y tres productos por reponer. Norte devolvió 240 MXN, dos unidades y cero productos por reponer. El parámetro tienda_id de la otra tienda no alteró estos resultados.
- Docker y Vue. Los cuatro contenedores levantaron con el archivo de depuración. Vite compiló el frontend y LangGraph devolvió el saludo por la ruta autenticada. Se conservaron los montajes de recarga y los puertos locales de debug. Los puntos de interrupción quedan cubiertos por la comprobación previa del segmento 00.
- Edge en perfil temporal. Pasaron el rechazo de contraseña incorrecta, inicio como Ana, persistencia tras recargar, salida y acceso como Leo sin el total de Centro. Login y panel sin desbordamiento horizontal a 360 px.
- Prueba personal. Abrir http://127.0.0.1:5173 y usar ana@centro.example o leo@norte.example. En este equipo, las contraseñas web aleatorias están en .env bajo DTF_DEMO_ANA y DTF_DEMO_LEO. Las variables DTF_CENTRO_PASSWORD y DTF_NORTE_PASSWORD son las credenciales técnicas. El README documenta la instalación en otra computadora.

### Relevo al chat 04 y al principal

Usar Depends(sesion_activa) para rutas privadas y tomar usuario_id y tienda_id del contexto autenticado. Filtrar hilos, conversaciones y tablas por propietario y tienda en cada operación, incluido el acceso directo por ID. La propuesta de arquitectura especifica 404 para recursos ajenos. Aplicar la dependencia csrf a solicitudes que cambian estado. Para las vistas de negocio usar conexion_tienda(tienda_id) y las fuentes de DB/catalogo.json. La capa de agentes recibe datos y parámetros autorizados. La identidad PostgreSQL depende de la conexión de lectura. El chat principal puede integrar este corte y coordinar el tablero y la publicación.

- 21 de diciembre de 2026 · El principal confirmó el cierre tras compilar Vue y probar acceso simultáneo, recarga, aislamiento, LangGraph y salida en Edge. [Ficha de validación personal](../Validacion03.html).

- 21 de diciembre de 2026 · El usuario confirmó que la validación 03 pasó. Se conserva la plantilla de revisión mediante la skill validacion-manual-html. El servicio agentes ya sigue la estructura simplificada de Agentes. La planificación del chat corresponde al 04.
