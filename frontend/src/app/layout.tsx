import type { Metadata } from 'next'
import './globals.css'
import { ThemeProvider } from 'next-themes'
import { ToastProvider } from '@/components/toast'
import Link from 'next/link'
import { clsx } from 'clsx'
import { ThemeToggle } from '@/components/theme-toggle'

export const metadata: Metadata = {
  title: 'My Budgeting App',
  description: 'Controle financeiro pessoal',
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="pt-BR" suppressHydrationWarning>
      <body>
        <ThemeProvider attribute="class" defaultTheme="system" enableSystem>
          <ToastProvider>
            <div className="min-h-screen grid grid-cols-[240px_1fr]">
              <aside className={clsx('border-r border-gray-200 dark:border-gray-800 p-4 space-y-4')}> 
                <h1 className="text-xl font-bold">Budgeting</h1>
                <nav className="flex flex-col gap-2">
                  <Link href="/" className="hover:underline">Dashboard</Link>
                  <Link href="/transactions" className="hover:underline">Transações</Link>
                  <Link href="/accounts" className="hover:underline">Contas</Link>
                  <Link href="/categories" className="hover:underline">Categorias</Link>
                </nav>
                <ThemeToggle />
              </aside>
              <main className="container-page">{children}</main>
            </div>
          </ToastProvider>
        </ThemeProvider>
      </body>
    </html>
  )
}


