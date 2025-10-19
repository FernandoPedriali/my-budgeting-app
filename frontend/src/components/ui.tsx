"use client"
import { clsx } from 'clsx'
import React from 'react'

export function Card(props: React.HTMLAttributes<HTMLDivElement>) {
  return <div {...props} className={clsx('rounded-lg border p-4 shadow-sm', props.className)} />
}

export function Button(
  props: React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: 'primary' | 'secondary' | 'danger' },
) {
  const { variant = 'primary', className, ...rest } = props
  const base = 'px-4 h-10 rounded-md text-sm font-semibold'
  const styles = {
    primary: 'bg-primary text-white hover:opacity-90',
    secondary: 'bg-gray-200 text-gray-900 hover:bg-gray-300 dark:bg-gray-700 dark:text-white',
    danger: 'bg-error text-white hover:opacity-90',
  }[variant]
  return <button {...rest} className={clsx(base, styles, className)} />
}

export function Input(props: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      {...props}
      className={clsx(
        'h-10 px-3 rounded-md border w-full bg-white dark:bg-gray-900',
        'border-gray-300 dark:border-gray-700 focus:outline-none focus:ring-2 focus:ring-primary/30',
        props.className,
      )}
    />
  )
}

export function Select(props: React.SelectHTMLAttributes<HTMLSelectElement>) {
  return (
    <select
      {...props}
      className={clsx(
        'h-10 px-3 rounded-md border w-full bg-white dark:bg-gray-900',
        'border-gray-300 dark:border-gray-700 focus:outline-none focus:ring-2 focus:ring-primary/30',
        props.className,
      )}
    />
  )
}

export function Badge({ variant = 'info', children }: { variant?: 'success' | 'error' | 'warning' | 'info'; children: React.ReactNode }) {
  const styles = {
    success: 'bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-300',
    error: 'bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-300',
    warning: 'bg-amber-100 text-amber-700 dark:bg-amber-900/30 dark:text-amber-300',
    info: 'bg-blue-100 text-blue-700 dark:bg-blue-900/30 dark:text-blue-300',
  }[variant]
  return <span className={clsx('px-2 py-0.5 rounded-full text-xs', styles)}>{children}</span>
}

export function Loader() {
  return <div className="animate-spin h-5 w-5 border-2 border-gray-300 border-t-primary rounded-full" />
}

export function Alert({ title, message, variant = 'info' }: { title?: string; message: string; variant?: 'success' | 'error' | 'warning' | 'info' }) {
  const border = {
    success: 'border-green-300 dark:border-green-700',
    error: 'border-red-300 dark:border-red-700',
    warning: 'border-amber-300 dark:border-amber-700',
    info: 'border-blue-300 dark:border-blue-700',
  }[variant]
  return (
    <div className={clsx('border rounded-md p-3', border)}>
      {title && <div className="font-semibold mb-1">{title}</div>}
      <div className="text-sm opacity-90">{message}</div>
    </div>
  )
}

export function EmptyState({ title, subtitle }: { title: string; subtitle?: string }) {
  return (
    <div className="text-center py-12 opacity-80">
      <div className="text-lg font-semibold">{title}</div>
      {subtitle && <div className="text-sm mt-1">{subtitle}</div>}
    </div>
  )
}


