import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      // Proxy for direct Elasticsearch access
      '/es': {
        target: 'https://localhost:9200',
        changeOrigin: true,
        secure: false,
         headers: {
          Authorization: 'Basic ' + Buffer.from('elastic:m-ZK=ZNpDxvXtkf0exiE').toString('base64'),
        },
        rewrite: (path) => path.replace(/^\/es/, ''),
      },
    },
  },
})

