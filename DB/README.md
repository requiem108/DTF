# Tienda DTF · PostgreSQL 17

Desde la raíz, con PowerShell 7 y el servicio db activo, aplicar al volumen existente y comprobar. Se puede repetir el bloque.

```powershell
$OutputEncoding = [Text.UTF8Encoding]::new($false)
foreach ($archivo in '02-tienda','03-acceso','control02') {
  Get-Content -Raw "DB/$archivo.sql" | docker compose exec -T db psql -X -U dtf -d dtf
  if ($LASTEXITCODE) { throw $archivo }
}
```

En instalaciones nuevas, `docker compose up -d --wait` monta init.sql, 02-tienda.sql y 03-acceso.sql. No borrar volúmenes. Usar psql por las directivas de control. La primera transacción crea tablas, semilla y roles en un clúster DTF exclusivo con nombres libres. La existencia de detalle_venta marca la instalación completa. Al repetir se renuevan vistas y permisos sin resembrar ni reparar esquemas parciales. Los cambios futuros requieren otra migración. control02.sql verifica la muestra original con identidades de sesión y termina en ROLLBACK.

## Diccionario interno

Todos los campos son obligatorios. Cada id es una clave primaria integer asignada explícitamente. Las referencias son integer.

- tiendas guarda nombre único, moneda MXN y zona_horaria IANA, todos text. Una tienda tiene muchos productos y tickets.
- productos pertenece a tiendas por tienda_id. sku text único por tienda, nombre text visible, stock y minimo enteros no negativos en unidades. Foto independiente de ventas.
- ventas pertenece a tiendas por tienda_id. folio text único por tienda, fecha timestamptz, estado text pagada o cancelada. Al cargar, incluir al menos un detalle por ticket pagado en la misma transacción. El control comprueba la semilla, no hay trigger para esa cardinalidad.
- detalle_venta vincula venta_id y producto_id con sus tablas mediante dos claves externas compuestas con tienda_id. cantidad integer positiva y precio_unitario numeric(12,2) histórico no negativo en MXN.

## Integración

03 debe asociar usuarios.tienda_id a tiendas.id. Ana usa 1 Centro y Leo 2 Norte. Solo la API elige conexión según sesión autenticada. Configurar secretos de conexión fuera del repositorio para dtf_centro y dtf_norte antes del acceso TCP. Son roles técnicos LOGIN sin contraseña inicial, heredan dtf_lector. Mantener pools separados. Las vistas con barrera de seguridad filtran por session_user. SET ROLE desde dtf no sirve. No habilitar SQL arbitrario ni entregar credenciales a agentes.

04 recibe únicamente catalogo.json como diccionario de fuentes. El servidor fija tienda, parámetros y plantillas. Usar BEGIN READ ONLY, SET LOCAL statement_timeout = '3s' y LIMIT 5 tras ordenar para muestras. Para noviembre usar límites locales 2026-11-01 y 2026-12-01 convertidos a timestamptz en la zona de la tienda. Diciembre de 2026 está vacío.

## Acceso 03

03-acceso.sql incorpora usuarios y sesiones en una transacción repetible. Las credenciales de las cuentas se provisionan con el comando interactivo del README. Las contraseñas usan Argon2id. La sesión se identifica con un UUID interno y se localiza por la huella SHA-256 de un token aleatorio. El token viaja en cookie HttpOnly. Los roles de lectura por tienda solo usan las vistas del segmento 02.
