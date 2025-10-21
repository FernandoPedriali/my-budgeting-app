"""Design tokens and theme configuration for the frontend."""

from nicegui import ui

PALETTE = {
    "primary": "#3B82F6",
    "secondary": "#6366F1",
    "accent": "#F97316",
    "positive": "#10B981",
    "negative": "#EF4444",
    "warning": "#F59E0B",
    "info": "#0EA5E9",
    "dark": "#0F172A",
}

TYPOGRAPHY = {
    "display": "text-4xl font-bold",
    "headline": "text-2xl font-semibold",
    "title": "text-xl font-semibold",
    "subtitle": "text-lg text-gray-500 dark:text-gray-400",
    "body": "text-base",
    "caption": "text-sm text-gray-500 dark:text-gray-400",
}

SPACING = {
    "xs": 4,
    "sm": 8,
    "md": 16,
    "lg": 24,
    "xl": 32,
    "2xl": 40,
}


def apply_design_tokens() -> None:
    """Apply NiceGUI global tokens."""
    ui.colors(**PALETTE)

    ui.add_css(
        """
        :root {
            --surface: #F8FAFC;
            --surface-dark: #0F172A;
            --surface-card: #FFFFFF;
            --surface-card-dark: #111827;
        }

        .surface-card {
            background-color: var(--surface-card);
            color: var(--on-surface, #0F172A);
        }

        .dark .surface-card {
            background-color: var(--surface-card-dark);
            color: #E2E8F0;
        }

        .elevated {
            box-shadow: 0 10px 30px -12px rgba(15, 23, 42, 0.35);
        }
        """
    )

