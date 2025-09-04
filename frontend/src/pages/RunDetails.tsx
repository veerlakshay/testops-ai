import React from 'react'
import { useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { api } from '@/api/client'
import { StatusBadge } from '@/components/StatusBadge'

export const RunDetails: React.FC = () => {
  const { id } = useParams()
  const { data } = useQuery({ queryKey: ['run', id], queryFn: async () => (await api.get(`/api/v1/runs/${id}`)).data })
  const run = data?.run
  const results = data?.results || []

  return (
    <div className="p-6 space-y-4">
      <h1 className="text-xl font-semibold">Run #{run?.id}</h1>
      <div className="rounded-lg border bg-white dark:bg-gray-800 p-4">
        <div className="flex gap-6 text-sm">
          <div>Status: <StatusBadge status={run?.status || 'unknown'} /></div>
          <div>Started: {run?.started_at || '-'}</div>
          <div>Duration: {run?.duration_ms || '-'} ms</div>
        </div>
      </div>
      <div className="rounded-lg border bg-white dark:bg-gray-800 p-4">
        <h2 className="font-medium mb-3">Results</h2>
        <div className="space-y-2">
          {results.map((r: any) => (
            <div key={r.id} className="border p-3 rounded">
              <div className="flex items-center justify-between">
                <div>Case #{r.case_id}</div>
                <StatusBadge status={r.status} />
              </div>
              <div className="text-xs text-gray-500 mt-1">Log: {r.raw_log_path}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

