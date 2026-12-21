# 04 · Entender la pregunta
21 de diciembre de 2026 · Siguiente · Chat 04

## Encargo para copiar al abrir el chat
Lee Bitacora.md, Requerimientos.md, Arquitectura.md y esta ficha. Trabaja únicamente en MODULOS_LANGCHAIN, contrato y planificación. Continuar sobre la estructura de Agentes descrita en Arquitectura.md. Implementar salida estructurada, aclaraciones y aviso de consultas. Usar el selector de proveedor documentado en README.md. Usa solo la demo DTF y datos ficticios. Antes de cambiar un contrato compartido, registra la propuesta para el chat principal. Deja intactos los proyectos de referencia.

**Dependencias.** Puede iniciar con catálogo acordado de 02 y ejemplos fijos.

**Primera entrega verificable.** Pregunta ambigua solicita periodo y métrica. Una solicitud simple da un elemento y la combinada dos. El aviso precede al acceso a datos.

## Registro
- 20 de diciembre de 2026 · Alcance definido. Sin implementación ni pruebas de este segmento. La maqueta sirve de referencia visual.
- Próxima entrada · Fecha y responsable, cambio, rutas y revisión, pruebas y evidencia, bloqueo, decisión que afecta a otros chats y siguiente paso. Actualizar esta ficha y enviar resumen al principal. No anotar credenciales.

- 20 de diciembre de 2026 · [Entorno Docker listo](00-Entorno.md). Ya existe MODULOS_LANGCHAIN/main.py en el servicio agentes con un grafo de prueba. Conservar su ruta de diagnóstico durante el desarrollo.

- 21 de diciembre de 2026 · 03 terminado. Leer el relevo de 03-Acceso.md. La API conserva la identidad de sesión y el acceso a PostgreSQL. El agente recibe el catálogo autorizado y genera planes estructurados con aclaraciones.

- 21 de diciembre de 2026 · Base preparada. Consultar D:/UCT_PROYECTOS/Agentes/Infografias_Agentes_UCT.html en modo lectura. Trabajar en MODULOS_LANGCHAIN/MODULOS/CONSULTAS y services/orquestacion/agentes/consultas dentro de MODULOS_LANGCHAIN. Mantener main.py como registro de routers y agregar rutas.py cuando haya decisiones. Usar $validacion-manual-html para la revisión al cierre.

## Proveedor para 04

El nodo de planificación usará el Runnable de LangChain `modelo` de `services.proveedor`. Qwen HARD respondió al saludo real. El servidor elige el modelo por ruta y queda por confirmar la versión 3.5. OpenAI Responses usa `gpt-6-luna` con clave oficial local. Se comprobó el selector con respuestas simuladas. Consultar README.md para cambiar DTF_LLM_PROVIDER y recrear agentes. Mantener el diagnóstico /prueba independiente del consumo de IA. El chat 04 debe validar el JSON del plan y resolver aclaraciones.
