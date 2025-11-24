"""Utilities for loading and rendering SVG icons in the UI."""

from __future__ import annotations

import html
from functools import lru_cache
from pathlib import Path
from typing import Optional


ICON_DIR = Path(__file__).resolve().parent.parent / "assets" / "icons"


@lru_cache(maxsize=None)
def _icon_path(name: str) -> Path:
    """Return the absolute path for an icon name."""
    path = ICON_DIR / f"{name}.svg"
    if not path.exists():
        available = sorted(p.stem for p in ICON_DIR.glob("*.svg"))
        message = f"Icon '{name}' not found. Available icons: {', '.join(available)}"
        raise ValueError(message)
    return path


@lru_cache(maxsize=None)
def _icon_markup(name: str) -> str:
    """Read and cache the raw SVG markup for an icon."""
    return _icon_path(name).read_text(encoding="utf-8").strip()


def get_icon_path(name: str) -> str:
    """Return the filesystem path to an icon for APIs expecting an image path."""
    return str(_icon_path(name))


def icon_markup(
    name: str,
    *,
    alt: Optional[str] = None,
    size: Optional[int] = 20,
    decorative: bool = False,
    classes: Optional[str] = None,
) -> str:
    """Return inline HTML markup that renders an icon span.

    Args:
            name: Icon file stem inside ``assets/icons``.
            alt: Accessible label. Derived from ``name`` if not provided.
            size: Pixel size for the icon container. ``None`` preserves inherited size.
            decorative: When True, hide the icon from assistive tech.
            classes: Extra CSS classes to append to the wrapper span.
    """

    svg = _icon_markup(name)
    alt_label = alt or name.replace("-", " ").title()
    escaped_label = html.escape(alt_label)
    aria_attr = 'aria-hidden="true"' if decorative else f'role="img" aria-label="{escaped_label}"'
    class_list = ["ui-icon"]
    if classes:
        class_list.extend(classes.split())
    class_attr = " ".join(class_list)
    size_attr = f' style="width:{size}px;height:{size}px"' if size else ""
    return f'<span class="{class_attr}" {aria_attr}{size_attr}>{svg}</span>'


__all__ = ["icon_markup", "get_icon_path"]
