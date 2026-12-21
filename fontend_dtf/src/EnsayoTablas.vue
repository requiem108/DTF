<script setup>
import { ref, reactive } from 'vue'
import { definirReportes } from './reportes.js'
import TablaLectura from './TablaLectura.vue'

// Una solicitud ficticia por navegador. La fecha se fija al crearla.
const props = defineProps({ sesion: Object, resumen: Object })
const ejemplos = definirReportes(props.resumen)
const clave = 'dtf.reporte.' + props.sesion.usuario_id
const hoy = new Date()
const fecha = [hoy.getFullYear(), hoy.getMonth()+1, hoy.getDate()].map(n => String(n).padStart(2,'0')).join('-')
const nombre = ref(localStorage.getItem(clave) || 'Reporte ' + fecha)
localStorage.setItem(clave, nombre.value)
const abierta = ref(true)
const editando = ref(false)
const borrador = ref('')
function guardar() {
  if (!borrador.value.trim()) return
  nombre.value = borrador.value.trim()
  localStorage.setItem(clave, nombre.value)
  editando.value = false
}

const activa = ref(ejemplos[0].tabla.id_tabla)
const visitadas = reactive(new Set([activa.value]))
function mostrar(id) {
  visitadas.add(id)
  activa.value = id
}
const ventas = ejemplos[0].registros.reduce((s,r) => s + r.importe, 0)
const faltantes = ejemplos[1].registros.reduce((s,r) => s + r.faltante, 0)
</script>
<template>
  <div class="informes">
    <aside>
      <h2>Reportes</h2>
      <form v-if="editando" @submit.prevent="guardar" @keydown.esc="editando = false">
        <input v-model="borrador" aria-label="Nombre del reporte" maxlength="60" required>
        <div class="acciones"><button :disabled="!borrador.trim()">Guardar</button>
        <button type="button" @click="editando = false">Cancelar</button></div>
      </form>
      <div v-else class="acciones">
        <button :aria-expanded="abierta" @click="abierta = !abierta">
          <svg width="19" height="19" viewBox="0 0 24 24" fill="#ffe5c2" stroke="#ad4105" stroke-width="1.6" aria-hidden="true"><path d="M2 5h8l2 3h10v12H2Z"/></svg>
          {{ nombre }} {{ abierta ? '⌄' : '›' }}
        </button>
        <button title="Renombrar" aria-label="Renombrar" @click="borrador = nombre; editando = true">✎</button>
      </div>
      <div v-show="abierta" class="hijos">
      <button v-for="{ tabla, titulo } in ejemplos" :key="tabla.id_tabla"
        :aria-pressed="activa === tabla.id_tabla" @click="mostrar(tabla.id_tabla)">
        <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">
          <path v-if="tabla.nombre_tabla === 'ventas'" d="M3 3v18h18M8 16v-5m5 5V5m5 11V8"/>
          <path v-else d="m12 2 10 5v10l-10 5-10-5V7zM2 7l10 5 10-5M12 12v10M7 4.5l10 5"/>
        </svg>
        {{ titulo.split(' · ')[0] }}
      </button>
      </div>
    </aside>
    <template v-for="{ tabla, titulo, registros } in ejemplos" :key="tabla.id_tabla">
      <article v-if="visitadas.has(tabla.id_tabla)" v-show="activa === tabla.id_tabla">
        <div class="bar">
          <div><h2>{{ tabla.nombre_tabla === 'ventas' ? 'Ventas por producto' : 'Productos bajo el mínimo' }}</h2>
          <p>{{ titulo.split(' · ')[1] }}</p></div>
          <strong>{{ tabla.nombre_tabla === 'ventas' ? '$' + ventas.toLocaleString('es-MX') + ' MXN' : faltantes + ' unidades' }}
            <span>Total del reporte</span>
          </strong>
        </div>
        <TablaLectura :tabla="tabla" :titulo="titulo" :registros="registros" />
        <footer>Tienda {{ sesion.tienda }} · Datos ficticios</footer>
      </article>
    </template>
  </div>
</template>
<style scoped>
.informes{display:grid;grid-template-columns:300px minmax(0,1fr);gap:22px;align-items:start;margin-top:28px}
aside{padding:16px}
aside h2{font-size:17px;margin:2px 10px 12px}
button{display:flex;align-items:center;gap:12px;border:0;width:100%;padding:12px;color:var(--muted)}
button[aria-pressed=true]{color:var(--accent);background:var(--soft)}
strong{font-size:24px;letter-spacing:-.7px;text-align:right}
span,footer{display:block;font-size:13px;color:var(--muted);font-weight:400;letter-spacing:0}
p:first-letter{text-transform:uppercase}
footer{border-top:1px solid var(--line);margin-top:16px;padding-top:14px}
@media(max-width:800px){.informes{grid-template-columns:1fr;gap:12px}aside{padding:10px}aside h2{display:none}button{justify-content:center;padding:10px 4px;gap:6px}strong{text-align:left}}
.acciones{display:flex;align-items:center}
.acciones button{width:auto;gap:6px;padding:8px;font-size:14px;overflow-wrap:anywhere;text-align:left}
.acciones button:last-child{margin-left:auto}
svg{flex-shrink:0}
.hijos{margin:6px 0 0 16px;border-left:1px solid var(--line);padding-left:6px}
form input{width:100%;box-sizing:border-box}
</style>
