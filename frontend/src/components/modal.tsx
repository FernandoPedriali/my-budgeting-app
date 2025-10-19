"use client"
import React from 'react'
import { Button } from './ui'

export function Modal({ open, onClose, title, children }: { open: boolean; onClose: () => void; title: string; children: React.ReactNode }) {
  if (!open) return null
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center">
      <div className="absolute inset-0 bg-black/50" onClick={onClose} />
      <div className="relative bg-white dark:bg-gray-900 rounded-xl p-6 w-full max-w-xl border border-gray-200 dark:border-gray-800 shadow-lg">
        <div className="flex items-center justify-between mb-4">
          <h3 className="text-lg font-semibold">{title}</h3>
          <Button onClick={onClose} variant="secondary">Fechar</Button>
        </div>
        {children}
      </div>
    </div>
  )
}

export function ConfirmDialog({ open, onConfirm, onCancel, message }: { open: boolean; onConfirm: () => void; onCancel: () => void; message: string }) {
  if (!open) return null
  return (
    <Modal open={open} onClose={onCancel} title="Confirmar">
      <p className="mb-6">{message}</p>
      <div className="flex gap-2 justify-end">
        <Button onClick={onCancel} variant="secondary">Cancelar</Button>
        <Button onClick={onConfirm} variant="danger">Confirmar</Button>
      </div>
    </Modal>
  )
}


