"use client"
import { useEffect, useMemo, useState } from 'react'
import { api } from '@/lib/api'
import { Button, Card, Input, Select, Loader, EmptyState } from '@/components/ui'
import { Modal, ConfirmDialog } from '@/components/modal'
import { formatCurrencyBRL } from '@/lib/format'

type Account = {
  id: number
  name: string
  type: 'CHECKING' | 'SAVINGS' | 'CREDIT_CARD' | string
  is_active: boolean
  balance?: number
}

export default function AccountsPage() {
  const [loading, setLoading] = useState(true)
  const [items, setItems] = useState<Account[]>([])
  const [filter, setFilter] = useState<'ALL' | Account['type']>('ALL')
  const [q, setQ] = useState('')
  const [showForm, setShowForm] = useState(false)
  const [editing, setEditing] = useState<Account | null>(null)
  const [confirmId, setConfirmId] = useState<number | null>(null)

  const total = useMemo(() => items.reduce((acc, a) => acc + (a.balance ?? 0), 0), [items])

  async function load() {
    setLoading(true)
    const data = await api<Account[]>('/api/accounts')
    // fetch balance for each account
    const withBalances = await Promise.all(
      data.map(async (a) => {
        try {
          const b = await api<{ balance: number }>(`/api/accounts/${a.id}/balance`)
          return { ...a, balance: b.balance }
        } catch {
          return a
        }
      }),
    )
    setItems(withBalances)
    setLoading(false)
  }
  useEffect(() => { load() }, [])

  const filtered = useMemo(() => {
    return items.filter((a) => (filter === 'ALL' || a.type === filter) && a.name.toLowerCase().includes(q.toLowerCase()))
  }, [items, filter, q])

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold">Contas</h2>
        <div className="text-sm opacity-80">Saldo total: <strong>{formatCurrencyBRL(total)}</strong></div>
        <Button onClick={() => { setEditing(null); setShowForm(true) }}>Nova conta</Button>
      </div>
      <Card>
        <div className="flex flex-wrap gap-2 mb-4">
          <Input placeholder="Buscar por nome" value={q} onChange={(e) => setQ(e.target.value)} style={{ maxWidth: 280 }} />
          <Select value={filter} onChange={(e) => setFilter(e.target.value as any)} style={{ maxWidth: 240 }}>
            <option value="ALL">Todos os tipos</option>
            <option value="CHECKING">Conta corrente</option>
            <option value="SAVINGS">Poupança</option>
            <option value="CREDIT_CARD">Cartão de crédito</option>
          </Select>
        </div>
        {loading ? (
          <div className="p-6"><Loader /></div>
        ) : filtered.length === 0 ? (
          <EmptyState title="Sem contas" subtitle="Crie a primeira conta." />
        ) : (
          <div className="grid gap-3 md:grid-cols-2 lg:grid-cols-3">
            {filtered.map((a) => (
              <Card key={a.id} className="flex items-center justify-between">
                <div>
                  <div className="font-semibold">{a.name}</div>
                  <div className="text-xs opacity-70">{a.type}</div>
                  {a.balance != null && (
                    <div className="text-sm mt-1">Saldo: {formatCurrencyBRL(a.balance)}</div>
                  )}
                </div>
                <div className="flex gap-2 items-center">
                  <Button variant="secondary" onClick={() => toggleActive(a)}>{a.is_active ? 'Desativar' : 'Ativar'}</Button>
                  <Button variant="secondary" onClick={() => { setEditing(a); setShowForm(true) }}>Editar</Button>
                  <Button variant="danger" onClick={() => setConfirmId(a.id)}>Excluir</Button>
                </div>
              </Card>
            ))}
          </div>
        )}
      </Card>

      <AccountForm
        open={showForm}
        editing={editing}
        onClose={() => setShowForm(false)}
        onSaved={() => { setShowForm(false); load() }}
      />
      <ConfirmDialog
        open={confirmId != null}
        onCancel={() => setConfirmId(null)}
        onConfirm={async () => {
          if (confirmId != null) await api(`/api/accounts/${confirmId}`, { method: 'DELETE' })
          setConfirmId(null)
          load()
        }}
        message="Deseja excluir esta conta?"
      />
    </div>
  )

  async function toggleActive(a: Account) {
    await api(`/api/accounts/${a.id}`, { method: 'PUT', body: JSON.stringify({ ...a, is_active: !a.is_active }) })
    load()
  }
}

function AccountForm({ open, onClose, onSaved, editing }: { open: boolean; onClose: () => void; onSaved: () => void; editing: Account | null }) {
  const [name, setName] = useState(editing?.name ?? '')
  const [type, setType] = useState<Account['type']>(editing?.type ?? 'CHECKING')
  const [active, setActive] = useState<boolean>(editing?.is_active ?? true)
  useEffect(() => { setName(editing?.name ?? ''); setType(editing?.type ?? 'CHECKING'); setActive(editing?.is_active ?? true) }, [editing])
  return (
    <Modal open={open} onClose={onClose} title={editing ? 'Editar conta' : 'Nova conta'}>
      <div className="space-y-3">
        <div>
          <label className="text-sm">Nome</label>
          <Input value={name} onChange={(e) => setName(e.target.value)} />
        </div>
        <div>
          <label className="text-sm">Tipo</label>
          <Select value={type} onChange={(e) => setType(e.target.value as any)}>
            <option value="CHECKING">Conta corrente</option>
            <option value="SAVINGS">Poupança</option>
            <option value="CREDIT_CARD">Cartão de crédito</option>
          </Select>
        </div>
        <div className="flex items-center gap-2">
          <input id="active" type="checkbox" checked={active} onChange={(e) => setActive(e.target.checked)} />
          <label htmlFor="active">Ativa</label>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <Button variant="secondary" onClick={onClose}>Cancelar</Button>
          <Button
            onClick={async () => {
              const payload = { name, type, is_active: active }
              if (editing) await api(`/api/accounts/${editing.id}`, { method: 'PUT', body: JSON.stringify(payload) })
              else await api('/api/accounts', { method: 'POST', body: JSON.stringify(payload) })
              onSaved()
            }}
          >Salvar</Button>
        </div>
      </div>
    </Modal>
  )
}

