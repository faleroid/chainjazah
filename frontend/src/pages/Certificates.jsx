import { useEffect, useState } from 'react'
import api from '../services/api'

const fields = [
  ['nama', 'Nama'], ['nim', 'NIM'], ['prodi', 'Program studi'],
  ['tanggal_lulus', 'Tanggal lulus'], ['nomor_ijazah', 'Nomor ijazah'],
]

export default function Certificates() {
  const [certificates, setCertificates] = useState([])
  const [form, setForm] = useState({})
  const [file, setFile] = useState(null)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(true)

  const loadCertificates = async () => {
    try {
      const { data } = await api.get('/certificates')
      setCertificates(data.certificates)
      setError('')
    } catch (err) {
      setError(err.response?.data?.message || 'Gagal memuat data ijazah.')
    } finally { setLoading(false) }
  }

  useEffect(() => { loadCertificates() }, [])

  const submit = async (event) => {
    event.preventDefault()
    setMessage('')
    setError('')
    const body = new FormData()
    Object.entries(form).forEach(([key, value]) => body.append(key, value))
    if (file) body.append('file', file)
    try {
      const { data } = await api.post('/certificates', body)
      setMessage(data.message)
      setForm({})
      setFile(null)
      event.target.reset()
      await loadCertificates()
    } catch (err) { setError(err.response?.data?.message || 'Gagal menerbitkan ijazah.') }
  }

  return <section className="space-y-6">
    <h1 className="text-2xl font-bold text-slate-900">Data Ijazah</h1>
    <form onSubmit={submit} className="grid gap-4 rounded-xl border bg-white p-6 sm:grid-cols-2">
      {fields.map(([name, label]) => <label key={name} className="space-y-1 text-sm text-slate-700">{label}
        <input required type={name === 'tanggal_lulus' ? 'date' : 'text'} value={form[name] || ''} onChange={e => setForm({ ...form, [name]: e.target.value })} className="w-full rounded border p-2" />
      </label>)}
      <label className="space-y-1 text-sm text-slate-700">File PDF
        <input required type="file" accept="application/pdf,.pdf" onChange={e => setFile(e.target.files[0])} className="block w-full p-2" />
      </label>
      <button className="rounded bg-blue-600 px-4 py-2 font-medium text-white">Terbitkan ijazah</button>
      {message && <p className="text-emerald-700">{message}</p>}{error && <p className="text-red-600">{error}</p>}
    </form>
    {loading ? <p>Memuat data...</p> : <div className="overflow-x-auto rounded-xl border bg-white"><table className="w-full text-left text-sm"><thead><tr className="bg-slate-50"><th className="p-3">Nomor ijazah</th><th className="p-3">Program studi</th><th className="p-3">Tanggal lulus</th><th className="p-3">Blok</th></tr></thead><tbody>{certificates.map(item => <tr key={item.block_hash} className="border-t"><td className="p-3">{item.nomor_ijazah}</td><td className="p-3">{item.prodi}</td><td className="p-3">{item.tanggal_lulus}</td><td className="p-3">{item.block_index}</td></tr>)}{!certificates.length && <tr><td className="p-3 text-slate-500" colSpan="4">Belum ada ijazah.</td></tr>}</tbody></table></div>}
  </section>
}
