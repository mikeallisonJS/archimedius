import defaults


def test_tooltip_colors_differ_by_theme():
    assert defaults.tooltip_colors(True) is defaults.DARK_TOOLTIP_COLORS
    assert defaults.tooltip_colors(False) is defaults.LIGHT_TOOLTIP_COLORS


def test_tooltip_and_menu_palettes_have_expected_keys():
    assert set(defaults.DARK_TOOLTIP_COLORS) == {"bg", "fg", "border"}
    assert set(defaults.LIGHT_TOOLTIP_COLORS) == {"bg", "fg", "border"}
    assert set(defaults.LIGHT_MENU_COLORS) == {"bg", "fg", "active_bg", "active_fg"}
