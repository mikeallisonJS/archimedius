#!/usr/bin/env python3
"""
Collision prompt dialog for Archimedius organize runs.
"""

from __future__ import annotations

import tkinter as tk
from pathlib import Path
from tkinter import ttk

import defaults
from gui.theme import (
    DIALOG_PADDING,
    GAP,
    GAP_TIGHT,
    SECTION_GAP,
    center_on_screen,
    scaled_font,
)

MESSAGE_WRAP_WIDTH = 520


class CollisionPromptDialog:
    """Modal dialog asking how to handle a path collision."""

    def __init__(
        self,
        parent: tk.Misc,
        *,
        source_path: Path,
        destination_path: Path,
    ) -> None:
        self._result: tuple[str, bool] | None = None
        self._apply_all = tk.BooleanVar(value=False)

        self.window = tk.Toplevel(parent)
        self.window.title("Path Collision")
        self.window.transient(parent)
        self.window.grab_set()
        self.window.resizable(False, False)

        main_frame = ttk.Frame(self.window, padding=DIALOG_PADDING)
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            main_frame,
            text="A file already exists at the destination path:",
            wraplength=MESSAGE_WRAP_WIDTH,
        ).pack(anchor=tk.W)

        ttk.Label(
            main_frame,
            text=str(destination_path),
            font=scaled_font(0, "bold"),
            wraplength=MESSAGE_WRAP_WIDTH,
        ).pack(anchor=tk.W, pady=(GAP_TIGHT, GAP))

        ttk.Label(
            main_frame,
            text=f"Source file: {source_path}",
            wraplength=MESSAGE_WRAP_WIDTH,
        ).pack(anchor=tk.W, pady=(0, SECTION_GAP))

        ttk.Label(
            main_frame,
            text="How should Archimedius handle this collision?",
            wraplength=MESSAGE_WRAP_WIDTH,
        ).pack(anchor=tk.W, pady=(0, GAP))

        ttk.Checkbutton(
            main_frame,
            text="Apply to all remaining collisions in this run",
            variable=self._apply_all,
        ).pack(anchor=tk.W, pady=(0, SECTION_GAP))

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)

        ttk.Button(
            button_frame,
            text="Rename",
            command=lambda: self._choose(defaults.COLLISION_POLICY_RENAME),
        ).pack(side=tk.LEFT, padx=(0, GAP))
        ttk.Button(
            button_frame,
            text="Overwrite",
            command=lambda: self._choose(defaults.COLLISION_POLICY_OVERWRITE),
        ).pack(side=tk.LEFT, padx=(0, GAP))
        ttk.Button(
            button_frame,
            text="Skip",
            command=lambda: self._choose(defaults.COLLISION_POLICY_SKIP),
        ).pack(side=tk.LEFT)

        self.window.protocol("WM_DELETE_WINDOW", lambda: self._choose(defaults.COLLISION_POLICY_SKIP))
        self.window.bind("<Escape>", lambda _event: self._choose(defaults.COLLISION_POLICY_SKIP))

        center_on_screen(self.window)

    def _choose(self, action: str) -> None:
        self._result = (action, self._apply_all.get())
        self.window.destroy()

    def show(self) -> tuple[str, bool]:
        """Show the dialog and return (action, apply_to_all)."""
        self.window.wait_window()
        if self._result is None:
            return defaults.COLLISION_POLICY_SKIP, False
        return self._result
