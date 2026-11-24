# Build plan — KIHEBO PILGRIMS

Short plan for Phases 1–9. Scope: all **M** and **S** requirements in SRS §6, plus all of §8. **C** only when nearly free.

## Stack (confirmed)

| Piece | Choice |
|---|---|
| App | Laravel 13 (current stable), PHP 8.3+ |
| Runtime | Docker via Laravel Sail (pgsql, redis, mailpit, minio optional later) |
| DB | PostgreSQL |
| Views | Blade from ZenBlog HTML |
| Assets | Vite; copy ZenBlog CSS/JS/vendor initially |
| Queue | Redis + Sail worker |
| Media | Local disk in dev; S3-compatible interface for production |
| i18n | Laravel lang files (`en`, `fr`, `rw`); content translations in DB |
| Auth | Laravel Breeze (Blade) + role enum / policies |
| Map | Leaflet + OSM; static PNG fallback |
| Video | YouTube/Vimeo embed only for public playback |

Application root: `app/`. `docs/` and `templates/` remain source material (new docs files allowed).

## Phase checklist

1. **Foundations** — Sail, config (`site.name`), locales, layout, Marian tokens, roles/policies + tests  
2. **Structure** — Editions, stations, stages, programme; public home / pilgrimage / route / editions / pages / news + thin admin CRUD  
3. **Testimonies & media** — Models, private storage, processing jobs, public listing/detail, albums/players  
4. **Submission** — Wizard, consent versions, guardian, drafts, uploads, dashboard, withdrawal  
5. **Moderation** — Explicit state machine, queue, schedule, logs, reports, emails  
6. **Discovery & engagement** — Search, share, comments, newsletter, contact, sitemap/OG  
7. **Administration** — Dashboard, media library, settings, taxonomies, translations UI, audit, exports, privacy-respecting analytics  
8. **Hardening** — Prove every NFR row; record results  
9. **Handover** — Polish, README, editor/admin guides, deployment checklist  

## Verification per phase

- Automated tests for permissions, life cycle, consent, uploads  
- Browser check at 360px and desktop in `en` / `fr` / `rw`  
- Update `docs/requirements-status.md`  
- Commit with message describing why  

## Owner defaults (until confirmed)

- Site name config: `KIHEBO PILGRIMS` (destination spelling always **Kibeho**)  
- Stages: Musambira→Ruhango→Nyanza→Murambi→Kibeho (admin-editable)  
- Hosting: Linux + Docker  

## Risks to watch

- ffmpeg only inside Docker images (not on host)  
- Large video uploads need resumable chunks (Phase 4)  
- Placeholder content only — never invent pilgrimage facts  
