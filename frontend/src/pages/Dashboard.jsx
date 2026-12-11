import { useEffect, useState } from 'react'
import { FileCheck, Blocks, ShieldCheck, Activity } from 'lucide-react'
import StatCard from '../components/StatCard'
import api from '../services/api'

export default function Dashboard() {
  const [summary, setSummary] = useState(null)
  const [error, setError] = useState('')
  useEffect(() => {
    api.get('/dashboard/summary').then(({ data }) => setSummary(data)).catch(err => setError(err.response?.data?.message || 'Gagal memuat ringkasan.'))
  }, [])
  const cards = summary ? [
    { title: 'Total Ijazah', value: summary.total_certificates, description: 'Ijazah tercatat di blockchain', icon: FileCheck, iconColor: 'text-blue-600', iconBg: 'bg-blue-50' },
    { title: 'Total Blok', value: summary.total_blocks, description: 'Termasuk genesis block', icon: Blocks, iconColor: 'text-violet-600', iconBg: 'bg-violet-50' },
    { title: 'Blockchain', value: summary.blockchain_valid ? 'Valid' : 'Tidak valid', description: 'Hasil pemeriksaan integritas', icon: ShieldCheck, iconColor: 'text-emerald-600', iconBg: 'bg-emerald-50' },
    { title: 'Aktivitas', value: summary.recent_activities.length, description: 'Aktivitas terbaru yang tercatat', icon: Activity, iconColor: 'text-orange-600', iconBg: 'bg-orange-50' },
  ] : []
  return <div className="space-y-8"><div><h1 className="text-2xl font-bold text-slate-900">Dashboard</h1><p className="mt-1 text-sm text-slate-500">Ringkasan aktivitas dan kondisi sistem ChainIjazah.</p></div>
    {error && <p className="text-red-600">{error}</p>}{!summary && !error && <p>Memuat ringkasan...</p>}
    {summary && <><div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">{cards.map(item => <StatCard key={item.title} {...item} />)}</div>
      <section className="overflow-x-auto rounded-xl border bg-white"><div className="border-b p-5"><h2 className="font-semibold">Aktivitas terbaru</h2></div><table className="w-full text-left text-sm"><thead className="bg-slate-50"><tr><th className="p-4">Aktivitas</th><th className="p-4">Keterangan</th><th className="p-4">Waktu</th></tr></thead><tbody>{summary.recent_activities.map((item, index) => <tr key={`${item.created_at}-${index}`} className="border-t"><td className="p-4">{item.action}</td><td className="p-4">{item.description}</td><td className="p-4">{item.created_at}</td></tr>)}{!summary.recent_activities.length && <tr><td colSpan="3" className="p-4 text-slate-500">Belum ada aktivitas.</td></tr>}</tbody></table></section></>}
  </div>
}
