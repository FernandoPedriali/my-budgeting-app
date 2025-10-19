"use client"
import React, { useMemo, useState } from 'react'

type Column<T> = {
  key: keyof T
  header: string
  render?: (row: T) => React.ReactNode
  sortable?: boolean
  sortAccessor?: (row: T) => string | number | Date
}

export function DataTable<T extends { id?: number | string }>({
  rows,
  columns,
  emptyMessage = 'Sem dados',
  initialSort,
  pageSize = 10,
}: {
  rows: T[]
  columns: Column<T>[]
  emptyMessage?: string
  initialSort?: { key: keyof T; direction: 'asc' | 'desc' }
  pageSize?: number
}) {
  const [sort, setSort] = useState<{ key: keyof T; direction: 'asc' | 'desc' } | null>(initialSort ?? null)
  const [page, setPage] = useState(1)

  const sorted = useMemo(() => {
    if (!sort) return rows
    const col = columns.find((c) => c.key === sort.key)
    if (!col) return rows
    const acc = (r: T) => (col.sortAccessor ? col.sortAccessor(r) : (r[sort.key] as any))
    const arr = [...rows]
    arr.sort((a, b) => {
      const va = acc(a)
      const vb = acc(b)
      const na = va instanceof Date ? va.getTime() : va
      const nb = vb instanceof Date ? vb.getTime() : vb
      if (na < nb) return sort.direction === 'asc' ? -1 : 1
      if (na > nb) return sort.direction === 'asc' ? 1 : -1
      return 0
    })
    return arr
  }, [rows, sort, columns])

  const totalPages = Math.max(1, Math.ceil(sorted.length / pageSize))
  const pageRows = useMemo(() => {
    const start = (page - 1) * pageSize
    return sorted.slice(start, start + pageSize)
  }, [sorted, page, pageSize])

  if (!rows.length) return <div className="text-sm opacity-60 p-4">{emptyMessage}</div>
  return (
    <div className="overflow-x-auto border rounded-lg">
      <table className="min-w-full text-sm">
        <thead className="bg-gray-100 dark:bg-gray-800">
          <tr>
            {columns.map((c) => {
              const isActive = sort?.key === c.key
              const arrow = isActive ? (sort!.direction === 'asc' ? '▲' : '▼') : ''
              return (
                <th
                  key={String(c.key)}
                  className="text-left font-semibold px-3 py-2 border-b dark:border-gray-700 select-none"
                >
                  {c.sortable ? (
                    <button
                      className="hover:underline"
                      onClick={() => {
                        setPage(1)
                        setSort((prev) => {
                          if (!prev || prev.key !== c.key) return { key: c.key, direction: 'asc' }
                          return { key: c.key, direction: prev.direction === 'asc' ? 'desc' : 'asc' }
                        })
                      }}
                    >
                      {c.header} {arrow}
                    </button>
                  ) : (
                    c.header
                  )}
                </th>
              )
            })}
          </tr>
        </thead>
        <tbody>
          {pageRows.map((row, i) => (
            <tr key={row.id ?? i} className="odd:bg-white even:bg-gray-50 dark:odd:bg-gray-900 dark:even:bg-gray-950">
              {columns.map((c) => (
                <td key={String(c.key)} className="px-3 py-2 border-b dark:border-gray-800">
                  {c.render ? c.render(row) : String(row[c.key])}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <div className="flex items-center justify-between p-2 text-xs">
        <div>Mostrando {(page - 1) * pageSize + 1}–{Math.min(page * pageSize, sorted.length)} de {sorted.length}</div>
        <div className="flex gap-2">
          <button className="px-2 py-1 border rounded disabled:opacity-50" disabled={page === 1} onClick={() => setPage((p) => Math.max(1, p - 1))}>
            Anterior
          </button>
          <div>Página {page} / {totalPages}</div>
          <button className="px-2 py-1 border rounded disabled:opacity-50" disabled={page === totalPages} onClick={() => setPage((p) => Math.min(totalPages, p + 1))}>
            Próxima
          </button>
        </div>
      </div>
    </div>
  )
}

