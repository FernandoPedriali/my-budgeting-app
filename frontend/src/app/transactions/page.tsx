"use client"
import { useEffect, useMemo, useState } from 'react'
import { api } from '@/lib/api'
import { Button, Card, Input, Select, Loader, EmptyState, Badge } from '@/components/ui'
import { Modal, ConfirmDialog } from '@/components/modal'
import { DataTable } from '@/components/datatable'
import { formatCurrencyBRL, formatDateISO } from '@/lib/format'

type Transaction = {
  id: number
  description: string
  amount: number
  type: 'INCOME' | 'EXPENSE'
  status: 'PENDING' | 'COMPLETED'
  transaction_date: string
  account_id: number
  category_id: number
  account?: { id: number; name: string }
  category?: { id: number; name: string }
}

type Account = { id: number; name: string }
type Category = { id: number; name: string; type: 'INCOME' | 'EXPENSE' }

export default function TransactionsPage() {
  const [loading, setLoading] = useState(true)
  const [items, setItems] = useState<Transaction[]>([])
  const [accounts, setAccounts] = useState<Account[]>([])
  const [categories, setCategories] = useState<Category[]>([])
  const [q, setQ] = useState('')
  const [type, setType] = useState<'ALL' | 'INCOME' | 'EXPENSE'>('ALL')
  const [status, setStatus] = useState<'ALL' | 'PENDING' | 'COMPLETED'>('ALL')
  const [accountId, setAccountId] = useState<number | 'ALL'>('ALL')
  const [categoryId, setCategoryId] = useState<number | 'ALL'>('ALL')
  const [startDate, setStartDate] = useState<string>('')
  const [endDate, setEndDate] = useState<string>('')
  const [showForm, setShowForm] = useState(false)
  const [editing, setEditing] = useState<Transaction | null>(null)
  const [confirmId, setConfirmId] = useState<number | null>(null)

  async function load() {
    setLoading(true)
    const [tx, ac, cg] = await Promise.all([
      api<Transaction[]>('/api/transactions'),
      api<Account[]>('/api/accounts'),
      api<Category[]>('/api/categories'),
    ])
    setItems(tx)
    setAccounts(ac)
    setCategories(cg)
    setLoading(false)
  }
  useEffect(() => { load() }, [])

  const filtered = useMemo(() => {
    return items.filter((t) => {
      if (q && !(t.description?.toLowerCase().includes(q.toLowerCase()))) return false
      if (type !== 'ALL' && t.type !== type) return false
      if (status !== 'ALL' && t.status !== status) return false
      if (accountId !== 'ALL' && t.account_id !== accountId) return false
      if (categoryId !== 'ALL' && t.category_id !== categoryId) return false
      if (startDate && new Date(t.transaction_date) < new Date(startDate)) return false
      if (endDate && new Date(t.transaction_date) > new Date(endDate)) return false
      return true
    })
  }, [items, q, type, status, accountId, categoryId, startDate, endDate])

  const summary = useMemo(() => {
    const inc = filtered.filter((t) => t.type === 'INCOME').reduce((a, b) => a + b.amount, 0)
    const exp = filtered.filter((t) => t.type === 'EXPENSE').reduce((a, b) => a + b.amount, 0)
    return { income: inc, expense: exp, balance: inc - exp }
  }, [filtered])

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold">Transações</h2>
        <Button onClick={() => { setEditing(null); setShowForm(true) }}>Nova transação</Button>
      </div>
      <Card>
        <div className="grid md:grid-cols-3 lg:grid-cols-6 gap-2 mb-4">
          <Input placeholder="Buscar descrição" value={q} onChange={(e) => setQ(e.target.value)} />
          <Select value={type} onChange={(e) => setType(e.target.value as any)}>
            <option value="ALL">Todos os tipos</option>
            <option value="INCOME">Receita</option>
            <option value="EXPENSE">Despesa</option>
          </Select>
          <Select value={status} onChange={(e) => setStatus(e.target.value as any)}>
            <option value="ALL">Todos os status</option>
            <option value="PENDING">Pendente</option>
            <option value="COMPLETED">Efetivada</option>
          </Select>
          <Select value={accountId} onChange={(e) => setAccountId(e.target.value === 'ALL' ? 'ALL' : Number(e.target.value))}>
            <option value="ALL">Todas as contas</option>
            {accounts.map((a) => <option key={a.id} value={a.id}>{a.name}</option>)}
          </Select>
          <Select value={categoryId} onChange={(e) => setCategoryId(e.target.value === 'ALL' ? 'ALL' : Number(e.target.value))}>
            <option value="ALL">Todas as categorias</option>
            {categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
          </Select>
          <div className="flex gap-2">
            <Input type="date" value={startDate} onChange={(e) => setStartDate(e.target.value)} />
            <Input type="date" value={endDate} onChange={(e) => setEndDate(e.target.value)} />
          </div>
        </div>
        {loading ? (
          <div className="p-6"><Loader /></div>
        ) : filtered.length === 0 ? (
          <EmptyState title="Sem transações" subtitle="Crie a primeira transação." />
        ) : (
          <DataTable
            rows={filtered}
            initialSort={{ key: 'transaction_date', direction: 'desc' }}
            columns={[
              { key: 'transaction_date', header: 'Data', sortable: true, sortAccessor: (t) => new Date(t.transaction_date), render: (t) => formatDateISO(t.transaction_date) },
              { key: 'description', header: 'Descrição', sortable: true },
              { key: 'category_id', header: 'Categoria', sortable: true, sortAccessor: (t) => t.category?.name ?? '', render: (t) => t.category?.name ?? t.category_id },
              { key: 'account_id', header: 'Conta', sortable: true, sortAccessor: (t) => t.account?.name ?? '', render: (t) => t.account?.name ?? t.account_id },
              { key: 'amount', header: 'Valor', sortable: true, render: (t) => (
                <span className={t.type === 'EXPENSE' ? 'text-red-600' : 'text-green-600'}>
                  {formatCurrencyBRL(t.amount)}
                  {t.amount < 0 && (
                    <span className="ml-2 align-middle"><Badge variant="warning">Estorno</Badge></span>
                  )}
                </span>
              ) },
              {
                key: 'status',
                header: 'Status',
                sortable: true,
                render: (t) => (
                  <Badge variant={t.status === 'COMPLETED' ? 'success' : 'warning'}>
                    {t.status === 'COMPLETED' ? 'Efetivada' : 'Pendente'}
                  </Badge>
                ),
              },
              {
                key: 'id',
                header: 'Ações',
                render: (t) => (
                  <div className="flex gap-2">
                    <Button variant="secondary" onClick={() => { setEditing(t); setShowForm(true) }}>Editar</Button>
                    <Button variant="secondary" onClick={() => toggleStatus(t)}>
                      {t.status === 'COMPLETED' ? 'Marcar pendente' : 'Marcar efetivada'}
                    </Button>
                    <Button variant="danger" onClick={() => setConfirmId(t.id)}>Excluir</Button>
                  </div>
                ),
              },
            ]}
          />
        )}

        <div className="flex gap-6 mt-4 text-sm">
          <div>Receitas: <strong className="text-green-600">{formatCurrencyBRL(summary.income)}</strong></div>
          <div>Despesas: <strong className="text-red-600">{formatCurrencyBRL(summary.expense)}</strong></div>
          <div>Saldo: <strong>{formatCurrencyBRL(summary.balance)}</strong></div>
        </div>
      </Card>

      <TransactionForm
        open={showForm}
        editing={editing}
        accounts={accounts}
        categories={categories}
        onClose={() => setShowForm(false)}
        onSaved={() => { setShowForm(false); load() }}
      />
      <ConfirmDialog
        open={confirmId != null}
        onCancel={() => setConfirmId(null)}
        onConfirm={async () => {
          if (confirmId != null) await api(`/api/transactions/${confirmId}`, { method: 'DELETE' })
          setConfirmId(null)
          load()
        }}
        message="Deseja excluir esta transação?"
      />
    </div>
  )

  async function toggleStatus(t: Transaction) {
    const newStatus = t.status === 'COMPLETED' ? 'PENDING' : 'COMPLETED'
    await api(`/api/transactions/${t.id}/status`, { method: 'PATCH', body: JSON.stringify({ status: newStatus }) })
    load()
  }
}

