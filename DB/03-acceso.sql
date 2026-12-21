\set ON_ERROR_STOP on
BEGIN;
DO $$
BEGIN
  IF current_database() <> 'dtf' THEN RAISE EXCEPTION 'Solo DTF'; END IF;
END $$;
CREATE TABLE IF NOT EXISTS public.usuarios (
  id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  tienda_id integer NOT NULL REFERENCES public.tiendas,
  correo text NOT NULL UNIQUE CHECK (correo = lower(btrim(correo))),
  nombre text NOT NULL,
  clave_hash text NOT NULL,
  activo boolean NOT NULL DEFAULT true
);
CREATE TABLE IF NOT EXISTS public.sesiones (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id bigint NOT NULL REFERENCES public.usuarios,
  token_hash bytea NOT NULL UNIQUE,
  vence_en timestamptz NOT NULL,
  revocada_en timestamptz
);
CREATE INDEX IF NOT EXISTS sesiones_por_usuario ON public.sesiones (usuario_id);
COMMIT;
