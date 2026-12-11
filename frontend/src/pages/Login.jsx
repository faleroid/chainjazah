
import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { GraduationCap, Lock, User } from 'lucide-react'
import { useAuth } from '../contexts/AuthContext'

export default function Login() {
  const navigate = useNavigate()
  const { login } = useAuth()

  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [submitting, setSubmitting] = useState(false)

const handleSubmit = async (e) => {
  e.preventDefault()

  console.log('Tombol login diklik')
  console.log('Username:', username)

  setError('')
  setSubmitting(true)

  try {
    console.log('Mengirim request login...')

    await login(username, password)

    console.log('Login berhasil!')
    navigate('/dashboard', { replace: true })
  } catch (err) {
    console.error('Login error:', err)
    console.error('Response:', err.response?.data)

    setError(
      err.response?.data?.message ||
      err.message ||
      'Login gagal. Periksa username dan password.'
    )
  } finally {
    setSubmitting(false)
  }
}

  return (
    <div className="flex min-h-screen items-center justify-center bg-slate-100 px-4">
      <div className="w-full max-w-md rounded-2xl border border-slate-200 bg-white p-8 shadow-sm">

        <div className="mb-8 text-center">
          <div className="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-xl bg-blue-600 text-white">
            <GraduationCap size={30} />
          </div>

          <h1 className="text-2xl font-bold text-slate-900">
            Chain<span className="text-blue-600">Ijazah</span>
          </h1>

          <p className="mt-2 text-sm text-slate-500">
            Masuk ke panel administrasi
          </p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">

          <div>
            <label className="mb-2 block text-sm font-medium text-slate-700">
              Username
            </label>

            <div className="flex items-center rounded-lg border border-slate-300 px-3 focus-within:border-blue-500">
              <User size={18} className="text-slate-400" />

              <input
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Masukkan username"
                className="w-full bg-transparent px-3 py-3 text-sm outline-none"
                required
              />
            </div>
          </div>

          <div>
            <label className="mb-2 block text-sm font-medium text-slate-700">
              Password
            </label>

            <div className="flex items-center rounded-lg border border-slate-300 px-3 focus-within:border-blue-500">
              <Lock size={18} className="text-slate-400" />

              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Masukkan password"
                className="w-full bg-transparent px-3 py-3 text-sm outline-none"
                required
              />
            </div>
          </div>

          {error && (
            <div className="rounded-lg bg-red-50 p-3 text-sm text-red-600">
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={submitting}
            className="w-full rounded-lg bg-blue-600 py-3 text-sm font-semibold text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-60"
          >
            {submitting ? 'Memproses...' : 'Masuk'}
          </button>

        </form>

        <p className="mt-8 text-center text-xs text-slate-400">
          ChainIjazah — Digital Diploma Verification System
        </p>
      </div>
    </div>
  )
}
