# Components (Plain HTML)

This project does not use a frontend framework. "Components" are implemented as shared patterns across pages.

## Shared UI patterns

- **App shell / sidebar navigation**: used across most files in `pages/` and integrated into `home.html`.
- **Auth/session UI behavior**: `assets/js/auth.js`
- **Home page interactions**: `assets/js/home-travel.js`
- **Shared styles**:
  - `assets/css/tokens.css` (design tokens)
  - `assets/css/brand.css` (brand/base)
  - `assets/css/ui.css` (UI primitives)
  - `assets/css/app-shell.css` (shared app shell styles extracted from duplicated page blocks)
  - `assets/css/app-page-shared.css` / `assets/css/app-page-common.css` (shared app-page blocks)

## Maintenance guidance

- When changing the shared app shell, update the shared CSS/JS first, then verify representative pages (`home.html`, `pages/overview.html`, `pages/pricing.html`, `pages/studio.html`, `pages/sign-in.html`).
- Keep page-specific styles in the page only when they are truly unique.
- Prefer adding reusable styles/scripts under `assets/` instead of duplicating large inline blocks.
