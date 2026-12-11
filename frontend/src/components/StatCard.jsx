
export default function StatCard({
  title,
  value,
  description,
  icon: Icon,
  iconColor,
  iconBg,
}) {
  return (
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-sm font-medium text-slate-500">
            {title}
          </p>

          <h2 className="mt-3 text-3xl font-bold text-slate-900">
            {value}
          </h2>

          <p className="mt-2 text-xs text-slate-500">
            {description}
          </p>
        </div>

        <div className={`rounded-xl p-3 ${iconBg}`}>
          <Icon size={23} className={iconColor} />
        </div>
      </div>
    </div>
  )
}
