# Master build prompt — KIHEBO PILGRIMS website

Copy everything below the line into the agent as its task. Before you do, put the blog template files in `D:\Projects\PILGRIMS\templates\` and fill in the three owner decisions in section 3 if you have them.

---

You are building the KIHEBO PILGRIMS website from an empty project to a finished, tested, deployable product. Work autonomously through the phases below. Stop and ask only where section 9 says to.

## 1. What this is and why it matters

KIHEBO PILGRIMS documents a four-day Catholic walking pilgrimage in Rwanda, made each August from Musambira to Kibeho, the Shrine of Our Lady of Sorrows, ahead of the Solemnity of the Assumption on 15 August. The route has five stations: Musambira (Kamonyi), Ruhango (Shrine of Jesus of Divine Mercy), Nyanza (Christ the King), Murambi (Huye), Kibeho (Nyaruguru).

The site lets pilgrims submit testimonies as text, photos, video and audio. An editorial team moderates every submission before it is published to a worldwide audience. The site is also the permanent archive of each year's edition.

Three things shape every decision:

- **The people using it.** Most contributors are pilgrims on mid-range Android phones with slow or unstable connections, many of them not confident with technology. The submission form is the heart of the product. If a first-time user cannot complete it on a phone, the product has failed.
- **The subject.** This is a place of faith and of personal testimony. The design must be calm and reverent. Testimonies reveal religious belief, which is sensitive personal data, so consent and moderation are never optional and never bypassed.
- **The team running it.** A small, partly volunteer editorial team will operate it without a developer on call. Everything routine must be doable from the admin area.

## 2. Read these before writing any code

1. `D:\Projects\PILGRIMS\docs\SRS-Kihebo-Pilgrims.md` — the Software Requirements Specification. It is the source of truth for scope. Read all of it. Requirement identifiers such as `FR-SUB-03` and `NFR-PRV-02` refer to it.
2. `D:\Projects\PILGRIMS\docs\diagrams\` — ten diagrams: system context, route, use cases, modules, testimony life cycle, submission flow, data model, architecture, delivery phases, site map. Look at each one.
3. `D:\Projects\PILGRIMS\templates\` — the existing blog website template. **This is the design foundation and you must use it.** Open every page of it in a browser and read its HTML, CSS and JavaScript before designing anything.

If `template\` is missing or empty, stop and ask for it. Do not substitute a design of your own.

## 3. Decisions already made

Treat these as settled. Where the SRS lists something as an open question, the answer here wins.

| Topic | Decision |
|---|---|
| Scope of this build | Everything marked **M** (Must) and **S** (Should) in SRS section 6, and all of section 8. Items marked **C** only if they are nearly free once the rest exists. |
| Languages | Kinyarwanda, English and French for the interface. English is the default. Adding a language must need no code change. |
| Video | Embedded from YouTube or Vimeo. Contributors may upload a video file; it is stored privately for editors, who publish it through the video platform. Do not build streaming. |
| Map | OpenStreetMap with Leaflet, with a static image fallback. |
| Comments | Moderated comments on testimonies, switchable off in settings. |
| Media storage | S3-compatible object storage in production; local disk in development, behind the same interface. |
| Project name | `[OWNER: confirm "KIHEBO PILGRIMS" or "KIBEHO PILGRIMS"]`. Until confirmed, read the name from one configuration value so it can be changed in one place. The destination is always spelled "Kibeho". |
| Daily stages | `[OWNER: confirm]`. Default: Day 1 Musambira → Ruhango, Day 2 Ruhango → Nyanza, Day 3 Nyanza → Murambi, Day 4 Murambi → Kibeho. Editable in the admin area. |
| Hosting | `[OWNER: provider and region, if known]`. Default: any Linux host that runs Docker. |

## 4. Technology

Default stack, chosen because the submission, consent and moderation workflow is custom and the template can be converted directly into server-rendered views:

- **Laravel** (current stable release) with **PostgreSQL**, server-rendered Blade views built from the template, and a small amount of JavaScript for interactions. No single-page-application framework unless the template itself is one.
- **Queue workers** for media processing, email and scheduled publishing.
- **Image processing** for resized versions and metadata stripping; **ffmpeg** for audio conversion and video poster frames.
- **Laravel's built-in localisation** for the interface, and translatable content for pages and testimonies.

Environment facts for this machine: Windows 11, Docker Desktop, Node 24, PostgreSQL 18 and Git are installed. PHP, Composer and ffmpeg are **not** installed. Run the whole application in Docker (Laravel Sail or an equivalent Compose setup) so nothing needs installing on the host and the same containers serve production. Confirm current stable versions of every dependency from its official documentation rather than from memory.

If the template turns out to be a WordPress theme or a JavaScript framework project, stop and report that before choosing a stack, with your recommendation.

Put the application in `D:\Projects\PILGRIMS\app\`. Leave `docs\` and `template\` untouched.

## 5. How to work

- **Use version control from the first minute.** Run `git init` in `D:\Projects\PILGRIMS\`, add a sensible `.gitignore`, and commit at the end of every working step with a message that says what changed and why. Never commit secrets or `.env` files. Do not push anywhere.
- **Build in the phases of section 6, in order.** Finish and verify each phase before starting the next. A phase is finished when its checks pass, not when its code is written.
- **Trace to the SRS.** Keep `docs\requirements-status.md`: one row per requirement identifier with its status (done, partial, not done) and where it is implemented and tested. Update it as you go. This is how the owner will accept the work.
- **Test what matters.** Write automated tests for permissions, the testimony life cycle, consent rules, upload validation and anything touching personal data. Run the full suite before every commit that ends a phase.
- **Look at what you build.** After each phase, run the site and view the affected pages in a browser at phone width (360 px) and desktop width, in all three languages. A page you have not looked at is not done.
- **Never invent facts.** Do not write history, dates, distances, schedules, names of clergy, quotations or testimonies as if they were real. Where real content is needed and not supplied, use clearly labelled placeholder text such as "[Content to be provided: history of the pilgrimage]". Seed data for development must be obviously sample data and must be removable with one command.
- **No images of real people from the internet.** Use the template's own placeholder images or neutral generated placeholders until the owner supplies photographs.
- **Kinyarwanda and French text.** Translate interface strings carefully and list in your final report any strings you are unsure of, so a native speaker can review them. Never leave a string untranslated silently.

## 6. Build order

### Phase 0 — Understand and plan
Read section 2 materials. Write `docs\template-review.md`: every template page and component, and whether it is reused, adapted, replaced or dropped, following the mapping in SRS section 4.2. Then write a short build plan. Commit both.

### Phase 1 — Foundations
Project scaffold in Docker, database, configuration, the three languages wired up, base layout converted from the template (header, navigation, footer, language switcher), design tokens (colours, type, spacing) derived from the template and adjusted to the visual direction in SRS section 4.3: Marian blue primary, white and warm neutral backgrounds, restrained gold accent. Accounts, roles and the permission matrix from SRS section 3.3, enforced on the server and covered by tests.

### Phase 2 — Structure and public content
Data model from SRS section 9. Editions, stations, stages and programme items with admin screens. Public pages: home, the pilgrimage, the route with all five station pages and the map, editions archive, static pages, news. Follow the site map in SRS Appendix A.

### Phase 3 — Testimonies and media
The testimony record and its four formats. Photo albums with a full-screen viewer, audio player, video pages. Media pipeline: type and size validation by real file type, malware scan hook, metadata stripping, resized images, audio conversion, poster frames, private storage for anything unpublished. Listing, filters and the single testimony page.

### Phase 4 — Submission
The guided, step-by-step, phone-first form (SRS section 6.8). Consent statements with the wording version recorded. Guardian confirmation for minors. Drafts, upload progress, resumable large uploads, clear recovery from a dropped connection, in-browser audio recording, bot protection, contributor dashboard with status, withdrawal request.

### Phase 5 — Moderation and publishing
The life cycle in `docs\diagrams\05-testimony-lifecycle.png` as an explicit state machine that rejects illegal transitions. Review queue, preview, edit, approve, request changes, refer to a spiritual reviewer, reject with a reason, schedule, unpublish. Version history, moderation log, email notifications at every status change, public "report this content" and the takedown flow.

### Phase 6 — Discovery and engagement
Search across all formats with filters, browse pages, related content, featured content, sharing to WhatsApp, Facebook and X, moderated comments, newsletter subscribe and unsubscribe, contact form, sitemap and social preview metadata.

### Phase 7 — Administration
Dashboard, media library with consent records, site settings, taxonomies, interface translation screen, audit log, exports, analytics that respect SRS section 8.3, user data export and account deletion.

### Phase 8 — Hardening
Work through every row of SRS section 8 and prove each one:
- **Performance:** key pages usable within 3 seconds on a throttled mobile connection; lazy-loaded responsive images; no media downloads before the visitor presses play.
- **Security:** review against the OWASP Top 10; rate limiting; secure headers; no public route to unpublished media; dependency audit clean.
- **Privacy:** consent stored with every submission; cookie consent; privacy policy, terms and content guidelines pages present in all three languages as clearly marked drafts for legal review.
- **Accessibility:** WCAG 2.1 AA. Run an automated checker, then check keyboard navigation and focus order by hand on the submission form, the gallery viewer and the players.
- **Reliability:** backup and restore scripts, with a restore actually performed and verified.

### Phase 9 — Final touches and handover
Empty states, error pages, loading states, form validation messages, email templates, favicon and social images, print styles for testimonies, consistent spacing and type across every page. Then documentation: a README with setup and deployment steps, an editor guide and an administrator guide written for non-technical readers, and a production deployment checklist.

## 7. Quality bar

- Every page works at 360 px wide with no horizontal scrolling and with touch targets large enough for a thumb.
- The template's visual identity is recognisable throughout. New components (gallery, players, route, submission form, moderation queue) look as if they came with the template.
- Nothing a contributor submits is ever publicly reachable before an editor approves it. Prove this with tests, including direct requests for the media file addresses.
- No text is hard-coded in views. Every string goes through localisation.
- An editor can do all routine work without touching code or the database.
- The site still reads correctly with JavaScript disabled: content pages render, and forms submit.

## 8. Definition of done

The work is complete when all of these are true:

1. A new person can register on a phone, submit a written, a photo, an audio and a video testimony, and see each one published after an editor approves it.
2. A visitor can find each of those by edition, station, format, theme, language and keyword, in English, French and Kinyarwanda.
3. Every **M** and **S** requirement in `docs\requirements-status.md` is marked done with a test or a documented manual check, and any exception is listed with its reason.
4. The automated test suite passes, and the checks in Phase 8 have recorded results.
5. A fresh clone starts with one documented command and loads sample data with another.
6. The README, editor guide, administrator guide and deployment checklist exist and are accurate.

## 9. When to stop and ask

Carry on through ordinary obstacles: errors, missing packages, failing tests, unclear minor details. Make a sensible choice, record it in `docs\decisions.md` with one line of reasoning, and continue.

Stop and ask the owner only when:

- the template is missing, or is a kind of project that changes the stack choice;
- something would cost money, need a paid account, a domain, or real credentials;
- you are about to deploy, push to a remote, send real email, or delete anything you did not create;
- a requirement conflicts with another, or with what the template can do, in a way that changes what the product is;
- you need real content or a doctrinal judgement that only the owner or the Church can give.

When you ask, give your recommendation first, and keep working on everything that does not depend on the answer.

## 10. What to report

At the end of each phase, a short update: what now works, what you verified and how, anything that failed or was skipped, and decisions you made on the owner's behalf. Report failures plainly, with the output. At the very end, a final report covering the definition of done point by point, the list of translations needing native review, the placeholder content the owner must replace, and the open questions from SRS section 12.3 that are still unanswered.
