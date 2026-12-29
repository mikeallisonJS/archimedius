#!/usr/bin/env python3
"""
Help Dialog for the Archimedius application.
Provides a comprehensive help system for users.
"""

import tkinter as tk
from tkinter import ttk
import webbrowser

import defaults
from gui.scrollable_frame import ScrollableFrame
from gui.theme import (
    GAP,
    GAP_TIGHT,
    GAP_WIDE,
    PANEL_PADDING,
    SECTION_GAP,
    WINDOW_PADDING,
    link_color,
    scaled_font,
    wrap_to_width,
)

HELP_WINDOW_WIDTH = 720
HELP_WINDOW_HEIGHT = 600
DESCRIPTION_INDENT = 16

GETTING_STARTED_INTRO = (
    f"{defaults.APP_NAME} helps you organize your media files (audio, video, images, and eBooks) "
    "based on their metadata. This guide will help you get started with the basic features."
)

TEMPLATES_INTRO = (
    "Templates determine how your files will be organized. They use placeholders (enclosed in curly braces) "
    "that will be replaced with actual metadata from your files. For example, {artist}/{album}/{filename} "
    "would organize music files by artist, then by album."
)

FILE_TYPES_INTRO = (
    f"{defaults.APP_NAME} supports various file types across different media categories. "
    "You can select which file types to include in the organization process using the checkboxes in the 'File Type Filters' section."
)

TIPS_INTRO = (
    "Here are some helpful tips to get the most out of Archimedius."
)

TROUBLESHOOTING_INTRO = (
    "If you encounter issues while using Archimedius, here are solutions to some common problems."
)

BASIC_STEPS = (
    ("1. Select Source Directory", 
     "Click the 'Browse...' button next to 'Source Directory' to select the folder containing your media files."),
    ("2. Select Output Directory", 
     "Click the 'Browse...' button next to 'Output Directory' to select where you want your organized files to be placed."),
    ("3. Choose File Types", 
     "Select which types of media files you want to organize by checking the appropriate boxes in the 'File Type Filters' section."),
    ("4. Configure Templates", 
     "Set up organization templates for each media type using the tabs in the 'Organization Templates' section."),
    ("5. Generate Preview", 
     "Click the 'Analyze' button to see a preview of how your files will be organized."),
    ("6. Start Organization", 
     "Click 'Copy All' to copy files to the new structure, or 'Move All' to move them.")
)

INTERFACE_SECTIONS = (
    ("Source and Output Directories", 
     "At the top of the window, you can select the source directory (where your files are located) and the output directory (where organized files will be placed)."),
    ("File Type Filters", 
     "This section allows you to select which types of files to include in the organization process. You can select all files of a type or individual extensions."),
    ("Organization Templates", 
     "This section lets you define how files should be organized using placeholders for metadata. Different tabs allow you to set templates for each media type."),
    ("Preview", 
     "The central area shows a preview of how your files will be organized, with source and destination paths."),
    ("Progress", 
     "The bottom section shows progress information during the organization process.")
)

COMMON_PLACEHOLDERS = (
    ("{filename}", "Original filename without extension"),
    ("{extension}", "File extension (e.g., mp3, jpg)"),
    ("{file_type}", "Type of file (audio, video, image, ebook)"),
    ("{size}", "File size in bytes"),
    ("{creation_date}", "File creation date (YYYY-MM-DD)"),
    ("{creation_year}", "Year of file creation (YYYY)"),
    ("{creation_month}", "Month of file creation (01-12)"),
    ("{creation_month_name}", "Month name of file creation (January, February, etc.)"),
)

AUDIO_PLACEHOLDERS = (
    ("{title}", "Song title"),
    ("{artist}", "Artist name"),
    ("{album}", "Album name"),
    ("{year}", "Release year"),
    ("{genre}", "Music genre"),
    ("{track}", "Track number"),
    ("{duration}", "Song duration"),
    ("{bitrate}", "Audio bitrate"),
)

IMAGE_PLACEHOLDERS = (
    ("{width}", "Image width in pixels"),
    ("{height}", "Image height in pixels"),
    ("{format}", "Image format (e.g., JPEG, PNG)"),
    ("{camera_make}", "Camera manufacturer"),
    ("{camera_model}", "Camera model"),
    ("{date_taken}", "Date when the photo was taken"),
)

EBOOK_PLACEHOLDERS = (
    ("{title}", "Book title"),
    ("{author}", "Author name"),
    ("{year}", "Publication year"),
    ("{genre}", "Book genre"),
)

EXAMPLE_TEMPLATES = (
    (
        "{file_type}/{artist}/{album}/{filename}",
        "Organizes by file type, then artist, then album",
    ),
    (
        "Music/{year}/{artist} - {title}.{extension}",
        "Organizes music by year, then artist-title",
    ),
    (
        "{file_type}/{creation_year}/{creation_month_name}/{filename}",
        "Organizes by file type, year, and month",
    ),
    (
        "Photos/{creation_year}/{creation_month}/{filename}",
        "Organizes photos by year and month number",
    ),
    (
        "{author}/{title}/{filename}",
        "Organizes eBooks by author and title",
    ),
)

