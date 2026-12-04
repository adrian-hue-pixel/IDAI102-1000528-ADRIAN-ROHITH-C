"""Theme-aware cached SVG illustrations used by page views."""

import streamlit as st

import turtle_svg
from tilly_svg import mascot_svg


@st.cache_data(show_spinner=False)
def cached_mascot_svg(mood: str, theme: str, animate: bool) -> str:
    return mascot_svg(mood, theme, animate=animate)


@st.cache_data(show_spinner=False)
def cached_plant_svg(leaves: int, theme: str, animate: bool, *, fruit: bool = False) -> str:
    return turtle_svg.plant_svg(leaves, theme, animate, fruit=fruit)


def monthly_plant(entries: int, goal_ratio: float) -> tuple[int, bool, str]:
    """Choose the plant's growth stage from the selected month's footprint."""
    if not entries:
        return 2, False, "Log a purchase to see your monthly plant change."
    if goal_ratio > 1:
        return 1, False, "Small sprout · above your personal monthly goal."
    if goal_ratio <= 0.6:
        return 8, True, "Fruit-bearing plant · at or below 60% of your monthly goal."
    return 4, False, "Growing plant · within your personal monthly goal."


@st.cache_data(show_spinner=False)
def cached_footprint_svg(
    n_prints: int, theme: str, animate: bool, total: int = 8
) -> str:
    return turtle_svg.footprint_svg(n_prints, theme, animate, total=total)


@st.cache_data(show_spinner=False)
def cached_garden_svg(level: int, theme: str, animate: bool) -> str:
    return turtle_svg.garden_svg(level, theme, animate)


@st.cache_data(show_spinner=False)
def cached_main_tree_svg(leaves: int, fruit: bool, theme: str, animate: bool) -> str:
    return turtle_svg.main_tree_svg(leaves, fruit, theme, animate)
