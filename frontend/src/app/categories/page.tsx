"use client"
import { useEffect, useMemo, useState } from 'react'
import { api } from '@/lib/api'
import { Button, Card, Input, Select, Loader, EmptyState } from '@/components/ui'
import { Modal, ConfirmDialog } from '@/components/modal'

type Category = {
  id: number
  name: string
  type: 'INCOME' | 'EXPENSE'
  color?: string
}

export default function CategoriesPage() {
  const [loading, setLoading] = useState(true)
  const [items, setItems] = useState<Category[]>([])
  const [filter, setFilter] = useState<'ALL' | 'INCOME' | 'EXPENSE'>('ALL')
  const [q, setQ] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [editing, setEditing] = useState<Category | null>(null)
  const [confirmId, setConfirmId] = useState<number | null>(null)

  async function load() {
    setLoading(true)
    const data = await api<Category[]>('/api/categories')
    setItems(data)
    setLoading(false)
  }

  useEffect(() => { load() }, [])

  const filtered = useMemo(() => {
    return items.filter((c) => (filter === 'ALL' || c.type === filter) && c.name.toLowerCase().includes(q.toLowerCase()))
  }, [items, filter, q])

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold">Categorias</h2>
        <Button onClick={() => { setEditing(null); setShowForm(true) }}>Nova categoria</Button>
      </div>
      <Card>
        <div className="flex flex-wrap gap-2 mb-4">
          <Input placeholder="Buscar por nome" value={q} onChange={(e) => setQ(e.target.value)} style={{ maxWidth: 280 }} />
          <Select value={filter} onChange={(e) => setFilter(e.target.value as any)} style={{ maxWidth: 200 }}>
            <option value="ALL">Todos os tipos</option>
            <option value="INCOME">Receita</option>
            <option value="EXPENSE">Despesa</option>
          </Select>
        </div>
        {loading ? (
          <div className="p-6"><Loader /></div>
        ) : filtered.length === 0 ? (
          <EmptyState title="Sem categorias" subtitle="Crie a primeira categoria." />
        ) : (
          <div className="grid gap-3 md:grid-cols-2 lg:grid-cols-3">
            {filtered.map((c) => (
              <Card key={c.id} className="flex items-center justify-between">
                <div>
                  <div className="font-semibold">{c.name}</div>
                  <div className="text-xs opacity-70">{c.type === 'INCOME' ? 'Receita' : 'Despesa'}</div>
                </div>
                <div className="flex gap-2">
                  <Button variant="secondary" onClick={() => { setEditing(c); setShowForm(true) }}>Editar</Button>
                  <Button variant="danger" onClick={() => setConfirmId(c.id)}>Excluir</Button>
                </div>
              </Card>
            ))}
          </div>
        )}
      </Card>

      <CategoryForm
        open={showForm}
        editing={editing}
        onClose={() => setShowForm(false)}
        onSaved={() => { setShowForm(false); load() }}
      />
      <ConfirmDialog
        open={confirmId != null}
        onCancel={() => setConfirmId(null)}
        onConfirm={async () => {
          if (confirmId != null) {
            await api(`/api/categories/${confirmId}`, { method: 'DELETE' })
          }
          setConfirmId(null)
          load()
        }}
        message="Deseja excluir esta categoria?"
      />
    </div>
  )
}

function CategoryForm({ open, onClose, onSaved, editing }: { open: boolean; onClose: () => void; onSaved: () => void; editing: Category | null }) {
  const [name, setName] = useState(editing?.name ?? '')
  const [type, setType] = useState<Category['type']>(editing?.type ?? 'EXPENSE')
  useEffect(() => { setName(editing?.name ?? ''); setType(editing?.type ?? 'EXPENSE') }, [editing])
  return (
    <Modal open={open} onClose={onClose} title={editing ? 'Editar categoria' : 'Nova categoria'}>
      <div className="space-y-3">
        <div>
          <label className="text-sm">Nome</label>
          <Input value={name} onChange={(e) => setName(e.target.value)} />
        </div>
        <div>
          <label className="text-sm">Tipo</label>
          <Select value={type} onChange={(e) => setType(e.target.value as any)}>
            <option value="INCOME">Receita</option>
            <option value="EXPENSE">Despesa</option>
          </Select>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <Button variant="secondary" onClick={onClose}>Cancelar</Button>
          <Button
            onClick={async () => {
              if (editing) {
                await api(`/api/categories/${editing.id}`, { method: 'PUT', body: JSON.stringify({ name, type }) })
              } else {
                await api('/api/categories', { method: 'POST', body: JSON.stringify({ name, type }) })
              }
              onSaved()
            }}
          >
            Salvar
          </Button>
        </div>
      </div>
    </Modal>
  )
}

