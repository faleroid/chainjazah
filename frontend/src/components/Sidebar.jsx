
import { NavLink } from 'react-router-dom'
import {
  LayoutDashboard,
  FileText,
  Blocks,
  ShieldCheck,
  GraduationCap,
} from 'lucide-react'

const menus = [
  { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
  { name: 'Data Ijazah', path: '/certificates', icon: FileText },
  { name: 'Blockchain', path: '/blockchain', icon: Blocks },
]

export default function Sidebar() {
  return (
    <aside className="sticky top-0 flex h-screen w-64 shrink-0 flex-col self-start border-r border-slate-200 bg-white">
      <div className="flex h-20 items-center gap-3 border-b border-slate-200 px-6">
        <div className="rounded-xl bg-blue-600 p-2 text-white">
          <GraduationCap size={24} />
        </div>
        <div>
          <h1 className="text-lg font-bold text-slate-900">
            Chain<span className="text-blue-600">Ijazah</span>
          </h1>
          <p className="text-xs text-slate-500">Verification System</p>
        </div>
      </div>

      <nav className="flex-1 space-y-2 px-4 py-6">
        <p className="mb-3 px-3 text-xs font-semibold uppercase tracking-wider text-slate-400">
          Main Menu
        </p>

        {menus.map((menu) => {
          const Icon = menu.icon

          return (
            <NavLink
              key={menu.path}
              to={menu.path}
              className={({ isActive }) =>
                `flex items-center gap-3 rounded-lg px-3 py-3 text-sm font-medium transition ${
                  isActive
                    ? 'bg-blue-50 text-blue-700'
                    : 'text-slate-600 hover:bg-slate-100'
                }`
              }
            >
              <Icon size={19} />
              {menu.name}
            </NavLink>
          )
        })}
      </nav>

      <div className="border-t border-slate-200 p-4">
        <NavLink
          to="/verify"
          className="flex items-center gap-3 rounded-lg px-3 py-3 text-sm font-medium text-slate-600 hover:bg-slate-100"
        >
          <ShieldCheck size={19} />
          Verifikasi Publik
        </NavLink>
      </div>
    </aside>
  )
}
