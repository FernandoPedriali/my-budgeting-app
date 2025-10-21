"""Main entry point for the NiceGUI frontend."""

from importlib import import_module

from nicegui import app, nicegui as ng, ui

from frontend.app.config import settings
from frontend.app.theme.design_tokens import apply_design_tokens

PAGE_MODULES = [
    "frontend.app.pages.dashboard",
    "frontend.app.pages.transactions",
    "frontend.app.pages.accounts",
    "frontend.app.pages.categories",
    "frontend.app.pages.design_system",
    "frontend.app.pages.not_found",
]


if not getattr(ng, "_patched_prune_user_storage", False):
    _original_prune = ng.prune_user_storage

    async def _safe_prune_user_storage() -> None:
        try:
            await _original_prune()
        except RuntimeError:
            pass

    ng.prune_user_storage = _safe_prune_user_storage
    ng._patched_prune_user_storage = True


def register_pages() -> None:
    """Import page modules so their routes are registered."""
    for module in PAGE_MODULES:
        import_module(module)


def configure_app() -> None:
    """Configure global UI settings."""
    apply_design_tokens()
    register_pages()

    # Global CSS overrides
    ui.add_head_html(
        """
        <style>
            :root {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            }

            body {
                margin: 0;
                background-color: var(--surface);
                color: var(--on-surface);
            }

            a {
                text-decoration: none;
            }
        </style>
        """
    )

    ui.dark_mode().enable()


app.on_startup(configure_app)


def main() -> None:
    """Run NiceGUI application."""
    ui.run(
        host=settings.FRONTEND_HOST,
        port=settings.FRONTEND_PORT,
        title="My Budget App",
        storage_secret=settings.STORAGE_SECRET,
        show=False,
        reload=False,
        dark=True,
    )


if __name__ in {"__main__", "__mp_main__"}:
    main()
