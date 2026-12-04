"""
Defaults module for Archimedius.

This module defines all default values used throughout the application.
Centralizing these values makes the application more maintainable and configurable.
"""

import logging

APP_NAME = "Archimedius"
APP_VERSION = "0.1.4"
APP_AUTHOR = "Mike Allison"
APP_WEBSITE = "https://mikeallisonjs.com"
APP_EMAIL = "support@mikeallisonjs.com"

DEFAULT_EXTENSIONS = {
    "audio": [".mp3", ".flac", ".m4a", ".aac", ".ogg", ".wav"],
    "video": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
    "image": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff"],
    "ebook": [".epub", ".pdf", ".mobi", ".azw", ".azw3", ".fb2"],
}

DEFAULT_TEMPLATES = {
    "audio": "{creation_year}/{genre}/{filename}",
    "video": "{creation_year}/{filename}",
    "image": "{creation_year}/{filename}",
    "ebook": "{author}/{title}/{filename}",
}

EXCLUDE_UNKNOWN_DEFAULT = True

DEFAULT_EXCLUDE_UNKNOWN = {
    "audio": EXCLUDE_UNKNOWN_DEFAULT,
    "video": EXCLUDE_UNKNOWN_DEFAULT,
    "image": EXCLUDE_UNKNOWN_DEFAULT,
    "ebook": EXCLUDE_UNKNOWN_DEFAULT,
}

COLLISION_POLICY_PROMPT = "prompt"
COLLISION_POLICY_RENAME = "rename"
COLLISION_POLICY_OVERWRITE = "overwrite"
COLLISION_POLICY_SKIP = "skip"
COLLISION_POLICIES = (
    COLLISION_POLICY_PROMPT,
    COLLISION_POLICY_RENAME,
    COLLISION_POLICY_OVERWRITE,
    COLLISION_POLICY_SKIP,
)
COLLISION_POLICY_LABELS = {
    COLLISION_POLICY_PROMPT: "Ask for each collision",
    COLLISION_POLICY_RENAME: "Rename automatically",
    COLLISION_POLICY_OVERWRITE: "Overwrite existing file",
    COLLISION_POLICY_SKIP: "Skip file",
}

DEFAULT_SETTINGS = {
    "show_full_paths": False,
    "auto_save_enabled": True,
    "auto_preview_enabled": True,
    "logging_level": "INFO",
    "dark_mode": False,
    "exclude_unknown": DEFAULT_EXCLUDE_UNKNOWN,
    "collision_policy": COLLISION_POLICY_PROMPT,
}

LOGGING_LEVELS = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}

DEFAULT_WINDOW_SIZES = {
    "main_window": "800x800",
    "help_window": "600x500",
    "log_window": "600x400",
    "about_dialog": "500x450",
}

DEFAULT_PATHS = {
    "settings_file": "archimedius_settings.json",
    "log_file": "archimedius.log",
}
LIGHT_MENU_COLORS = {
    "bg": "#f5f5f5",
    "fg": "#1a1a1a",
    "active_bg": "#e6e6e6",
    "active_fg": "#111111",
}

DARK_TOOLTIP_COLORS = {"bg": "#2b2b2b", "fg": "#e6e6e6", "border": "#4a4a4a"}
LIGHT_TOOLTIP_COLORS = {"bg": "#fff8d6", "fg": "#1a1a1a", "border": "#c7c7c7"}


def tooltip_colors(dark_mode):
    return DARK_TOOLTIP_COLORS if dark_mode else LIGHT_TOOLTIP_COLORS
