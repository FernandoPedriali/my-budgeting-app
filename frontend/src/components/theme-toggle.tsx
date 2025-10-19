"use client"

export function ThemeToggle() {
  return (
    <button
      onClick={() => {
        const root = document.documentElement
        const isDark = root.classList.contains('dark')
        root.classList.toggle('dark', !isDark)
      }}
      className="mt-8 text-sm px-3 py-2 rounded-md border border-gray-300 dark:border-gray-700"
    >
      Alternar tema
    </button>
  )
}
