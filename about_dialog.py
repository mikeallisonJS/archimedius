#!/usr/bin/env python3
"""
About Dialog for the Archimedius application.
Displays information about the application, version, and credits.
"""

import tkinter as tk
from tkinter import ttk
import webbrowser

import defaults
from gui.theme import (
    DIALOG_PADDING,
    GAP,
    GAP_TIGHT,
    SECTION_GAP,
    center_on_screen,
    link_color,
    scaled_font,
)

DESCRIPTION_WRAP_WIDTH = 400


class AboutDialog:
    """Dialog window showing information about the Archimedius application."""

    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title(f"About {defaults.APP_NAME}")
        self.window.resizable(False, False)
        self.window.transient(parent)
        self.window.grab_set()

        content_frame = ttk.Frame(self.window, padding=(DIALOG_PADDING * 2, DIALOG_PADDING))
        content_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(
            content_frame,
            text=defaults.APP_NAME,
            font=scaled_font(6, "bold"),
        ).pack()

        ttk.Label(
            content_frame,
            text=f"Version {defaults.APP_VERSION}",
        ).pack(pady=(GAP_TIGHT, SECTION_GAP))

        description_text = (
            f"{defaults.APP_NAME} is a tool to organize media files based on their metadata. "
            "It can organize audio, video, image, and eBook files into a structured directory "
            "hierarchy using customizable templates."
        )
        ttk.Label(
            content_frame,
            text=description_text,
            wraplength=DESCRIPTION_WRAP_WIDTH,
            justify=tk.CENTER,
        ).pack(pady=(0, SECTION_GAP))

        ttk.Separator(content_frame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=(0, SECTION_GAP))

        ttk.Label(
            content_frame,
            text=f"Created by {defaults.APP_AUTHOR}",
        ).pack()

        ttk.Label(
            content_frame,
            text="© 2025 Mike Allison - MIT License",
        ).pack(pady=(GAP_TIGHT, GAP))

        website_frame = ttk.Frame(content_frame)
        website_frame.pack()

        ttk.Label(website_frame, text="Website:").pack(side=tk.LEFT, padx=(0, GAP_TIGHT))

        website_link = ttk.Label(
            website_frame,
            text=defaults.APP_WEBSITE,
            font=scaled_font(0, "underline"),
            foreground=link_color(self.window),
            cursor="hand2",
        )
        website_link.pack(side=tk.LEFT)
        website_link.bind("<Button-1>", lambda e: webbrowser.open(defaults.APP_WEBSITE))

        close_button = ttk.Button(
            content_frame,
            text="Close",
            command=self.window.destroy,
        )
        close_button.pack(pady=(DIALOG_PADDING, 0))

        close_button.focus_set()

        self.window.bind("<Escape>", lambda e: self.window.destroy())

        center_on_screen(self.window)

        parent.wait_window(self.window)
