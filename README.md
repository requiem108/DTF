# DTF | Demo personal

Proyecto nuevo con datos ficticios. No depende de sistemas externos.
La carpeta `fontend_dtf` conserva el nombre solicitado.

- `fontend_dtf/`: Vue 3 y Vite.
- `MODULOS/`: API Python con FastAPI.
- `DB/`: PostgreSQL y datos de muestra.
- `.devcontainer/`: editor de Codespaces con Docker, no un servidor permanente.
- `compose.yaml`: arranca el frontend, la API y la base.

## Abrir desde el navegador

En [GitHub](https://github.com/requiem108/DTF), abre **Code → Codespaces → Create codespace on main**.
Para retomar desde otra PC, abre el mismo espacio desde https://github.com/codespaces.
Guarda tu trabajo con commit y push; los cambios no enviados no están respaldados en el repositorio.
En la pestaña **Ports**, deja el puerto **5173** en **Private** y abre su enlace.
El repositorio es público, pero la vista previa de desarrollo debe seguir siendo privada.

## Arrancar y parar

Desde la raíz, en Codespaces o con Docker Desktop:

```sh
docker compose up --build -d
docker compose ps
```

En tu PC abre http://localhost:5173. Vue recarga los cambios en `src/`;
FastAPI recarga los cambios en `MODULOS/app/`. Si cambias dependencias,
reconstruye con `docker compose up --build -d`.

```sh
docker compose logs -f
docker compose down
```

`docker compose down` conserva los datos de este espacio. El SQL inicial
se ejecuta solamente al crear el volumen. Borrar el Codespace elimina sus
datos no respaldados. Detén el Codespace desde GitHub al terminar para no
consumir horas de cómputo. La vista previa no es hospedaje 24/7.

El puerto de PostgreSQL no se publica y el frontend escucha solo en localhost.
La contraseña por defecto es ficticia, solo para esta demo de desarrollo.
No cambies el puerto a público ni subas credenciales o datos reales.
