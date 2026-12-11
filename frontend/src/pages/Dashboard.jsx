
import {
  FileCheck,
  Blocks,
  ShieldCheck,
  Activity,
  ArrowUpRight,
  Clock,
  CheckCircle2,
} from 'lucide-react'

import StatCard from '../components/StatCard'

const statistics = [
  {
    title: 'Total Ijazah',
    value: '1,248',
    description: 'Total ijazah diterbitkan',
    icon: FileCheck,
    iconColor: 'text-blue-600',
    iconBg: 'bg-blue-50',
  },
  {
    title: 'Total Blok',
    value: '1,249',
    description: 'Blok tersimpan di blockchain',
    icon: Blocks,
    iconColor: 'text-violet-600',
    iconBg: 'bg-violet-50',
  },
  {
    title: 'Blockchain Status',
    value: 'Valid',
    description: 'Integritas blockchain terjaga',
    icon: ShieldCheck,
    iconColor: 'text-emerald-600',
    iconBg: 'bg-emerald-50',
  },
  {
    title: 'Aktivitas',
    value: '86',
    description: 'Aktivitas penerbitan bulan ini',
    icon: Activity,
    iconColor: 'text-orange-600',
    iconBg: 'bg-orange-50',
  },
]

const activities = [
  {
    name: 'Ahmad Rizky Pratama',
    nim: 'H1D022001',
    action: 'Penerbitan ijazah',
    date: '11 Desember 2026',
    status: 'Berhasil',
  },
  {
    name: 'Siti Nurhaliza',
    nim: 'H1D022002',
    action: 'Penerbitan ijazah',
    date: '10 Desember 2026',
    status: 'Berhasil',
  },
  {
    name: 'Budi Santoso',
    nim: 'H1D022003',
    action: 'Verifikasi ijazah',
    date: '10 Desember 2026',
    status: 'Berhasil',
  },
]

export default function Dashboard() {
  return (
    <div className="space-y-8">

      {/* Page Heading */}
      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div>
          <h1 className="text-2xl font-bold text-slate-900">
            Dashboard
          </h1>

          <p className="mt-1 text-sm text-slate-500">
            Ringkasan aktivitas dan kondisi sistem ChainIjazah.
          </p>
        </div>

        <div className="flex items-center gap-2 rounded-lg border border-slate-200 bg-white px-4 py-2 text-sm text-slate-600">
          <Clock size={16} />
          11 Desember 2026
        </div>
      </div>

      {/* Statistics */}
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 xl:grid-cols-4">
        {statistics.map((item) => (
          <StatCard key={item.title} {...item} />
        ))}
      </div>

      {/* Blockchain Status */}
      <div className="rounded-xl border border-emerald-200 bg-emerald-50 p-5">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div className="flex items-center gap-3">
            <div className="rounded-full bg-emerald-100 p-3">
              <ShieldCheck className="text-emerald-600" size={24} />
            </div>

            <div>
              <h3 className="font-semibold text-emerald-900">
                Blockchain Integrity
              </h3>

              <p className="text-sm text-emerald-700">
                Status contoh: seluruh blok telah tervalidasi.
              </p>
            </div>
          </div>

          <span className="flex w-fit items-center gap-2 rounded-full bg-white px-4 py-2 text-sm font-semibold text-emerald-700">
            <CheckCircle2 size={16} />
            Valid (Mock)
          </span>
        </div>
      </div>

      {/* Recent Activities */}
      <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
        <div className="flex items-center justify-between border-b border-slate-200 px-6 py-5">
          <div>
            <h3 className="font-semibold text-slate-900">
              Aktivitas Terbaru
            </h3>

            <p className="mt-1 text-xs text-slate-500">
              Riwayat aktivitas dalam sistem.
            </p>
          </div>

          <button className="flex items-center gap-1 text-sm font-medium text-blue-600 hover:text-blue-700">
            Lihat semua
            <ArrowUpRight size={16} />
          </button>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-50 text-xs uppercase text-slate-500">
              <tr>
                <th className="px-6 py-4 font-semibold">Mahasiswa</th>
                <th className="px-6 py-4 font-semibold">Aktivitas</th>
                <th className="px-6 py-4 font-semibold">Tanggal</th>
                <th className="px-6 py-4 font-semibold">Status</th>
              </tr>
            </thead>

            <tbody className="divide-y divide-slate-100">
              {activities.map((activity) => (
                <tr key={activity.nim} className="hover:bg-slate-50">
                  <td className="px-6 py-4">
                    <p className="font-medium text-slate-800">
                      {activity.name}
                    </p>

                    <p className="mt-1 text-xs text-slate-500">
                      {activity.nim}
                    </p>
                  </td>

                  <td className="px-6 py-4 text-slate-600">
                    {activity.action}
                  </td>

                  <td className="px-6 py-4 text-slate-500">
                    {activity.date}
                  </td>

                  <td className="px-6 py-4">
                    <span className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700">
                      {activity.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

    </div>
  )
}