FILE_TYPE_CATEGORIES = (
    ("Audio Files", 
     "Audio files contain music or other sound recordings. The application can extract metadata such as artist, album, title, and genre.",
     ["MP3", "FLAC", "M4A", "AAC", "OGG", "WAV"]),
    ("Video Files", 
     "Video files contain moving images and usually audio. The application can extract metadata such as title, duration, and creation date.",
     ["MP4", "MKV", "AVI", "MOV", "WMV"]),
    ("Image Files", 
     "Image files contain still pictures. The application can extract metadata such as dimensions, camera information, and date taken.",
     ["JPG/JPEG", "PNG", "GIF", "BMP", "TIFF"]),
    ("eBook Files", 
     "eBook files contain digital books. The application can extract metadata such as title, author, and publication date.",
     ["PDF", "EPUB", "MOBI", "AZW"])
)

TIPS = (
    ("Preview Before Organizing", 
     "Always use the 'Analyze' button to preview how your files will be organized before starting the actual organization process."),
    ("Path Collisions", 
     "If multiple files would use the same destination path, set your preferred collision policy under Preferences > General. "
     "Choose 'Ask for each collision' to decide per file during the run."),
    ("Backup Your Files", 
     "When first using the application, use the 'Copy All' option instead of 'Move All' to ensure your original files remain intact until you're confident with the results."),
    ("Customize Templates for Each Media Type", 
     "Different media types have different metadata. Use the tabs in the 'Organization Templates' section to set appropriate templates for each type."),
    ("Use the Placeholders Help", 
     "Click the 'Placeholders Help' button in the templates section to see all available placeholders and examples."),
    ("Save Your Settings", 
     "Your settings are automatically saved, but you can manually save them using Settings > Save Settings if you've made changes you want to keep."),
    ("Check the Logs", 
     "If something doesn't work as expected, check the logs (View > Show Logs) for more detailed information about what happened."),
    ("Auto-Preview", 
     "Enable auto-preview in the preferences to automatically see how your files will be organized whenever you change settings."),
    ("Organize by Date", 
     "For photos and videos, organizing by creation date (e.g., {creation_year}/{creation_month_name}) is often a good approach."),
    ("Organize Music by Metadata", 
     "For music files, organizing by artist and album (e.g., {artist}/{album}) helps keep your collection well-structured."),
    ("Use Full Paths", 
     "Enable 'Show Full Paths' in the preferences to see the complete file paths in the preview.")
)

PROBLEMS = (
    ("No Files Found", 
     "If no files are found in the source directory, check that you've selected the correct directory and that you've enabled the appropriate file types in the 'File Type Filters' section."),
    ("Missing Metadata", 
     "If metadata is missing (shown as 'Unknown' in the organized path), the file may not contain that metadata. Try using different placeholders in your template."),
    ("Organization Process is Slow", 
     "Processing large numbers of files, especially video files, can take time. Be patient, and check the progress indicator at the bottom of the window."),
    ("Application Freezes", 
     "If the application appears to freeze during organization, it may be processing a large file. Check the logs (View > Show Logs) for more information."),
    ("Destination Path Already Exists", 
     "When two files would land at the same destination path, Archimedius applies your path collision policy from Preferences. "
     "You can ask for each collision, rename automatically, overwrite the existing file, or skip the transfer. "
     "When prompted, you can apply your choice to all remaining collisions in the run."),
    ("Permission Errors", 
     "If you encounter permission errors, make sure you have the necessary permissions to read from the source directory and write to the output directory."),
    ("Metadata Not Extracted Correctly", 
     "Some files may have incomplete or incorrect metadata. You can use tools like MP3Tag (for audio) or ExifTool (for images) to fix the metadata before organizing."),
    ("Application Crashes", 
     "If the application crashes, check the log file (media_organizer.log) for error messages. You may need to install additional dependencies for certain file types."),
    ("Templates Not Working", 
     "Make sure your templates use valid placeholders enclosed in curly braces {}. Check the 'Templates' tab in this help dialog for a list of valid placeholders.")
)