function TransactionForm({ open, onClose, onSaved, editing, accounts, categories }: {
  open: boolean; onClose: () => void; onSaved: () => void; editing: Transaction | null; accounts: Account[]; categories: Category[]
}) {
  const [description, setDescription] = useState(editing?.description ?? '')
  const [amount, setAmount] = useState<number>(editing?.amount ?? 0)
  const [type, setType] = useState<'INCOME' | 'EXPENSE'>(editing?.type ?? 'EXPENSE')
  const [status, setStatus] = useState<'PENDING' | 'COMPLETED'>(editing?.status ?? 'COMPLETED')
  const [date, setDate] = useState<string>(editing?.transaction_date?.slice(0, 10) ?? new Date().toISOString().slice(0, 10))
  const [accountId, setAccountId] = useState<number>(editing?.account_id ?? (accounts[0]?.id ?? 0))
  const [categoryId, setCategoryId] = useState<number>(editing?.category_id ?? (categories.find(c => c.type === type)?.id ?? 0))

  useEffect(() => {
    setDescription(editing?.description ?? '')
    setAmount(editing?.amount ?? 0)
    setType(editing?.type ?? 'EXPENSE')
    setStatus(editing?.status ?? 'COMPLETED')
    setDate(editing?.transaction_date?.slice(0, 10) ?? new Date().toISOString().slice(0, 10))
    setAccountId(editing?.account_id ?? (accounts[0]?.id ?? 0))
    setCategoryId(editing?.category_id ?? (categories.find(c => c.type === (editing?.type ?? 'EXPENSE'))?.id ?? 0))
  }, [editing, accounts, categories])

  useEffect(() => {
    // when type changes, try to align category
    const first = categories.find(c => c.type === type)
    if (first) setCategoryId(first.id)
  }, [type, categories])

  return (
    <Modal open={open} onClose={onClose} title={editing ? 'Editar transação' : 'Nova transação'}>
      <div className="grid gap-3">
        <div>
          <label className="text-sm">Descrição</label>
          <Input value={description} onChange={(e) => setDescription(e.target.value)} />
        </div>
        <div>
          <label className="text-sm">Valor</label>
          <Input type="number" step="0.01" value={amount} onChange={(e) => setAmount(Number(e.target.value))} />
        </div>
        <div className="grid grid-cols-2 gap-2">
          <div>
            <label className="text-sm">Tipo</label>
            <Select value={type} onChange={(e) => setType(e.target.value as any)}>
              <option value="INCOME">Receita</option>
              <option value="EXPENSE">Despesa</option>
            </Select>
          </div>
          <div>
            <label className="text-sm">Status</label>
            <Select value={status} onChange={(e) => setStatus(e.target.value as any)}>
              <option value="PENDING">Pendente</option>
              <option value="COMPLETED">Efetivada</option>
            </Select>
          </div>
        </div>
        <div>
          <label className="text-sm">Data</label>
          <Input type="date" value={date} onChange={(e) => setDate(e.target.value)} />
        </div>
        <div className="grid grid-cols-2 gap-2">
          <div>
            <label className="text-sm">Conta</label>
            <Select value={accountId} onChange={(e) => setAccountId(Number(e.target.value))}>
              {accounts.map((a) => <option key={a.id} value={a.id}>{a.name}</option>)}
            </Select>
          </div>
          <div>
            <label className="text-sm">Categoria</label>
            <Select value={categoryId} onChange={(e) => setCategoryId(Number(e.target.value))}>
              {categories.filter(c => c.type === type).map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
            </Select>
          </div>
        </div>
        <div className="flex justify-end gap-2 pt-2">
          <Button variant="secondary" onClick={onClose}>Cancelar</Button>
          <Button
            onClick={async () => {
              const payload = {
                description,
                amount,
                type,
                status,
                transaction_date: date,
                account_id: accountId,
                category_id: categoryId,
              }
              if (editing) await api(`/api/transactions/${editing.id}`, { method: 'PUT', body: JSON.stringify(payload) })
              else await api('/api/transactions', { method: 'POST', body: JSON.stringify(payload) })
              onSaved()
            }}
          >Salvar</Button>
        </div>
      </div>
    </Modal>
  )
}
