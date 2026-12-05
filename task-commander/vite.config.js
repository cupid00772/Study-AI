import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const workspaceTestBankRoot = path.resolve(__dirname, '..', 'Test_Bank')

function workspaceBankDevPlugin() {
  return {
    name: 'workspace-test-bank-dev-server',
    configureServer(server) {
      server.middlewares.use('/__workspace/Test_Bank/', (req, res, next) => {
        if (req.method !== 'GET' && req.method !== 'HEAD') return next()
        try {
          const rawUrl = decodeURIComponent(String(req.url || '').split('?')[0])
          const rel = rawUrl.replace(/^\/+/, '')
          const full = path.resolve(workspaceTestBankRoot, rel)
          if (full !== workspaceTestBankRoot && !full.startsWith(`${workspaceTestBankRoot}${path.sep}`)) {
            res.statusCode = 403
            res.end('Forbidden')
            return
          }
          if (!fs.existsSync(full) || !fs.statSync(full).isFile()) {
            res.statusCode = 404
            res.end('Not Found')
            return
          }
          const ext = path.extname(full).toLowerCase()
          if (ext === '.json') res.setHeader('Content-Type', 'application/json; charset=utf-8')
          else if (ext === '.md') res.setHeader('Content-Type', 'text/markdown; charset=utf-8')
          else res.setHeader('Content-Type', 'text/plain; charset=utf-8')
          fs.createReadStream(full).pipe(res)
        } catch (err) {
          res.statusCode = 500
          res.end(err?.message || 'Error')
        }
      })
    },
  }
}

// https://vite.dev/config/
export default defineConfig({
  base: './',
  plugins: [react(), workspaceBankDevPlugin()],
  build: {
    rolldownOptions: {
      output: {
        codeSplitting: {
          groups: [
            {
              name: 'vite-preload-helper',
              priority: 20,
              test: (id) => id.includes('preload-helper'),
            },
            {
              name: 'mermaid-core',
              priority: 10,
              test: (id) => {
                const normalized = id.replace(/\\/g, '/');
                if (normalized.includes('/node_modules/mermaid/dist/mermaid.core.mjs')) return true;
                if (normalized.includes('/node_modules/dagre-d3-es/')) return true;
                if (
                  normalized.includes('/node_modules/mermaid/dist/chunks/mermaid.core/') &&
                  /\/(flowDiagram-|dagre-|stateDiagram-v2-|mindmap-definition-)/.test(normalized)
                ) {
                  return true;
                }
                return false;
              },
            },
          ],
        },
      },
    },
  },
})
