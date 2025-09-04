import React from 'react'
import { useQuery } from '@tanstack/react-query'
import { api } from '@/api/client'
import { KpiCard } from '@/components/KpiCard'
import { StatusBadge } from '@/components/StatusBadge'

export const Dashboard: React.FC = () => {
  const { data: runs } = useQuery({ queryKey: ['runs'], queryFn: async () => (await api.get('/api/v1/runs')).data })

  const passed = runs?.filter((r: any) => r.status === 'passed').length ?? 0
  const failed = runs?.filter((r: any) => r.status === 'failed').length ?? 0

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-semibold">Dashboard</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <KpiCard title="Total Runs" value={String(runs?.length ?? 0)} />
        <KpiCard title="Passed" value={String(passed)} />
        <KpiCard title="Failed" value={String(failed)} />
      </div>
      <div className="rounded-lg border bg-white dark:bg-gray-800 p-4">
        <h2 className="font-medium mb-3">Recent Runs</h2>
        <div className="space-y-2">
          {(runs ?? []).slice(0, 10).map((r: any) => (
            <div key={r.id} className="flex items-center justify-between">
              <div>Run #{r.id}</div>
              <StatusBadge status={r.status} />
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

