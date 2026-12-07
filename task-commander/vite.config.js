import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const workspaceTestBankRoot = path.resolve(__dirname, '..', 'Test_Bank')
const defaultNukeCounterDir = path.resolve(__dirname, '..', '..', 'ThunderOverlay', 'Counter_obs')

function readLocalNukeStats(dir) {
  const recordsPath = path.join(dir, 'nuke_records.json')
  const statePath = path.join(dir, 'state.json')
  const hasRecords = fs.existsSync(recordsPath)
  const hasState = fs.existsSync(statePath)
  if (!hasRecords && !hasState) {
    return {
      available: false,
      dir,
      dailyCounts: {},
      dailyDetails: {},
      totalNukes: 0,
      todayNukes: 0,
      dayKey: null,
      lastNukeTimestamp: null,
      recordCount: 0,
      updatedAt: new Date().toISOString(),
    }
  }
  let records = []
  let state = {}
  try {
    if (hasRecords) {
      const parsed = JSON.parse(fs.readFileSync(recordsPath, 'utf-8'))
      if (Array.isArray(parsed)) records = parsed
    }
  } catch {}
  try {
    if (hasState) {
      state = JSON.parse(fs.readFileSync(statePath, 'utf-8')) || {}
    }
  } catch {}

  const dailyCounts = {}
  const dailyDetails = {}
  let maxTotal = 0
  let lastTs = null
  for (const entry of records) {
    if (!entry || typeof entry !== 'object') continue
    const date = typeof entry.date === 'string' && /^\d{4}-\d{2}-\d{2}/.test(entry.date)
      ? entry.date.slice(0, 10)
      : (typeof entry.timestamp === 'string' && /^\d{4}-\d{2}-\d{2}/.test(entry.timestamp) ? entry.timestamp.slice(0, 10) : null)
    if (!date) continue
    dailyCounts[date] = (dailyCounts[date] || 0) + 1
    if (!dailyDetails[date]) dailyDetails[date] = []
    const totalNum = Number(entry.totalNukes) || 0
    if (totalNum > maxTotal) maxTotal = totalNum
    if (entry.timestamp && (!lastTs || String(entry.timestamp) > String(lastTs))) lastTs = String(entry.timestamp)
    const msg = String(entry.msg || '')
    const vm = msg.match(/\(([^)]+)\)\s+used nuclear weapons/i) || msg.match(/\(([^)]+)\)/)
    dailyDetails[date].push({
      time: typeof entry.time === 'string' ? entry.time : (typeof entry.timestamp === 'string' ? entry.timestamp.slice(11, 19) : ''),
      vehicle: vm ? vm[1].trim() : '',
      totalNukes: totalNum || null,
    })
  }
  const dayKey = typeof state.dayKey === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(state.dayKey) ? state.dayKey : null
  const stateToday = Number(state.todayNukes) || 0
  if (dayKey && stateToday > 0) {
    dailyCounts[dayKey] = Math.max(dailyCounts[dayKey] || 0, stateToday)
  }
  const now = new Date()
  const todayKey = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')}`
  return {
    available: true,
    dir,
    dailyCounts,
    dailyDetails,
    totalNukes: Math.max(Number(state.totalNukes) || 0, maxTotal, records.length),
    todayNukes: Number(dailyCounts[todayKey]) || 0,
    dayKey,
    lastNukeTimestamp: state.lastNukeTimestamp || lastTs || null,
    recordCount: records.length,
    updatedAt: new Date().toISOString(),
  }
}

function workspaceBankDevPlugin() {
  return {
    name: 'workspace-test-bank-dev-server',
    configureServer(server) {
      server.middlewares.use('/__local/nuke-stats', (req, res, next) => {
        if (req.method !== 'GET' && req.method !== 'HEAD') return next()
        try {
          const payload = readLocalNukeStats(defaultNukeCounterDir)
          res.setHeader('Content-Type', 'application/json; charset=utf-8')
          res.setHeader('Cache-Control', 'no-store')
          res.end(JSON.stringify(payload))
        } catch (err) {
          res.statusCode = 500
          res.end(JSON.stringify({ available: false, error: err?.message || 'Error' }))
        }
      })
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
