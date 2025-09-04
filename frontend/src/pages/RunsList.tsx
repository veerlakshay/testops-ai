import React from 'react'
import { useQuery } from '@tanstack/react-query'
import { api } from '@/api/client'
import { Link } from 'react-router-dom'
import { StatusBadge } from '@/components/StatusBadge'

export const RunsList: React.FC = () => {
  const { data: runs } = useQuery({ queryKey: ['runs'], queryFn: async () => (await api.get('/api/v1/runs')).data })
  return (
    <div className="p-6">
      <h1 className="text-xl font-semibold mb-4">Runs</h1>
      <div className="rounded-lg border bg-white dark:bg-gray-800">
        <table className="w-full text-sm">
          <thead>
            <tr className="text-left">
              <th className="p-3">ID</th>
              <th className="p-3">Suite</th>
              <th className="p-3">Status</th>
            </tr>
          </thead>
          <tbody>
            {(runs ?? []).map((r: any) => (
              <tr key={r.id} className="border-t">
                <td className="p-3"><Link className="text-blue-600" to={`/runs/${r.id}`}>#{r.id}</Link></td>
                <td className="p-3">{r.suite_id}</td>
                <td className="p-3"><StatusBadge status={r.status} /></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

