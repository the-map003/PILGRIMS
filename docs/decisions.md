# Decisions log

One-line records of choices made without blocking the owner.

| Date | Decision | Reasoning |
|---|---|---|
| 2026-11-24 | Stack: Laravel 13 + PostgreSQL + Sail + Blade | Template is plain HTML (ZenBlog); matches build prompt Path A |
| 2026-11-24 | Site name config key `SITE_NAME` default `KIHEBO PILGRIMS` | Owner not yet confirmed (Q1); single config value |
| 2026-11-24 | Default stages Musambira→Ruhango→Nyanza→Murambi→Kibeho | Build prompt default until owner confirms (Q2) |
| 2026-11-24 | Hosting target: Docker on Linux | Build prompt default until provider/region known (Q9) |
| 2026-11-24 | Auth starter: Laravel Breeze (Blade) | Server-rendered, matches template; no SPA |
| 2026-11-24 | Roles stored as enum on users + policies | Matches SRS §3.3; simple for a small volunteer team |
| 2026-11-24 | Locale codes: `en`, `fr`, `rw` | English default; Kinyarwanda as `rw` |
| 2026-11-25 | Local Phase 1 uses SQLite; keep Postgres in Compose for later | `laravelsail/php84-composer` has no `pdo_pgsql`; apt install failed (no network to deb.debian.org). App still targets PostgreSQL in production |
| 2026-11-25 | App ports 8088 / DB 5433 / Redis 6380 | Host already uses 80, 8080, 5432 |
| 2026-11-25 | Vendor in Docker volume `pilgrims_vendor` | Windows bind-mount unzip timeouts; volume keeps Composer reliable |
