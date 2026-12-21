\set ON_ERROR_STOP on
BEGIN READ ONLY;
SET LOCAL TIME ZONE 'America/Mexico_City';
DO $$
BEGIN
 IF (SELECT count(*) FROM ventas WHERE estado='cancelada')<>2
 OR (SELECT count(*) FROM detalle_venta)<>13
 OR EXISTS (SELECT FROM ventas v WHERE NOT EXISTS (SELECT FROM detalle_venta WHERE venta_id=v.id))
 THEN RAISE EXCEPTION 'Semilla incorrecta'; END IF;
END $$;
SET LOCAL SESSION AUTHORIZATION dtf_centro;
DO $$
BEGIN
 IF (SELECT count(*) FROM existencias)<>8
 OR EXISTS (SELECT FROM existencias WHERE tienda_id<>1)
 OR EXISTS (SELECT FROM ventas_pagadas WHERE tienda_id<>1)
 OR (SELECT array_agg(faltante ORDER BY faltante DESC) FROM existencias WHERE faltante>0)
 IS DISTINCT FROM ARRAY[8,7,2]
 OR NOT EXISTS (SELECT FROM ventas_pagadas WHERE fecha>='2026-11-01' AND fecha<'2026-12-01'
 HAVING count(distinct producto_id)=8 AND sum(cantidad)=156 AND sum(importe)=17360)
 OR (SELECT sum(importe) FROM ventas_pagadas WHERE fecha<'2026-11-01') IS DISTINCT FROM 110::numeric
 OR EXISTS (SELECT FROM ventas_pagadas WHERE fecha>='2026-12-01')
 OR pg_has_role('dtf_norte','SET')
 THEN RAISE EXCEPTION 'Centro'; END IF;
 BEGIN
   PERFORM * FROM productos;
   RAISE EXCEPTION 'Acceso directo';
 EXCEPTION WHEN insufficient_privilege THEN NULL;
 END;
END $$;
RESET SESSION AUTHORIZATION;
SET LOCAL SESSION AUTHORIZATION dtf_norte;
DO $$
BEGIN
 IF (SELECT count(*) FROM existencias)<>8
 OR EXISTS (SELECT FROM existencias WHERE tienda_id<>2 OR faltante>0)
 OR EXISTS (SELECT FROM ventas_pagadas WHERE tienda_id<>2 OR fecha>='2026-12-01')
 OR NOT EXISTS (SELECT FROM ventas_pagadas WHERE fecha>='2026-11-01' AND fecha<'2026-12-01'
 HAVING sum(cantidad)=2 AND sum(importe)=240)
 OR pg_has_role('dtf_centro','SET')
 OR has_table_privilege('ventas','SELECT')
 OR has_table_privilege('existencias','UPDATE')
 THEN RAISE EXCEPTION 'Norte'; END IF;
END $$;
ROLLBACK;
