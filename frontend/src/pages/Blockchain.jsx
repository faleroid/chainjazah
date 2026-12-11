import { useEffect, useState } from 'react'
import api from '../services/api'

export default function Blockchain() {
  const [chain, setChain] = useState(null)
  const [error, setError] = useState('')
  const [validating, setValidating] = useState(false)
  const load = async () => {
    try { const { data } = await api.get('/blockchain'); setChain(data); setError('') }
    catch (err) { setError(err.response?.data?.message || 'Gagal memuat blockchain.') }
  }
  useEffect(() => { load() }, [])
  const validate = async () => {
    setValidating(true)
    try { const { data } = await api.post('/blockchain/validate'); setChain(current => ({ ...current, ...data })) }
    catch (err) { setError(err.response?.data?.message || 'Validasi gagal.') }
    finally { setValidating(false) }
  }
  return <section className="space-y-5">
    <div className="flex flex-wrap items-center justify-between gap-3"><h1 className="text-2xl font-bold text-slate-900">Blockchain Explorer</h1><button onClick={validate} disabled={validating} className="rounded bg-blue-600 px-4 py-2 text-white disabled:opacity-60">{validating ? 'Memvalidasi...' : 'Validasi chain'}</button></div>
    {error && <p className="text-red-600">{error}</p>}
    {chain && <><p className={chain.valid ? 'text-emerald-700' : 'text-red-700'}>{chain.total_blocks} blok · {chain.valid ? 'Valid' : 'Tidak valid'}</p><div className="space-y-3">{chain.blocks.map(block => <article key={block.index} className="break-all rounded-xl border bg-white p-4 text-sm"><div className="mb-2 flex justify-between"><strong>Blok #{block.index}</strong><span>{block.status}</span></div><p className="text-slate-500">{new Date(block.timestamp).toLocaleString()}</p><p className="mt-2">Hash: {block.hash}</p><p>Hash sebelumnya: {block.previous_hash}</p><pre className="mt-2 overflow-x-auto rounded bg-slate-50 p-2">{JSON.stringify(block.data, null, 2)}</pre></article>)}</div></>}
  </section>
}
