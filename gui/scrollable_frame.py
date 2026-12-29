"""A vertically scrollable frame whose body always matches the visible width."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

WHEEL_UNITS_PER_NOTCH = 120


class ScrollableFrame(ttk.Frame):
    """Frame with a vertical scrollbar; add content to ``body``."""

    def __init__(self, parent: tk.Misc, *, padding: int = 0) -> None:
        super().__init__(parent)
        self._canvas = tk.Canvas(self, highlightthickness=0, borderwidth=0)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=self._canvas.yview)
        self._canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self._canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.body = ttk.Frame(self._canvas, padding=padding)
        self._body_window = self._canvas.create_window((0, 0), window=self.body, anchor="nw")

        self.body.bind("<Configure>", self._sync_scroll_region)
        self._canvas.bind("<Configure>", self._sync_body_width)
        self.bind("<Enter>", self._bind_wheel)
        self.bind("<Leave>", self._unbind_wheel)
        self.bind("<Destroy>", self._unbind_wheel)

    def _sync_scroll_region(self, _event: tk.Event) -> None:
        self._canvas.configure(scrollregion=self._canvas.bbox("all"))

    def _sync_body_width(self, event: tk.Event) -> None:
        self._canvas.itemconfigure(self._body_window, width=event.width)

    def _content_overflows(self) -> bool:
        return self.body.winfo_reqheight() > self._canvas.winfo_height()

    def _scroll_by_wheel(self, event: tk.Event) -> None:
        if not self._content_overflows():
            return
        if event.num == 4:
            notches = -1
        elif event.num == 5:
            notches = 1
        elif abs(event.delta) >= WHEEL_UNITS_PER_NOTCH:
            notches = -int(event.delta / WHEEL_UNITS_PER_NOTCH)
        else:
            notches = -event.delta
        self._canvas.yview_scroll(notches, "units")

    def _bind_wheel(self, _event: tk.Event) -> None:
        for sequence in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self._canvas.bind_all(sequence, self._scroll_by_wheel)

    def _unbind_wheel(self, _event: tk.Event) -> None:
        for sequence in ("<MouseWheel>", "<Button-4>", "<Button-5>"):
            self._canvas.unbind_all(sequence)
