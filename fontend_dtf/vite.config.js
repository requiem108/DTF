import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
const { CODESPACE_NAME: name, GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN: domain, DTF_API_TARGET: target } = process.env
const previewHost = name && domain ? `${name}-5173.${domain}` : null
export default defineConfig({
  plugins: [vue()],
  server: {
    watch: { usePolling: process.env.DTF_POLL === 'true', interval: 350 },
    allowedHosts: previewHost ? [previewHost] : [],
    hmr: previewHost ? { protocol: 'wss', host: previewHost, clientPort: 443 } : undefined,
    proxy: { '/api': { target: target || 'http://localhost:8000' } }
  }
})
