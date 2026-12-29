"""Shared spacing, fonts and theme hooks for the Archimedius GUI."""

from __future__ import annotations

import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

import ttkbootstrap

GAP_TIGHT = 4
GAP = 8
GAP_WIDE = 12
SECTION_GAP = 16
WINDOW_PADDING = 12
PANEL_PADDING = 10
DIALOG_PADDING = 20

TREE_ROW_PADDING = 6

PRIMARY_ACTION = "primary"

LIGHT_LINK_COLOR = "#1a5fd0"
DARK_LINK_COLOR = "#6cb2ff"


def style_stock_widgets() -> None:
    """Let ttkbootstrap theme the stock tkinter and ttk widget classes."""
    enable_global_api = getattr(ttkbootstrap, "enable_global_api", None)
    if enable_global_api is not None:
        enable_global_api()


def scaled_font(size_delta: int = 0, *styles: str) -> tuple:
    """Describe the platform's default UI font, resized relative to its own size."""
    default = tkfont.nametofont("TkDefaultFont").actual()
    size = default["size"]
    resized = size + size_delta if size > 0 else size - size_delta
    return (default["family"], resized, *styles)


def is_dark_theme(widget: tk.Misc) -> bool:
    """Report whether the active ttk theme paints a dark window background."""
    background = ttk.Style().lookup("TFrame", "background") or "#ffffff"
    red, green, blue = (channel / 65535 for channel in widget.winfo_rgb(background))
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue < 0.5


def link_color(widget: tk.Misc) -> str:
    """Return a hyperlink colour that stays readable on the active theme."""
    return DARK_LINK_COLOR if is_dark_theme(widget) else LIGHT_LINK_COLOR


def apply_tree_row_height(style: ttk.Style) -> None:
    """Size Treeview rows from the default font so text never crowds its row."""
    line_height = tkfont.nametofont("TkDefaultFont").metrics("linespace")
    style.configure("Treeview", rowheight=line_height + TREE_ROW_PADDING)


def wrap_to_width(label: ttk.Label) -> None:
    """Keep a label's wrap length equal to the width it has been given."""
    label.bind(
        "<Configure>",
        lambda event: label.configure(wraplength=max(event.width, 1)),
        add="+",
    )


def center_on_screen(window: tk.Misc) -> None:
    """Place *window* at the middle of the screen at its requested size."""
    window.update_idletasks()
    width = window.winfo_reqwidth()
    height = window.winfo_reqheight()
    x = (window.winfo_screenwidth() - width) // 2
    y = (window.winfo_screenheight() - height) // 2
    window.geometry(f"+{max(x, 0)}+{max(y, 0)}")
