\set ON_ERROR_STOP on
BEGIN;
DO $$
BEGIN
  IF current_database() <> 'dtf' THEN RAISE EXCEPTION 'Solo DTF'; END IF;
END $$;

-- Primera instalación atómica. Una colisión de objetos aborta sin adoptar datos ajenos.
SELECT to_regclass('public.detalle_venta') IS NULL AS instalar \gset
\if :instalar
CREATE TABLE public.tiendas (
  id integer PRIMARY KEY,
  nombre text NOT NULL UNIQUE,
  moneda text NOT NULL DEFAULT 'MXN' CHECK (moneda = 'MXN'),
  zona_horaria text NOT NULL DEFAULT 'America/Mexico_City'
);
CREATE TABLE public.productos (
  id integer PRIMARY KEY,
  tienda_id integer NOT NULL REFERENCES public.tiendas,
  sku text NOT NULL,
  nombre text NOT NULL,
  stock integer NOT NULL CHECK (stock >= 0),
  minimo integer NOT NULL CHECK (minimo >= 0),
  UNIQUE (tienda_id, sku), UNIQUE (tienda_id, id)
);
CREATE TABLE public.ventas (
  id integer PRIMARY KEY,
  tienda_id integer NOT NULL REFERENCES public.tiendas,
  folio text NOT NULL,
  fecha timestamptz NOT NULL,
  estado text NOT NULL CHECK (estado IN ('pagada','cancelada')),
  UNIQUE (tienda_id, folio), UNIQUE (tienda_id, id)
);
CREATE INDEX ventas_periodo ON public.ventas (tienda_id, fecha);
CREATE TABLE public.detalle_venta (
  id integer PRIMARY KEY,
  tienda_id integer NOT NULL,
  venta_id integer NOT NULL,
  producto_id integer NOT NULL,
  cantidad integer NOT NULL CHECK (cantidad > 0),
  precio_unitario numeric(12,2) NOT NULL CHECK (precio_unitario >= 0 AND precio_unitario <> 'NaN'),
  FOREIGN KEY (tienda_id, venta_id) REFERENCES public.ventas (tienda_id,id),
  FOREIGN KEY (tienda_id, producto_id) REFERENCES public.productos (tienda_id,id)
);
CREATE INDEX detalle_por_venta ON public.detalle_venta (venta_id);
CREATE INDEX detalle_por_producto ON public.detalle_venta (producto_id);

INSERT INTO public.tiendas (id,nombre) VALUES (1,'Centro'),(2,'Norte');
INSERT INTO public.productos VALUES
 (1,1,'CAF','Café de altura',4,12),
 (2,1,'MIE','Miel de azahar',15,10),
 (3,1,'CHO','Chocolate 70 %',3,10),
 (4,1,'TE','Té verde',6,8),
 (5,1,'GRA','Granola',10,10),
 (6,1,'CAC','Cacao',18,8),
 (7,1,'CAN','Canela',9,5),
 (8,1,'VAI','Vainilla',7,4);
INSERT INTO public.productos
SELECT id+10,2,sku,nombre,minimo+2,minimo FROM public.productos WHERE tienda_id=1;

SET LOCAL TIME ZONE 'America/Mexico_City';
INSERT INTO public.ventas
SELECT t.id*10+v.n,t.id,v.folio,v.fecha::timestamptz,v.estado
FROM public.tiendas t CROSS JOIN (VALUES
 (1,'NOV-1','2026-11-01 00:00','pagada'),
 (2,'NOV-2','2026-11-15 12:00','cancelada'),
 (3,'OCT-1','2026-10-31 23:59','pagada')
) v(n,folio,fecha,estado);
INSERT INTO public.detalle_venta VALUES
 (1,1,11,1,40,120),(2,1,11,2,24,150),(3,1,11,3,32,90),(4,1,11,4,18,110),
 (5,1,11,5,15,100),(6,1,11,6,12,100),(7,1,11,7,10,80),(8,1,11,8,5,120),
 (9,1,12,1,99,120),(10,1,13,1,1,110),
 (11,2,21,11,2,120),(12,2,22,11,99,120),(13,2,23,11,1,110);

CREATE ROLE dtf_lector NOLOGIN;
CREATE ROLE dtf_centro LOGIN IN ROLE dtf_lector;
CREATE ROLE dtf_norte LOGIN IN ROLE dtf_lector;
\endif

CREATE OR REPLACE VIEW public.ventas_pagadas WITH (security_barrier=true) AS
SELECT v.tienda_id,v.id AS venta_id,v.fecha,d.id AS detalle_id,p.id AS producto_id,
       p.nombre AS producto,d.cantidad,d.precio_unitario,d.cantidad*d.precio_unitario AS importe
FROM public.ventas v
JOIN public.detalle_venta d ON (d.tienda_id,d.venta_id)=(v.tienda_id,v.id)
JOIN public.productos p ON (p.tienda_id,p.id)=(d.tienda_id,d.producto_id)
WHERE v.estado='pagada'
AND v.tienda_id=CASE session_user WHEN 'dtf_centro' THEN 1 WHEN 'dtf_norte' THEN 2 END;

CREATE OR REPLACE VIEW public.existencias WITH (security_barrier=true) AS
SELECT tienda_id,id AS producto_id,nombre AS producto,stock AS existencia,minimo,
       greatest(minimo-stock,0) AS faltante
FROM public.productos
WHERE tienda_id=CASE session_user WHEN 'dtf_centro' THEN 1 WHEN 'dtf_norte' THEN 2 END;

GRANT USAGE ON SCHEMA public TO dtf_lector;
GRANT SELECT ON public.ventas_pagadas,public.existencias TO dtf_lector;
ALTER ROLE dtf_centro SET default_transaction_read_only=on;
ALTER ROLE dtf_norte SET default_transaction_read_only=on;
COMMIT;
