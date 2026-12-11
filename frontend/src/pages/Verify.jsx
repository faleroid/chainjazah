import { useState } from 'react'
import api from '../services/api'

export default function Verify() {
  const [file, setFile] = useState(null)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const submit = async event => {
    event.preventDefault()
    setResult(null)
    setError('')
    const body = new FormData()
    body.append('file', file)
    setLoading(true)
    try { const { data } = await api.post('/verify', body); setResult(data) }
    catch (err) { setError(err.response?.data?.reason || err.response?.data?.message || 'Verifikasi gagal.') }
    finally { setLoading(false) }
  }
  return <main className="mx-auto max-w-2xl space-y-6 p-8"><h1 className="text-2xl font-bold">Verifikasi Ijazah</h1><form onSubmit={submit} className="space-y-4 rounded-xl border bg-white p-6"><label className="block text-sm">Pilih file ijazah PDF<input required type="file" accept="application/pdf,.pdf" onChange={event => setFile(event.target.files[0])} className="mt-2 block w-full" /></label><button disabled={loading} className="rounded bg-blue-600 px-4 py-2 text-white disabled:opacity-60">{loading ? 'Memeriksa...' : 'Verifikasi'}</button></form>{error && <p className="rounded bg-red-50 p-4 text-red-700">{error}</p>}{result && <section className="rounded-xl border bg-white p-6"><h2 className="text-xl font-semibold">{result.status}</h2><p className="mt-2">{result.message}</p>{result.certificate && <dl className="mt-4 grid grid-cols-2 gap-3 text-sm">{Object.entries(result.certificate).map(([key, value]) => <div key={key}><dt className="text-slate-500">{key.replaceAll('_', ' ')}</dt><dd className="font-medium">{value}</dd></div>)}</dl>}</section>}</main>
}
