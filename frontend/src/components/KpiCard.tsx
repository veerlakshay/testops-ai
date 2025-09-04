import React from 'react'

export const KpiCard: React.FC<{ title: string; value: string; hint?: string }> = ({ title, value, hint }) => (
  <div className="rounded-lg border bg-white dark:bg-gray-800 p-4 shadow-sm">
    <div className="text-sm text-gray-500">{title}</div>
    <div className="text-2xl font-semibold">{value}</div>
    {hint && <div className="text-xs text-gray-400 mt-1">{hint}</div>}
  </div>
)

