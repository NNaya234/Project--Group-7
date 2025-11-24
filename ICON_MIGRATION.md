## Icon Migration Guide

### Objectives
- Replace emoji usage across the product with a consistent vector icon system.
- Improve accessibility by providing semantic labels and avoiding color-only indicators.
- Align Streamlit UI and documentation assets under a shared visual language.

### Icon Library
- Source: Custom SVG set stored under `assets/icons/`
- Style: 24×24 viewbox, 1.6 stroke width, rounded stroke line joins
- Palette: Inherit current text color; tinted via CSS wrappers

### Implementation Summary
- Added `src/icons.py` utility for loading icons, resolving file paths, and generating inline markup (`icon_markup`, `get_icon_path`).
- Wired Streamlit app to use icon helpers for headings, stat cards, alerts, and status badges.
- Introduced layout CSS for consistent spacing, typography, and thematic color tokens.

### Streamlit Mapping
| Previous Emoji | Replacement Icon | Key Usage |
|----------------|------------------|-----------|
| Legacy Emoji | Replacement Icon | Key Usage |
|--------------|------------------|-----------|
| Package emoji (legacy) | `box.svg` | Page title, page icon, documentation references |
| Warning / danger emojis (legacy) | `alert-triangle.svg`, `alert-circle.svg` | Dashboard alerts, status badges |
| Success emoji (legacy) | `check.svg` | Success badges, checklist items |
| Launch emoji (legacy) | `rocket.svg` | Quick start, installation guides |
| Target emoji (legacy) | `target.svg` | Goals, primary steps |
| Analytics emoji (legacy) | `chart.svg` | Stats headings, data sections |
| Documentation emoji (legacy) | `book.svg` | Documentation references |
| Testing emoji (legacy) | `test-tube.svg` | Testing sections |
| Folder emoji (legacy) | `folder.svg` | Project structure |
| Communication emojis (legacy) | `phone.svg`, `chat.svg` | Support & contact |

See `assets/icons/` for the complete catalogue.

### Usage Guidelines
- Prefer the helper functions in `src/icons.py` to ensure caching and accessibility attributes.
- Use `icon_markup(name, decorative=True)` for purely visual icons inside headings.
- Provide descriptive `alt` text when icons convey meaning.
- For docs, embed SVGs using `<img src="assets/icons/..." alt="..." width="..." height="...">`.
- Avoid mixing emojis with the new iconography to maintain visual consistency.

### Future Enhancements
- Add dark mode considerations by adjusting CSS token values.
- Provide icon sprite sheet if performance becomes a concern.
- Document icon usage patterns in `CONTRIBUTING.md` to guide contributors.
