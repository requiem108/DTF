<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import EnsayoTablas from './EnsayoTablas.vue'

const sesion = ref(null)
const resumen = ref(null)
const correo = ref('')
const clave = ref('')
const ocupado = ref(false)
const iniciado = ref(false)
const error = ref('')
const resultado = ref('')
const cambios = new BroadcastChannel('dtf-acceso')
let temporizador
let revalidar = false

function limpiar() {
  clearTimeout(temporizador)
  sesion.value = null
  resumen.value = null
  resultado.value = ''
}
async function api(ruta, opciones) {
  return fetch('/api/' + ruta, { cache: 'no-store', ...opciones })
}
async function consultarSesion() {
  if (ocupado.value) {
    revalidar = true
    limpiar()
    return
  }
  await ejecutar(async () => {
    limpiar()
    await cargar()
  })
}
async function cargar() {
  const actual = await api('acceso/sesion')
  if (actual.status === 401) return
  if (!actual.ok) throw new Error('No se pudo consultar la sesión.')
  const identidad = await actual.json()
  const respuesta = await api('tienda/resumen')
  if (respuesta.status === 401) return
  sesion.value = identidad
  temporizador = setTimeout(limpiar, Math.min(2147483647, Math.max(0, Date.parse(identidad.vence_en) - Date.now())))
  if (!respuesta.ok) throw new Error('No se pudieron cargar los reportes de tu tienda.')
  const datos = await respuesta.json()
  if (datos.usuario_id !== identidad.usuario_id) {
    limpiar()
    throw new Error('Cambió la sesión. Vuelve a entrar.')
  }
  resumen.value = datos
}
async function ejecutar(accion) {
  ocupado.value = true
  error.value = ''
  try {
    await accion()
  } catch (fallo) {
    error.value = fallo instanceof TypeError ? 'No se pudo conectar con DTF.' : fallo.message
  } finally {
    iniciado.value = true
    ocupado.value = false
    if (revalidar) {
      revalidar = false
      await consultarSesion()
    }
  }
}
async function entrar() {
  await ejecutar(async () => {
    const respuesta = await api('acceso/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'X-DTF-CSRF': '1' },
      body: JSON.stringify({ correo: correo.value, clave: clave.value }),
    })
    clave.value = ''
    if (respuesta.status === 401) throw new Error('Correo o contraseña incorrectos.')
    if (!respuesta.ok) throw new Error('No se pudo iniciar sesión.')
    cambios.postMessage('sesion')
    await cargar()
  })
}
async function salir() {
  await ejecutar(async () => {
    const respuesta = await api('acceso/logout', { method: 'POST', headers: { 'X-DTF-CSRF': '1' } })
    if (!respuesta.ok) throw new Error('No se pudo cerrar la sesión. Intenta de nuevo.')
    limpiar()
    correo.value = ''
    cambios.postMessage('sesion')
  })
}
async function probarAgente() {
  await ejecutar(async () => {
    const respuesta = await api('agentes/prueba')
    if (respuesta.status === 401) return limpiar()
    if (!respuesta.ok) throw new Error('No se pudo contactar al agente.')
    resultado.value = (await respuesta.json()).mensaje
  })
}
function restaurar(evento) {
  if (evento.persisted) consultarSesion()
}
onMounted(() => {
  consultarSesion()
  cambios.addEventListener('message', consultarSesion)
  window.addEventListener('pageshow', restaurar)
})
onUnmounted(() => {
  clearTimeout(temporizador)
  cambios.close()
  window.removeEventListener('pageshow', restaurar)
})
</script>
<template>
  <header><div class="wrap">
    <strong class="marca"><svg viewBox="0 0 32 32" width="34" aria-hidden="true"><path fill="#5046ee" d="M0 22 16 13 32 22 16 31Z"/><path fill="#9994ff" d="M0 16 16 7 32 16 16 25Z"/><path fill="#5046ee" d="M0 10 16 1 32 10 16 19Z"/></svg>Ensamble <b>Digital</b></strong>
    <template v-if="sesion">
      <div class="identidad"><strong>{{ sesion.nombre }}</strong><span>Tienda {{ sesion.tienda }}</span></div>
      <button :disabled="ocupado" @click="salir">Salir</button>
    </template>
  </div></header>
  <main class="wrap">
    <p v-if="!iniciado" role="status">Consultando sesión…</p>
    <article v-else-if="!sesion" class="login">
      <div class="arte" aria-hidden="true">
        <svg viewBox="0 0 300 250" fill="none">
          <path d="m20 180 130 54 130-54-130-54Z" fill="white"/>
          <path d="M20 180v12l130 54 130-54v-12l-130 54Z" fill="#ffd5b2"/>
          <path d="M65 145h38v42H65zm66-41h38v83h-38zm66-36h38v119h-38z" fill="currentColor"/>
          <path d="m57 116 52-42 48 4 68-55m-36 0h36v36" stroke="#b74305" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </div>
      <div>
        <small>Ensamble Insight</small>
        <h1>Inicia sesión</h1>
        <p>Accede a los reportes de tu tienda.</p>
        <form @submit.prevent="entrar">
          <label for="correo">Correo electrónico</label>
          <input id="correo" v-model="correo" type="email" autocomplete="username" maxlength="254" required>
          <label for="clave">Contraseña</label>
          <input id="clave" v-model="clave" type="password" autocomplete="current-password" maxlength="256" required>
          <button :disabled="ocupado">{{ ocupado ? 'Ingresando…' : 'Entrar →' }}</button>
        </form>
        <p v-if="error" class="error" role="alert">{{ error }}</p>
      </div>
    </article>
    <template v-else>
      <small>Ensamble Insight</small>
      <div class="bar"><h1>Ventas e inventario</h1><span class="demo">Modo demo</span></div>
      <p>Consulta las ventas de noviembre de 2026 y los productos que necesitan reposición.</p>
      <EnsayoTablas v-if="resumen" :key="sesion.usuario_id" :sesion="sesion" :resumen="resumen" />
      <button v-else :disabled="ocupado" @click="consultarSesion">Reintentar reportes</button>
      <p v-if="error" class="error" role="alert">{{ error }}</p>
      <div v-if="resumen" class="bar controles">
        <button :disabled="ocupado" @click="probarAgente">Probar LangGraph</button>
        <span role="status">{{ resultado }}</span>
      </div>
    </template>
  </main>
