#!/usr/bin/env python3
"""
Log Window module for Archimedius application.
Provides a separate window for displaying and managing application logs.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import logging

import defaults
from gui.theme import GAP, WINDOW_PADDING

class LogWindow:
    """Separate window for displaying logs."""
    
    def __init__(self, parent, logger=None):
        self.parent = parent
        self.logger = logger or logging.getLogger("MediaOrganizer")
        self.window = tk.Toplevel(parent)
        self.window.title("Archimedius Logs")
        self.window.geometry(defaults.DEFAULT_WINDOW_SIZES["log_window"])
        self.window.minsize(400, 300)
        
        self.window.protocol("WM_DELETE_WINDOW", self.hide)
        
        button_frame = ttk.Frame(
            self.window, padding=(WINDOW_PADDING, GAP, WINDOW_PADDING, WINDOW_PADDING)
        )
        button_frame.pack(fill=tk.X, side=tk.BOTTOM)

        main_frame = ttk.Frame(
            self.window, padding=(WINDOW_PADDING, WINDOW_PADDING, WINDOW_PADDING, 0)
        )
        main_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(main_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.log_text = tk.Text(main_frame, wrap=tk.WORD, padx=GAP, pady=GAP)
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar.config(command=self.log_text.yview)
        self.log_text.config(yscrollcommand=scrollbar.set)

        shortcut_label = ttk.Label(button_frame, text="Shortcut: Ctrl+L")
        shortcut_label.pack(side=tk.LEFT)
        
        clear_button = ttk.Button(
            button_frame, text="Clear Logs", command=self.clear_logs
        )
        clear_button.pack(side=tk.RIGHT)
        
        self._create_tooltip(clear_button, "Clear all log entries (this cannot be undone)")
        
        self.window.bind("<Control-l>", lambda _: self.clear_logs())
        
        self._setup_text_logging()
        
        self.hide()
    
    def _setup_text_logging(self):
        class TextHandler(logging.Handler):
            def __init__(self, text_widget):
                logging.Handler.__init__(self)
                self.text_widget = text_widget

            def emit(self, record):
                msg = self.format(record)

                def append_on_gui_thread():
                    self.text_widget.configure(state="normal")
                    self.text_widget.insert(tk.END, msg + "\n")
                    self.text_widget.see(tk.END)
                    self.text_widget.configure(state="disabled")

                self.text_widget.after(0, append_on_gui_thread)

        text_handler = TextHandler(self.log_text)
        text_handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
        self.logger.addHandler(text_handler)

        self.log_text.configure(state="disabled")
    
    def clear_logs(self):
        """Clear the log text widget."""
        if messagebox.askyesno("Confirm Clear", "Are you sure you want to clear all logs?"):
            self.log_text.configure(state="normal")
            self.log_text.delete(1.0, tk.END)
            self.log_text.configure(state="disabled")
            self.logger.info("Log window cleared")
    
    def show(self):
        """Show the log window."""
        self.window.deiconify()
        self.window.lift()
    
    def hide(self):
        """Hide the log window."""
        self.window.withdraw()

    def _create_tooltip(self, widget, text):
        def enter(_):
            x, y, _, _ = widget.bbox("insert")
            x += widget.winfo_rootx() + 25
            y += widget.winfo_rooty() + 25
            
            self.tooltip = tk.Toplevel(widget)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f"+{x}+{y}")
            
            label = ttk.Label(self.tooltip, text=text, justify=tk.LEFT,
                             background="#ffffe0", relief=tk.SOLID, borderwidth=1,
                             wraplength=250)
            label.pack(padx=3, pady=3)
            
        def leave(_):
            if hasattr(self, "tooltip"):
                self.tooltip.destroy()
                
        widget.bind("<Enter>", enter)
        widget.bind("<Leave>", leave) 