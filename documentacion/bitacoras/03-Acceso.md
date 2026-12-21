# 03 · Entrar con cuenta propia
21 de diciembre de 2026 · En proceso · Chat 03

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