</template>
<style>
:root{font:15px/1.5 "Segoe UI",Arial,sans-serif;color:#162443;background:#f6f7fb;--line:#dfe5f1;--muted:#576886;--accent:#b74305;--soft:#fff0df}
body{margin:0}
.wrap{width:min(1160px,92%);margin:auto}
header{background:white;border-bottom:1px solid var(--line)}
header .wrap,header .marca,.bar{display:flex;align-items:center;gap:16px}
header .wrap{height:72px}
header .marca{gap:5px;font-size:20px;letter-spacing:-.7px;margin-right:auto}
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
:root{--login-panel:#fff0df;--login-button:#a73907;--login-highlight:#f77b2c}
header .wrap{height:auto;min-height:72px;flex-wrap:wrap;padding:8px 0;box-sizing:border-box}
.identidad{text-align:right;color:var(--muted)}
.identidad span{display:block;font-size:12px}
.login{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,6vw,84px);align-items:center;padding:clamp(24px,5vw,68px);margin:clamp(4px,5vh,48px) auto;max-width:930px}
.arte{min-width:0;display:grid;place-items:center;background:var(--login-panel);border-radius:20px;aspect-ratio:1}
.arte svg{width:80%;height:auto;color:var(--login-highlight)}
.login form{display:grid;gap:8px;margin-top:24px}
.login label{font-weight:600}
.login input{margin-bottom:8px;min-width:0}
.login button{background:var(--login-button);color:white;border-color:transparent}
.login button:hover:enabled{background:#862d06}
.error{color:#a02321;margin-top:10px}
.controles{margin-top:22px}
@media(max-width:690px){.login{grid-template-columns:1fr}.arte{display:none}}
</style>
