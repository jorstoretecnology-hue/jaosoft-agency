import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// ✅ PLANTILLA BASE JAOSOFT - ESM ONLY
export default defineConfig({
  root: './',
  publicDir: 'public',
  build: {
    outDir: 'dist',
    rollupOptions: {
      input: './index.html'
    }
  },
  plugins: [vue()],
  server: {
    port: 3000,
    host: true
  }
})