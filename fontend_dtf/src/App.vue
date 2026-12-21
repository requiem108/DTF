<script setup>
import {onMounted, ref, defineAsyncComponent} from 'vue'
const desarrollo = import.meta.env.DEV
const EnsayoTablas = desarrollo ? defineAsyncComponent(() => import('./EnsayoTablas.vue')) : null
const rows = ref([])
const resultado = ref('')
async function probarAgente() {
  resultado.value = 'Ejecutando…'
  try {
    const res = await fetch('/api/agentes/prueba')
    if (!res.ok) throw new Error()
    resultado.value = (await res.json()).mensaje
  } catch {
    resultado.value = 'No se pudo contactar al agente.'
  }
}
const state = ref('Cargando…')
async function cargar() {
  state.value = 'Cargando…'
  try {
    const res = await fetch('/api/proyectos')
    if (!res.ok) throw new Error()
    rows.value = await res.json()
    state.value = 'API y base de datos conectadas'
  } catch {
    rows.value = []
    state.value = 'No se pudo consultar la API. Revisa Docker y vuelve a intentar.'
  }
}
onMounted(cargar)
</script>
<template>
  <header><div class="wrap">
    <strong><svg viewBox="0 0 32 32" width="34" aria-hidden="true"><path fill="#5046ee" d="M0 22 16 13 32 22 16 31Z"/><path fill="#9994ff" d="M0 16 16 7 32 16 16 25Z"/><path fill="#5046ee" d="M0 10 16 1 32 10 16 19Z"/></svg>Ensamble <b>Digital</b></strong>
    <span class="tienda">Tienda Centro</span><span class="avatar">ED</span>
  </div></header>
  <main class="wrap">
    <template v-if="desarrollo">
      <small>Ensamble Insight</small>
      <div class="bar"><h1>Ventas e inventario</h1><span class="demo">Modo demo</span></div>
      <p>Consulta las ventas de noviembre de 2026 y los productos que necesitan reposición.</p>
      <EnsayoTablas />
    </template>
    <details :open="!desarrollo">
      <summary>Panel de proyectos</summary>
      <div class="bar"><span role="status">{{ state }}</span><button @click="cargar">Actualizar</button></div>
      <section aria-label="Proyectos de ejemplo">
        <article v-for="p in rows" :key="p.id"><h2>{{ p.nombre }}</h2><p>{{ p.descripcion }}</p><strong>{{ p.estado }}</strong></article>
      </section>
    </details>
    <div v-if="desarrollo" class="bar prueba">
      <button @click="probarAgente">Probar LangGraph</button>
      <span role="status">{{ resultado }}</span>
    </div>
  </main>
</template>
<style>
:root{font:15px/1.5 "Segoe UI",Arial,sans-serif;color:#162443;background:#f6f7fb;--line:#dfe5f1;--muted:#576886;--accent:#b74305;--soft:#fff0df}
body{margin:0}
.wrap{width:min(1160px,92%);margin:auto}
header{background:white;border-bottom:1px solid var(--line)}
header .wrap,header strong,.bar{display:flex;align-items:center;gap:16px}
header .wrap{height:72px}
header strong{gap:5px;font-size:20px;letter-spacing:-.7px;margin-right:auto}
header svg{margin-right:5px}
header b{color:#5448ff}
.avatar,.demo{border-radius:30px;font-size:13px;font-weight:600}
.avatar{background:#202c4b;color:white;padding:10px}
.demo{background:#def6ee;color:#006d59;padding:5px 12px;white-space:nowrap}
.demo:before{content:"";display:inline-block;background:#09af85;width:7px;height:7px;border-radius:50%;margin-right:8px}
main.wrap{padding:38px 0}
small{color:var(--accent);text-transform:uppercase;letter-spacing:1.8px;font-size:11px;font-weight:700}
.bar{justify-content:space-between;flex-wrap:wrap}
h1,h2,p{margin:0}
h1{font-size:clamp(30px,4vw,42px);letter-spacing:-1.6px;line-height:1.2;margin:7px 0}
h2{font-size:21px;letter-spacing:-.6px}
p,.tienda,.prueba{color:var(--muted)}
button,input,select{font:inherit;color:inherit;background:white;border:1px solid #d5deed;border-radius:9px;padding:8px 12px}
button,summary{cursor:pointer;font-weight:600}
button:hover:enabled{background:#f0f3fa}
:focus-visible{outline:3px solid #554bff;outline-offset:2px}
article,aside{background:white;border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:0 4px 14px #23395c06;min-width:0}
details{margin:24px 0 12px;border-top:1px solid var(--line);padding-top:16px;color:var(--muted)}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px;margin-top:16px}
@media(max-width:600px){.tienda{display:none}main.wrap{padding:22px 0}.bar{gap:8px}article,aside{padding:14px}}
</style>
