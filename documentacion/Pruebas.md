# Pruebas manuales de DTF

[Registrar las 21 comprobaciones de acceso y tienda](Validacion03.html). Para probar ventas, filtros y LangGraph entra como Ana en el panel.

Usa PowerShell desde la raíz del proyecto. Registra fecha, navegador y cualquier diferencia al marcar cada casilla.

## Hoy · Entorno, tablas y tienda

- [ ] Ejecuta `docker compose ps`. Deben estar activos web, api, agentes y db.
- [ ] Abre http://127.0.0.1:5173/api/salud y comprueba que responde con estado ok. En el panel http://127.0.0.1:5173 pulsa Probar LangGraph y verifica el saludo.
- [ ] En Ventas filtra producto por cafe y unidades por 40. Debe quedar Café de altura con $4,800. En Por reponer filtra te verde. Debe quedar una fila con faltante 2. Alterna las tablas y confirma que cada filtro sigue en su sitio.
- [ ] Limpia Ventas, ordena por importe ascendente y elige dos filas por página. Pasa a la segunda página. Al cambiar de tabla y regresar se conserva la página.
- [ ] Renombra la carpeta, recarga en el mismo navegador y verifica el nombre. Prueba plegar y desplegar.
- [ ] Ejecuta el control de PostgreSQL de abajo. Comprueba noviembre de 2026, cancelaciones, periodos, permisos y aislamiento. Centro suma 156 unidades y $17,360 con faltantes 8, 7 y 2. Norte suma 2 unidades y $240 con cero faltantes. Este control comprueba la base por separado.

```powershell
Get-Content -Raw DB/control02.sql | docker compose exec -T db psql -X -U dtf -d dtf
if ($LASTEXITCODE) { throw 'Revisar error del control 02' }
```

El resultado correcto termina en ROLLBACK sin errores. El script abre una transacción de solo lectura.

## 03 · Acceso

- [ ] Abre el panel sin sesión. Debe pedir acceso y la API debe devolver 401 al pedir datos protegidos.
- [ ] Prueba una contraseña incorrecta. Debe rechazarse sin abrir una sesión.
- [ ] Abre Ana en una ventana normal y Leo en una privada. Confirma Centro y Norte y compara los totales de noviembre de la API con los de arriba.
- [ ] Recarga ambas ventanas. Cada sesión conserva su cuenta. Comprueba que el servidor impide consultar la otra tienda aunque se envíe su identificador.
- [ ] Cierra la sesión de Ana y pulsa Atrás. Los datos privados quedan ocultos y la sesión anterior deja de servir. Leo sigue conectado.
- [ ] Entra como Leo en el navegador que usó Ana. Comprueba que no aparecen datos, filtros ni carpetas privados de Ana.
- [ ] Con una vigencia corta de prueba, deja vencer la sesión. La siguiente consulta debe pedir acceso nuevamente. Restaura la vigencia habitual.
