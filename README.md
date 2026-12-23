# AI Job Mixer Website

Static HTML/CSS/JS website for AI Job Mixer.

## Run locally

From the project root:

```bash
python3 -m http.server 8080 --bind 127.0.0.1
```

Then open:

- http://localhost:8080/ (redirects to `home.html`)
- http://localhost:8080/home.html (main app/landing experience)

## Project structure

```text
.
├── index.html                 # Entry point (redirects to home.html)
├── home.html                  # Main product page (signed-in app shell + home experience)
├── landing.html               # Legacy/compat redirect to home.html
├── vercel.json                # Vercel rewrite/header config
├── pages/                     # Product pages (app screens, public pages, legal/support)
│   ├── all-tools.html
│   ├── career-news.html
│   ├── contact.html
│   ├── courses.html
│   ├── dashboard.html         # Compatibility redirect to home.html#find
│   ├── faq.html
│   ├── linkedin.html
│   ├── marketplace.html
│   ├── onboarding.html
│   ├── overview.html
│   ├── portfolio-public.html
│   ├── portfolios.html
│   ├── pricing.html
│   ├── privacy.html
│   ├── profile.html
│   ├── progress.html
│   ├── purchases.html
│   ├── quiz.html
│   ├── remote-jobs.html
│   ├── settings.html
│   ├── sign-in.html
│   ├── studio.html
│   ├── style-guide.html
│   ├── support.html
│   └── terms.html
├── assets/
│   ├── css/                   # Styles
│   │   ├── tokens.css         # Design tokens
│   │   ├── brand.css          # Brand/global styles
│   │   ├── ui.css             # Shared UI styles
│   │   ├── app-pages.css      # App page styles
│   │   ├── app-shell.css      # Shared extracted app-shell styles (used by app pages)
│   │   ├── app-page-shared.css# Shared extracted app-page styles
│   │   ├── app-page-common.css# Shared extracted app-page styles
│   │   ├── legal-page.css    # Shared legal page styles
│   │   ├── home-travel.css    # Home page styles
│   │   └── cv-letters.css     # CV/letters styles
│   ├── js/                    # Scripts
│   │   ├── auth.js            # Auth/session/UI behavior
│   │   └── home-travel.js     # Home page behavior
│   └── images/                # Images/icons
├── components/                # Shared UI notes/snippets (plain HTML project)
│   └── README.md
├── docs/                      # Project docs/audits
│   └── DESIGN-AUDIT.md
└── design/                    # Design source/export artifacts (not runtime app code)
    ├── figma/
    └── exports/
```

## Notes

- This project is intentionally plain HTML, CSS, and JavaScript (no framework/build step).
- `home.html` contains the main experience; many app pages in `pages/` share the same shell/layout patterns.
- Shared duplicated CSS blocks were extracted into `assets/css/app-shell.css`, `assets/css/app-page-shared.css`, `assets/css/app-page-common.css`, and `assets/css/legal-page.css` to reduce repetition.
- `design/` contains source/export artifacts and is not required for runtime.

## Folder map

```
/                     Live site pages (index.html = home, about.html, studio.html …).
                      Every page is self-contained: CSS, JS, icons and images are inline.
pages/                Redirect stubs so old /pages/*.html links still work.
assets/
  brand/              Logo mark (light, dark) and favicon, SVG.
  images/             Photos and illustrations (sponsor logo, team photo, room art).
  icons/hugeicons/    Icon font source (already inlined into the pages).
  js/                 Source copies of shared scripts (already inlined into the pages).
design/
  logo/               Official logo + 3D / on-dark / on-light versions.
  mockups/            Logo-in-use mockup sheet.
  billboards/         Out-of-home mockups (lobby, billboard, lightbox …).
  photos/             Stock photos used to build the mockups.
  scripts/            Python builders for the files above (run from design/).
  exports/            Single-file HTML exports (portfolio, profile, studio).
docs/                 Design audit and component notes.
serve.py              Local preview: python3 serve.py → http://localhost:8080/
vercel.json           Deploy config.
```
