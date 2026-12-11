
import { Navigate, Outlet } from 'react-router-dom'
import { useAuth } from '../contexts/AuthContext'

export default function ProtectedRoute() {
  const { user, loading } = useAuth()

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <p className="text-sm text-slate-500">
          Memeriksa autentikasi...
        </p>
      </div>
    )
  }

  return user
    ? <Outlet />
    : <Navigate to="/login" replace />
}
