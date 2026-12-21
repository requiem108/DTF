<script setup>
import { computed, ref } from 'vue'

const props = defineProps({ tabla: Object, registros: Array, titulo: String })
const filtros = ref({})
const campo = ref('')
const ascendente = ref(true)
const pagina = ref(1)
const limite = ref(10)
const normalizar = texto => String(texto).toLowerCase().normalize('NFD').replace(/\p{M}/gu, '')
const moneda = new Intl.NumberFormat('es-MX', { style: 'currency', currency: 'MXN' })

function ordenar(clave) {
  ascendente.value = campo.value !== clave || !ascendente.value
  campo.value = clave
  pagina.value = 1
}

const resultados = computed(() => {
  const activos = props.tabla.columnas.filter(c => c.filtro && filtros.value[c.campo_nombre]?.trim())
  const lista = props.registros.filter(r => activos.every(c => {
    const valor = filtros.value[c.campo_nombre].trim()
    return c.type === 'number'
      ? Number(r[c.campo_nombre]) === Number(valor.replace(',', '.'))
      : normalizar(r[c.campo_nombre]).includes(normalizar(valor))
  }))
  if (campo.value) lista.sort((a, b) => {
    const x = a[campo.value], y = b[campo.value]
    const comparacion = typeof x === 'number' ? x - y : x.localeCompare(y, 'es')
    return ascendente.value ? comparacion : -comparacion
  })
  return lista
})
const paginas = computed(() => Math.max(1, Math.ceil(resultados.value.length / limite.value)))
const visibles = computed(() => resultados.value.slice((pagina.value - 1) * limite.value, pagina.value * limite.value))
</script>

<template>
  <div>
    <div class="desplazable">
      <table :aria-label="titulo">
        <thead><tr>
          <th v-for="c in tabla.columnas" :key="c.campo_nombre" scope="col"
            :aria-sort="campo === c.campo_nombre ? (ascendente ? 'ascending' : 'descending') : undefined">
            <button v-if="c.ordenable" @click="ordenar(c.campo_nombre)">
              {{ c.titulo }} <span aria-hidden="true">{{ campo !== c.campo_nombre ? '↕' : ascendente ? '↑' : '↓' }}</span>
            </button>
            <template v-else>{{ c.titulo }}</template>
            <input v-if="c.filtro" v-model="filtros[c.campo_nombre]" type="search"
              :aria-label="'Filtrar por ' + c.titulo" :inputmode="c.type === 'number' ? 'decimal' : 'search'"
              :placeholder="c.type === 'number' ? 'Valor exacto' : 'Buscar…'" @input="pagina = 1">
          </th>
        </tr></thead>
        <tbody>
          <tr v-for="(r, i) in visibles" :key="i">
            <td v-for="(celda, j) in tabla.filas" :key="tabla.columnas[j].campo_nombre">
              <template v-if="celda.type === 'label'">
                {{ tabla.columnas[j].campo_nombre === 'importe' ? moneda.format(r.importe) : r[tabla.columnas[j].campo_nombre] }}
              </template>
            </td>
          </tr>
          <tr v-if="!visibles.length"><td :colspan="tabla.columnas.length">Sin coincidencias. Prueba con otro filtro.</td></tr>
        </tbody>
      </table>
    </div>
    <div class="controles">
      <span role="status">{{ resultados.length }} de {{ registros.length }} productos</span>
      <button v-if="Object.values(filtros).some(Boolean)" @click="filtros = {}; pagina = 1">Limpiar filtros</button>
      <label>Por página
        <select v-model.number="limite" @change="pagina = 1">
          <option v-for="n in [2, 5, 10]" :key="n">{{ n }}</option>
        </select>
      </label>
      <button :disabled="pagina === 1" @click="pagina--">Anterior</button>
      <span>{{ pagina }} / {{ paginas }}</span>
      <button :disabled="pagina >= paginas" @click="pagina++">Siguiente</button>
    </div>
  </div>
</template>

<style scoped>
.controles{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:18px;font-size:14px;color:var(--muted)}
label{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
input{display:block;margin-top:8px;width:100%;min-width:125px;text-align:inherit;font-size:14px;box-sizing:border-box}
[role=status]{margin-right:auto}
button:disabled{opacity:.55;cursor:default}
.desplazable{overflow:auto;margin-top:18px;border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}
th,td{text-align:right;padding:12px 16px;white-space:nowrap}
th{background:#f5f7fc;color:#485a78;font-size:14px}
td{border-top:1px solid #e9edf6}
th:first-child,td:first-child{text-align:left}
td:last-child{font-weight:600}
tbody tr:hover{background:#fff9f3}
th button{background:transparent;padding:0;border:none}
[aria-sort] button{color:var(--accent)}
@media(max-width:600px){th,td{padding:10px 8px;font-size:13px}.controles{gap:6px}.controles button{padding:7px}}
</style>
