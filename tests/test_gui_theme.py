"""Tests for the shared GUI theme helpers and the look they guarantee."""

from tkinter import font as tkfont
from tkinter import ttk

from gui import theme
from gui.scrollable_frame import ScrollableFrame


def _style_option(widget, option):
    return ttk.Style().lookup(widget.cget("style") or widget.winfo_class(), option)


class TestStockWidgetStyling:
    def test_progress_bar_fill_differs_from_its_trough(self, gui):
        fill = _style_option(gui.progress_bar, "background")
        trough = _style_option(gui.progress_bar, "troughcolor")

        assert fill and fill != trough

    def test_primary_action_is_styled_apart_from_other_buttons(self, gui):
        assert gui.copy_button.cget("style") != gui.move_button.cget("style")

    def test_tree_rows_are_taller_than_a_line_of_text(self, gui):
        line_height = tkfont.nametofont("TkDefaultFont").metrics("linespace")

        for dark_mode in (False, True):
            gui.apply_theme(dark_mode)
            assert int(ttk.Style().lookup("Treeview", "rowheight")) > line_height


class TestWindowSizing:
    def test_minimum_size_fits_everything_the_window_asks_for(self, gui):
        minimum_width, minimum_height = gui.root.minsize()

        assert minimum_width >= gui.root.winfo_reqwidth()
        assert minimum_height >= gui.root.winfo_reqheight()


class TestLinkColor:
    def test_link_color_follows_the_theme(self, gui):
        gui.apply_theme(False)
        assert theme.link_color(gui.root) == theme.LIGHT_LINK_COLOR

        gui.apply_theme(True)
        assert theme.link_color(gui.root) == theme.DARK_LINK_COLOR


class TestScaledFont:
    def test_size_is_relative_to_the_default_font(self, gui):
        default_size = tkfont.nametofont("TkDefaultFont").actual("size")

        family, size, weight = theme.scaled_font(4, "bold")

        assert abs(size) == abs(default_size) + 4
        assert weight == "bold"
        assert family == tkfont.nametofont("TkDefaultFont").actual("family")


class TestScrollableFrame:
    def test_body_is_resized_to_the_width_of_the_visible_area(self, gui):
        scrollable = ScrollableFrame(gui.root)
        ttk.Label(scrollable.body, text="row").pack()
        scrollable.place(x=0, y=0, width=320, height=120)
        gui.root.update()

        scrollable._canvas.event_generate("<Configure>", width=300, height=120)
        gui.root.update()

        body_item = scrollable._canvas.find_all()[0]
        assert int(scrollable._canvas.itemcget(body_item, "width")) == 300