class HelpDialog:
    """Dialog window showing help information for the Archimedius application."""

    def __init__(self, parent):
        self.window = tk.Toplevel(parent)
        self.window.title(f"{defaults.APP_NAME} Help")
        self.window.minsize(600, 500)
        self.window.transient(parent)
        self.window.grab_set()

        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (HELP_WINDOW_WIDTH // 2)
        y = (self.window.winfo_screenheight() // 2) - (HELP_WINDOW_HEIGHT // 2)
        self.window.geometry(f"{HELP_WINDOW_WIDTH}x{HELP_WINDOW_HEIGHT}+{max(x, 0)}+{max(y, 0)}")

        main_frame = ttk.Frame(self.window, padding=WINDOW_PADDING)
        main_frame.pack(fill=tk.BOTH, expand=True)

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=(GAP_WIDE, 0))

        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self._create_getting_started_tab()
        self._create_templates_tab()
        self._create_file_types_tab()
        self._create_tips_tab()
        self._create_troubleshooting_tab()

        docs_link = ttk.Label(
            button_frame,
            text="Online Documentation",
            font=scaled_font(0, "underline"),
            foreground=link_color(self.window),
            cursor="hand2",
        )
        docs_link.pack(side=tk.LEFT)
        docs_link.bind("<Button-1>", lambda e: webbrowser.open(defaults.APP_WEBSITE))

        close_button = ttk.Button(
            button_frame,
            text="Close",
            command=self.window.destroy,
        )
        close_button.pack(side=tk.RIGHT)

        close_button.focus_set()

        self.window.bind("<Escape>", lambda e: self.window.destroy())

        parent.wait_window(self.window)

    def _add_tab(self, tab_title, heading, intro):
        tab = ScrollableFrame(self.notebook, padding=SECTION_GAP)
        self.notebook.add(tab, text=tab_title)
        ttk.Label(tab.body, text=heading, font=scaled_font(3, "bold")).pack(anchor=tk.W)
        self._wrapping_label(tab.body, intro).pack(fill=tk.X, pady=(GAP, SECTION_GAP))
        return tab.body

    def _wrapping_label(self, parent, text, **label_options):
        label = ttk.Label(parent, text=text, justify=tk.LEFT, anchor=tk.W, **label_options)
        wrap_to_width(label)
        return label

    def _section(self, parent, title):
        section = ttk.LabelFrame(parent, text=title, padding=PANEL_PADDING)
        section.pack(fill=tk.X, pady=(0, SECTION_GAP))
        return section

    def _titled_entries(self, parent, entries):
        for index, (title, description) in enumerate(entries):
            entry_frame = ttk.Frame(parent)
            entry_frame.pack(fill=tk.X, pady=(0 if index == 0 else GAP_WIDE, 0))
            ttk.Label(entry_frame, text=title, font=scaled_font(0, "bold")).pack(anchor=tk.W)
            self._wrapping_label(entry_frame, description).pack(
                fill=tk.X, padx=(DESCRIPTION_INDENT, 0), pady=(GAP_TIGHT, 0)
            )

    def _placeholder_table(self, parent, placeholders):
        parent.columnconfigure(1, weight=1)
        for row, (placeholder, description) in enumerate(placeholders):
            ttk.Label(parent, text=placeholder, font=scaled_font(0, "bold")).grid(
                row=row, column=0, sticky=tk.NW, padx=(0, SECTION_GAP), pady=GAP_TIGHT
            )
            self._wrapping_label(parent, description).grid(
                row=row, column=1, sticky=tk.EW, pady=GAP_TIGHT
            )

    def _create_getting_started_tab(self):
        body = self._add_tab(
            "Getting Started", "Getting Started with Archimedius", GETTING_STARTED_INTRO
        )
        self._titled_entries(self._section(body, "Basic Steps"), BASIC_STEPS)
        self._titled_entries(self._section(body, "Interface Overview"), INTERFACE_SECTIONS)

    def _create_templates_tab(self):
        body = self._add_tab("Templates", "Organization Templates", TEMPLATES_INTRO)
        self._placeholder_table(self._section(body, "Common Placeholders"), COMMON_PLACEHOLDERS)
        self._placeholder_table(self._section(body, "Audio Placeholders"), AUDIO_PLACEHOLDERS)
        self._placeholder_table(self._section(body, "Image Placeholders"), IMAGE_PLACEHOLDERS)
        self._placeholder_table(self._section(body, "eBook Placeholders"), EBOOK_PLACEHOLDERS)

        examples_section = self._section(body, "Example Templates")
        for index, (template, description) in enumerate(EXAMPLE_TEMPLATES):
            example_frame = ttk.Frame(examples_section)
            example_frame.pack(fill=tk.X, pady=(0 if index == 0 else GAP_WIDE, 0))
            self._wrapping_label(example_frame, template, font=scaled_font(0, "bold")).pack(
                fill=tk.X
            )
            self._wrapping_label(example_frame, description).pack(fill=tk.X, pady=(GAP_TIGHT, 0))

    def _create_file_types_tab(self):
        body = self._add_tab("File Types", "Supported File Types", FILE_TYPES_INTRO)
        for category, description, formats in FILE_TYPE_CATEGORIES:
            category_frame = self._section(body, category)
            self._wrapping_label(category_frame, description).pack(fill=tk.X, pady=(0, GAP))
            self._wrapping_label(
                category_frame,
                "Supported formats: " + ", ".join(formats),
                font=scaled_font(0, "italic"),
            ).pack(fill=tk.X)

    def _create_tips_tab(self):
        body = self._add_tab("Tips & Tricks", "Tips & Tricks", TIPS_INTRO)
        self._titled_entries(body, TIPS)

    def _create_troubleshooting_tab(self):
        body = self._add_tab("Troubleshooting", "Troubleshooting", TROUBLESHOOTING_INTRO)
        self._titled_entries(body, PROBLEMS)
