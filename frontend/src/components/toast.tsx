"use client"
import React, { createContext, useContext, useState, useCallback, useEffect } from 'react'

type Toast = { id: number; message: string; variant?: 'success' | 'error' | 'info' }

const ToastCtx = createContext<{ notify: (m: string, variant?: Toast['variant']) => void } | null>(null)

export function ToastProvider({ children }: { children: React.ReactNode }) {
  const [items, setItems] = useState<Toast[]>([])
  const notify = useCallback((message: string, variant: Toast['variant'] = 'info') => {
    const id = Date.now()
    setItems((prev) => [...prev, { id, message, variant }])
    setTimeout(() => setItems((prev) => prev.filter((t) => t.id !== id)), 3000)
  }, [])
  return (
    <ToastCtx.Provider value={{ notify }}>
      {children}
      <div className="fixed bottom-4 right-4 space-y-2 z-50">
        {items.map((t) => (
          <div
            key={t.id}
            className={
              'px-4 py-2 rounded-md shadow text-sm ' +
              (t.variant === 'success'
                ? 'bg-green-600 text-white'
                : t.variant === 'error'
                ? 'bg-red-600 text-white'
                : 'bg-gray-800 text-white')
            }
          >
            {t.message}
          </div>
        ))}
      </div>
    </ToastCtx.Provider>
  )
}

export function useToast() {
  const ctx = useContext(ToastCtx)
  if (!ctx) throw new Error('useToast used outside ToastProvider')
  return ctx
}

