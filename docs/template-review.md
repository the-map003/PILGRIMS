# Template review — ZenBlog → KIHEBO PILGRIMS

**Template:** BootstrapMade ZenBlog (updated Aug 08 2024, Bootstrap v5.3.3)  
**Licence:** https://bootstrapmade.com/license/ (commercial BootstrapMade licence; assume project has rights — confirm with owner if unclear)  
**Stack verdict:** Plain static HTML/CSS/JS with Bootstrap, AOS, Swiper, Bootstrap Icons, and a PHP contact helper. **Not** WordPress, **not** a JavaScript SPA. Laravel + Blade is confirmed as the correct stack.

**Source path:** `templates/` (left untouched; assets will be copied into `app/public` / Vite as needed)

---

## 1. Pages

| Template page | Treatment | Becomes |
|---|---|---|
| `index.html` | Adapt | Home: hero/slider → shrine + next edition; trending/featured → featured testimonies; category blocks → latest by format (stories / photos / videos / audio); drop Culture/Business/Lifestyle demo sections |
| `about.html` | Adapt | About organisers / partners; also pattern for pilgrimage info pages |
| `category.html` | Reuse | Testimony listing and filtered browse (edition, station, format, theme) |
| `single-post.html` | Reuse and extend | Single testimony page (body, media, meta, tags, comments, sidebar author → contributor) |
| `contact.html` | Reuse | Contact form (Laravel mail instead of `forms/contact.php`) |
| `starter-page.html` | Reuse | Blank content shell for static CMS pages (history, prepare, privacy, terms, station pages) |

---

## 2. Shared layout and components

| Component | Treatment | Notes |
|---|---|---|
| Header / logo / sticky nav | Adapt | Site name from config; nav per SRS Appendix A; add language switcher and “Share your testimony” CTA |
| Deep dropdown menus | Adapt | Keep for Route stations and Testimonies sub-nav; simplify depth |
| Header social links | Adapt | Configurable; drop LinkedIn unless owner wants it |
| Hero / `#slider` (Swiper) | Adapt | Featured content + optional countdown (FR-PUB-04) |
| Post cards / `post-entry` / `post-list` / `post-meta` | Reuse | Add format badge (story / photo / video / audio) |
| Trending sidebar list | Adapt | Latest or featured testimonies; newsletter teaser |
| Category section headers | Adapt | Section titles for formats / editions |
| Blog details (`#blog-details`) | Reuse | Testimony body, meta top/bottom, tags |
| Comments + comment form | Keep, moderated | Switchable in settings; no public display until approved |
| Sidebar widgets (author, search, categories, recent, tags) | Reduce | Author → contributor; categories → themes/stations; search kept; drop unused demo widgets |
| Footer (about, link columns, copyright) | Adapt | Shrine acknowledgements, partners, privacy/terms/guidelines, social |
| Preloader | Keep (optional) | Soften or disable if it hurts perceived performance on slow networks |
| Scroll-top button | Keep | |
| Mobile nav toggle | Reuse | Critical for phone-first use |
| AOS scroll animations | Keep lightly | Prefer respect for `prefers-reduced-motion` |
| Swiper | Reuse | Home hero and gallery carousels |
| Bootstrap Icons | Reuse | |
| `forms/contact.php` | Replace | Laravel Form Request + mail notification |
| Vendor Bootstrap / AOS / Swiper bundles | Reuse initially | May later vendor via npm; same look |

---

## 3. Design tokens (from template → Marian direction)

| Token | ZenBlog default | Target (SRS 4.3) |
|---|---|---|
| Primary / accent | `#465367` (slate) | Marian blue (e.g. `#1e3a5f` / `#2c5282`) |
| Background | `#ffffff` / `#f9f9f9` | White + warm neutrals (e.g. `#f7f4ef`) |
| Accent highlight | none strong | Restrained gold (e.g. `#c4a35a`) for links/CTAs secondary |
| Body / heading font | EB Garamond | Keep EB Garamond for reading tone |
| Nav font | Inter | Keep Inter for UI chrome |
| Dark footer | `#060606` dark-background | Soften to deep Marian blue, not pure black |

CSS variables in `assets/css/main.css` will be overridden in the Laravel theme layer; structure and class names stay recognisably ZenBlog.

---

## 4. Assets

- Placeholder photography under `templates/assets/img/` (blog, team, person, landscape, slides) may be used as **temporary** seed imagery until owner supplies shrine/walk photos.
- **No** scraping of real-people images from the internet.
- Favicon / logo placeholders exist (`favicon.png`, `apple-touch-icon.png`, `logo.png`).

---

## 5. Gaps — components to build new

Not in ZenBlog; must be designed to match template language:

- Route overview + five station pages + Leaflet map (static fallback)
- Edition archive pages
- Photo album + full-screen lightbox gallery
- Audio player (speed, seek) and video embed with click-to-load
- Multi-step mobile submission wizard (consent, guardian, uploads)
- Contributor dashboard (submission statuses, withdrawal)
- Moderation queue and admin chrome (can be a quieter admin layout, still using Bootstrap tokens)
- Language switcher
- Search results with filters
- Share buttons (WhatsApp, Facebook, X, copy link)
- Newsletter subscribe / unsubscribe
- Cookie consent banner

---

## 6. Dropped

- Demo Culture / Business / Lifestyle category marketing blocks as-is
- Advertising / unrelated blog widgets
- Deep “Category 1–4” placeholder IA
- Direct use of BootstrapMade credit patterns that imply this is still ZenBlog (keep licence attribution where required by licence)

---

## 7. Mapping check vs SRS §4.2

SRS expected mapping matches this review. Template is present and suitable; no stack change required.
