
import { Outlet } from 'react-router-dom'
import { Bell, UserCircle } from 'lucide-react'
import Sidebar from '../components/Sidebar'

export default function AdminLayout() {
  return (
    <div className="flex min-h-screen bg-slate-50">
      <Sidebar />

      <div className="flex min-w-0 flex-1 flex-col">
        <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-white px-8">
          <div>
            <h2 className="font-semibold text-slate-800">
              Admin Panel
            </h2>
            <p className="text-xs text-slate-500">
              Digital Diploma Verification System
            </p>
          </div>

          <div className="flex items-center gap-5">
            <button className="text-slate-500 hover:text-blue-600">
              <Bell size={20} />
            </button>
            <div className="flex items-center gap-2">
              <UserCircle size={30} className="text-slate-500" />
              <span className="text-sm font-medium text-slate-700">
                Administrator
              </span>
            </div>
          </div>
        </header>

        <main className="flex-1 p-8">
          <Outlet />
        </main>
      </div>
    </div>
  )
}
