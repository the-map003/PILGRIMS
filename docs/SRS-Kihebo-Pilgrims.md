# KIHEBO PILGRIMS — Software Requirements Specification (SRS)

| | |
|---|---|
| **Version** | 0.1 (draft for review) |
| **Date** | 24 November 2026 |
| **Status** | Draft — awaiting owner decisions listed in section 12 |
| **Product** | KIHEBO PILGRIMS website |

> **Note on the name.** This document uses "KIHEBO PILGRIMS" as given in the project brief. The destination is spelled "Kibeho". Please confirm whether the project name is intentionally "Kihebo" or should read "KIBEHO PILGRIMS" (open question Q1). The domain name, logo and search visibility all depend on this.

---

## 1. Introduction

### 1.1 Purpose

This document defines what the KIHEBO PILGRIMS website must do and the qualities it must have. It is the agreed reference for design, development, testing and acceptance.

### 1.2 Product scope

KIHEBO PILGRIMS is a public website that documents, preserves and shares the annual Catholic walking pilgrimage from Musambira to Kibeho. Pilgrims and other participants submit testimonies as text, photographs, video and audio. An editorial team reviews submissions before they are published to a worldwide audience.

<!-- figure: context -->

**In scope**

- A public, multilingual website presenting the pilgrimage, its route, its yearly editions and its testimonies.
- Submission of testimonies in four formats: written, photo, video, audio.
- Editorial moderation, publishing and archiving.
- User accounts with roles.
- Search, browsing and sharing of content.
- An administration area for content, users, media and site settings.

**Out of scope for the first release** (candidates for later phases, see section 11)

- Native mobile applications.
- Online donations and payments.
- Live GPS tracking of pilgrims during the walk.
- Live video streaming hosted by the platform itself.
- Pilgrim registration and logistics management (accommodation, transport, medical).

### 1.3 Intended readers

Project owner and organising committee, Church representatives who approve content policy, designers, developers, testers, and the hosting or operations team.

### 1.4 Definitions

| Term | Meaning |
|---|---|
| **Pilgrimage** | The four-day walk from Musambira to Kibeho held each August. |
| **Edition** | One year's pilgrimage (for example, "Edition 2027"). |
| **Station** | One of the five places on the route. |
| **Testimony** | A contribution from a participant: a story, photo set, video or audio recording. |
| **Contributor** | A registered user who submits testimonies. |
| **Moderation** | Review of a submission by the editorial team before publication. |
| **Template** | The existing blog website design that serves as the design foundation. |
| **CMS** | Content management system: the administration area of the site. |

### 1.5 Requirement conventions

- Each requirement has an identifier (for example `FR-TES-03`).
- Priority uses MoSCoW: **M** = Must (first release), **S** = Should, **C** = Could, **W** = Won't for now.
- "The system shall" marks a binding requirement.

---

## 2. Project overview

### 2.1 Background

Each August, Christians walk for four days to Kibeho, in Nyaruguru District, the Shrine of Our Lady of Sorrows. They arrive in preparation for 15 August, the Solemnity of the Assumption of the Blessed Virgin Mary. The experiences, prayers, messages and testimonies of the walk are currently not preserved in one accessible place.

### 2.2 The route

| # | Station | District | Significance |
|---|---|---|---|
| 1 | Musambira | Kamonyi | Starting point |
| 2 | Ruhango | Ruhango | Shrine of Jesus of Divine Mercy |
| 3 | Nyanza | Nyanza | Christ the King |
| 4 | Murambi | Huye | Stage stop |
| 5 | Kibeho | Nyaruguru | Shrine of Our Lady of Sorrows — destination |

<!-- figure: route -->

**Assumed daily stages** (to be confirmed, Q2): Day 1 Musambira → Ruhango; Day 2 Ruhango → Nyanza; Day 3 Nyanza → Murambi; Day 4 Murambi → Kibeho.

Distances, departure times, Mass and prayer schedules per stage are not yet provided and must come from the organising committee.

### 2.3 Vision

A global digital home for the Musambira–Kibeho pilgrimage, where the journey is remembered faithfully, shared respectfully, and opened to people who cannot walk it themselves.

### 2.4 Objectives

| ID | Objective | How success is measured |
|---|---|---|
| OBJ-1 | **Preserve** testimonies and records of every edition. | Each edition has a permanent archive page; no published content is lost (backups verified). |
| OBJ-2 | **Collect** testimonies in text, photo, video and audio. | A pilgrim can submit any of the four formats from a mobile phone. |
| OBJ-3 | **Share** the pilgrimage with a worldwide audience. | Content is available in at least three languages and reachable through search engines and social sharing. |
| OBJ-4 | **Protect** the dignity of participants and the integrity of the message. | Nothing is published without moderation and recorded consent. |
| OBJ-5 | **Inform** future pilgrims. | Route, programme and preparation guidance for the next edition are published before it starts. |
| OBJ-6 | **Sustain** the platform with a small volunteer team. | Editors can publish and moderate without developer help. |

Numeric targets (number of testimonies, visitors, countries reached) should be set by the owner (Q3).

---

## 3. Stakeholders and user roles

### 3.1 Stakeholders

| Stakeholder | Interest in the system |
|---|---|
| Project owner / organising committee | Owns the vision, content policy and budget; final acceptance. |
| Church authorities (parishes on the route, Diocese of Gikongoro for Kibeho, shrine rectors) | Doctrinal accuracy and appropriate representation of the shrines. Their level of formal involvement is to be confirmed (Q4). |
| Pilgrims | Share their experience; find their photos and memories; prepare for the next edition. |
| Priests, religious and spiritual guides | Publish reflections, homilies and spiritual messages. |
| Volunteers and media team | Upload official photos, video and audio during and after the walk. |
| Global audience (diaspora, Catholics worldwide, researchers, prospective pilgrims) | Read, watch, listen and learn. |
| Editorial / moderation team | Review, edit, translate and publish. |
| Technical team | Build, host, secure and maintain the platform. |
| Sponsors and partners (if any) | Visibility and acknowledgement. |

### 3.2 User roles

| Role | Description |
|---|---|
| **Visitor** | Anyone, not signed in. Reads and shares public content. |
| **Contributor** | Registered pilgrim or participant. Submits testimonies and manages their own submissions. |
| **Media team member** | Trusted contributor. Bulk-uploads official media and builds galleries. |
| **Editor / Moderator** | Reviews submissions, edits, translates, publishes, moderates comments. |
| **Spiritual reviewer** *(optional role)* | Reviews content flagged for doctrinal sensitivity before publication. |
| **Administrator** | Manages users, roles, settings, editions, route data, and all content. |

### 3.3 Permission matrix

| Capability | Visitor | Contributor | Media team | Editor | Admin |
|---|:-:|:-:|:-:|:-:|:-:|
| View published content | ✓ | ✓ | ✓ | ✓ | ✓ |
| Search, filter, share | ✓ | ✓ | ✓ | ✓ | ✓ |
| Subscribe to newsletter, use contact form | ✓ | ✓ | ✓ | ✓ | ✓ |
| Submit a testimony | | ✓ | ✓ | ✓ | ✓ |
| Edit or withdraw own submission | | ✓ | ✓ | ✓ | ✓ |
| Comment (if enabled) | | ✓ | ✓ | ✓ | ✓ |
| Bulk upload media, create galleries | | | ✓ | ✓ | ✓ |
| Review, approve, reject submissions | | | | ✓ | ✓ |
| Edit and publish any content | | | | ✓ | ✓ |
| Moderate comments | | | | ✓ | ✓ |
| Manage editions, stations, programme | | | | ✓ | ✓ |
| Manage users and roles | | | | | ✓ |
| Site settings, languages, backups, audit log | | | | | ✓ |

### 3.4 Use case overview

Each role also holds the abilities of the roles listed before it: a contributor can do everything a visitor can, and an administrator can do everything.

<!-- figure: usecase -->

---

## 4. Existing template review and adaptation

> **Status: template not yet received.** The project folder (`d:\MAP\PILIGRIM`) is currently empty, so the template could not be reviewed. This section sets out the adaptation approach using the components a blog template normally contains. It will be replaced with a component-by-component review once the template files are provided (Q5).

### 4.1 Adaptation principles

1. **Keep the foundation.** Reuse the template's grid, typography scale, article layout, card components and responsive behaviour.
2. **Re-skin, do not rebuild.** Change colours, imagery, iconography and wording to suit a Marian pilgrimage: calm, reverent, uncluttered.
3. **Extend where the blog model falls short.** A blog handles text posts; this project also needs galleries, audio, video, a route, and editions.
4. **Remove what does not serve the mission.** Typical blog extras (advertising slots, unrelated widgets, e-commerce blocks) are dropped.

### 4.2 Expected mapping from template to new site

| Typical template component | Treatment | Becomes |
|---|---|---|
| Header and navigation | Adapt | Home · The Pilgrimage · Route · Testimonies · Gallery · Videos · Audio · Editions · About · Contact, plus language switcher and "Share your testimony" button |
| Home hero / featured slider | Adapt | Hero with the shrine and a countdown to the next edition; featured testimonies |
| Blog post list / cards | Reuse | Testimony feed with a format badge (story, photo, video, audio) |
| Single post page | Reuse and extend | Testimony page with media player or gallery, author, edition, station, language |
| Categories and tags | Adapt | Filters by edition (year), station, format, theme and language |
| Author box / author page | Adapt | Contributor profile (with option to remain anonymous) |
| Sidebar widgets | Reduce | Latest testimonies, editions, newsletter sign-up |
| Comments | Keep, moderated | Comments or "prayer intentions" (decision Q8) |
| Search | Reuse and extend | Search across all formats with filters |
| About / Contact pages | Reuse | About the pilgrimage, organisers, contact form |
| Footer | Adapt | Shrine acknowledgements, partners, social links, privacy and terms |
| *Not in a blog template* | **New** | Route page with map and five stations; edition archive; photo gallery with lightbox; audio player; video page; submission form; contributor dashboard; moderation queue |

### 4.3 Visual direction (proposal)

- **Palette:** Marian blue as the primary colour, white and warm neutral backgrounds, a restrained gold accent. Final palette to be derived from the template and confirmed.
- **Imagery:** real photographs of the walk and the shrines; no stock imagery of other places.
- **Tone:** quiet and respectful; generous white space; legible type for long reading.
- **Motif:** the route itself (five stations, one line) as a recurring navigation and visual element.

---

## 5. Core modules

The system is made of fourteen modules in four groups.

<!-- figure: modules -->

| # | Module | Responsibility |
|---|---|---|
| M1 | **Public website** | Home, pilgrimage information, static pages, navigation, language switching. |
| M2 | **Route and stations** | The five stations, daily stages, map, per-station content. |
| M3 | **Editions (yearly archive)** | One archive per year: programme, summary, statistics, all linked content. |
| M4 | **Testimonies** | Written stories and the common record that holds any testimony format. |
| M5 | **Photo gallery** | Albums, photos, captions, lightbox viewing. |
| M6 | **Video** | Video testimonies and documentaries, playback, subtitles. |
| M7 | **Audio** | Audio testimonies, hymns, homilies, playback, transcripts. |
| M8 | **Submission** | Guided form for contributors to submit any format, with consent. |
| M9 | **Moderation and publishing** | Review queue, editing, approval, rejection, scheduling. |
| M10 | **Accounts and roles** | Registration, sign-in, profiles, permissions. |
| M11 | **Search and discovery** | Search, filters, related content, featured content. |
| M12 | **Engagement** | Comments or prayer intentions, sharing, newsletter, contact. |
| M13 | **Administration** | Users, settings, taxonomies, translations, media library, audit log. |
| M14 | **Analytics and reporting** | Visits, reach by country, content and submission statistics. |

---

## 6. Functional requirements

### 6.1 Public website (M1)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-PUB-01 | The system shall present a home page with a hero, featured testimonies, latest content across all formats, and the next edition's dates. | M |
| FR-PUB-02 | The system shall provide pages describing the pilgrimage: its history, spiritual meaning, the Kibeho shrine and the 15 August solemnity. | M |
| FR-PUB-03 | The system shall let visitors switch language on any page and stay on the equivalent page. | M |
| FR-PUB-04 | The system shall show a countdown to the next edition when its dates are set. | S |
| FR-PUB-05 | The system shall provide a "Prepare for the pilgrimage" guide (what to bring, health, conduct, contacts). | S |
| FR-PUB-06 | The system shall provide About, Contact, Privacy Policy and Terms of Use pages. | M |
| FR-PUB-07 | Editors shall be able to create and edit static pages without developer help. | M |
| FR-PUB-08 | The system shall publish news and announcements as dated posts. | S |

### 6.2 Route and stations (M2)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-RTE-01 | The system shall present the route as an ordered sequence of the five stations with the daily stages. | M |
| FR-RTE-02 | Each station shall have its own page with description, significance, photographs and the content tagged to it. | M |
| FR-RTE-03 | The system shall display the route on an interactive map with a marker per station. | S |
| FR-RTE-04 | Administrators shall be able to edit station details, stage distances and the programme per stage. | M |
| FR-RTE-05 | The map shall degrade to a static image when the interactive map cannot load. | S |

### 6.3 Editions (M3)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-EDN-01 | The system shall maintain one record per yearly edition with dates, theme, programme and summary. | M |
| FR-EDN-02 | Every testimony and media item shall be linked to one edition. | M |
| FR-EDN-03 | Each edition shall have an archive page listing all its published content by format and station. | M |
| FR-EDN-04 | The system shall allow content from editions held before the website existed to be added retrospectively. | M |
| FR-EDN-05 | An edition page may show summary statistics (number of pilgrims, testimonies, countries). | C |

### 6.4 Testimonies — common to all formats (M4)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-TES-01 | The system shall support four testimony formats: written, photo, video, audio. A testimony may combine formats (for example, a story with photos). | M |
| FR-TES-02 | Each testimony shall carry: title, body or description, format, author or "anonymous", edition, optional station, language, themes, and publication date. | M |
| FR-TES-03 | The system shall list testimonies as cards with a format badge, filterable by format, edition, station, theme and language. | M |
| FR-TES-04 | Each testimony shall have its own page with a stable, shareable address. | M |
| FR-TES-05 | Contributors shall be able to publish under their name, a display name, or anonymously. | M |
| FR-TES-06 | The system shall show related testimonies on each testimony page. | S |
| FR-TES-07 | Editors shall be able to mark testimonies as featured. | M |
| FR-TES-08 | A testimony shall be translatable into the other supported languages, each translation linked to the original. | S |
| FR-TES-09 | Written testimonies shall support headings, emphasis, quotations, links and inline images. | M |

### 6.5 Photo gallery (M5)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-PHO-01 | The system shall organise photos into albums linked to an edition and optionally a station or day. | M |
| FR-PHO-02 | The system shall accept JPEG, PNG and WebP uploads and allow several photos to be uploaded at once. | M |
| FR-PHO-03 | The system shall generate resized versions of each photo and serve the size suited to the device. | M |
| FR-PHO-04 | Photos shall open in a full-screen viewer with caption, credit and next/previous navigation. | M |
| FR-PHO-05 | Each photo shall carry a caption, credit and alternative text. | M |
| FR-PHO-06 | The system shall remove location and device metadata from uploaded photos before publication. | M |
| FR-PHO-07 | Download of original files shall be configurable (allowed, or disabled). | C |

### 6.6 Video (M6)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-VID-01 | The system shall publish videos by embedding from an external video platform (for example YouTube or Vimeo). | M |
| FR-VID-02 | The system shall let contributors upload a video file, which the editorial team then publishes through the chosen video platform or the site's own storage. | M |
| FR-VID-03 | The system shall enforce a configurable maximum file size and accepted formats (MP4, MOV, WebM) for uploads. | M |
| FR-VID-04 | Large uploads shall be resumable after a connection drop. | S |
| FR-VID-05 | Each video shall have a poster image, description, duration and optional subtitles. | M |
| FR-VID-06 | The video player shall not load until the visitor chooses to play, to save data. | S |

### 6.7 Audio (M7)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-AUD-01 | The system shall accept audio uploads in MP3, M4A, WAV and OGG and convert them to a standard web format. | M |
| FR-AUD-02 | The system shall provide an audio player with play, pause, seek and speed controls. | M |
| FR-AUD-03 | Contributors shall be able to record audio directly in the browser on a phone. | S |
| FR-AUD-04 | Each audio item may carry a written transcript or summary. | S |
| FR-AUD-05 | The system shall group audio into categories (testimonies, hymns, homilies, prayers). | S |

### 6.8 Submission (M8)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-SUB-01 | A signed-in contributor shall be able to submit a testimony through a guided, step-by-step form usable on a mobile phone. | M |
| FR-SUB-02 | The form shall collect: format, title, content or files, edition, station, language, and how the author wishes to be named. | M |
| FR-SUB-03 | The contributor shall confirm that the content is their own, that they have permission from identifiable people shown, and that they grant the site the right to publish. Submission is blocked without this. | M |
| FR-SUB-04 | The system shall require an additional guardian confirmation when a submission identifies a minor. | M |
| FR-SUB-05 | Contributors shall be able to save a draft and return to it. | S |
| FR-SUB-06 | The contributor shall see the status of each submission (draft, submitted, in review, changes requested, published, rejected). | M |
| FR-SUB-07 | The system shall notify the contributor by email when the status of a submission changes. | M |
| FR-SUB-08 | A contributor shall be able to request withdrawal of a published testimony at any time. | M |
| FR-SUB-09 | The system shall show upload progress and clear error messages for failed uploads. | M |
| FR-SUB-10 | The system shall protect the submission form against automated abuse. | M |
| FR-SUB-11 | The system may accept submissions without an account, using a verified email address. | C |

### 6.9 Moderation and publishing (M9)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-MOD-01 | No contributor submission shall be publicly visible until an editor approves it. | M |
| FR-MOD-02 | Editors shall see a queue of pending submissions, filterable by format, language and date. | M |
| FR-MOD-03 | Editors shall be able to preview, edit, approve, reject, or request changes, with a note to the contributor. | M |
| FR-MOD-04 | Editors shall be able to route a submission to a spiritual reviewer before publishing. | S |
| FR-MOD-05 | Editors shall be able to schedule publication for a future date and time. | S |
| FR-MOD-06 | Editors shall be able to unpublish content immediately. | M |
| FR-MOD-07 | The system shall record who reviewed, edited, published or unpublished each item, and when. | M |
| FR-MOD-08 | Visitors shall be able to report published content; reports appear in the moderation queue. | S |
| FR-MOD-09 | The system shall keep previous versions of a testimony's text so an edit can be undone. | S |

### 6.10 Accounts and roles (M10)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-ACC-01 | The system shall let a person register with name, email and password, and verify the email address. | M |
| FR-ACC-02 | The system shall support password reset by email. | M |
| FR-ACC-03 | The system shall enforce the role permissions in section 3.3. | M |
| FR-ACC-04 | Contributors shall have a profile (display name, photo, country, short bio), all optional, with control over what is public. | S |
| FR-ACC-05 | A user shall be able to download their data and delete their account. | M |
| FR-ACC-06 | Administrators shall be able to create, suspend and change the role of any account. | M |
| FR-ACC-07 | Editor and administrator accounts shall use two-step verification. | S |
| FR-ACC-08 | The system may offer sign-in by phone number, since many pilgrims may not use email. | C |
| FR-ACC-09 | The system may offer sign-in with Google or Facebook. | C |

### 6.11 Search and discovery (M11)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-SRC-01 | The system shall provide keyword search across testimonies, pages, albums, video and audio titles, descriptions and transcripts. | M |
| FR-SRC-02 | Search results shall be filterable by format, edition, station, theme and language. | M |
| FR-SRC-03 | The system shall provide browse pages per theme, edition, station and contributor. | S |
| FR-SRC-04 | The system shall publish a sitemap and descriptive metadata for search engines and social previews. | M |

### 6.12 Engagement (M12)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-ENG-01 | Every content page shall offer sharing to WhatsApp, Facebook, X and by copying the link. | M |
| FR-ENG-02 | The system shall provide a contact form that delivers messages to a configured address. | M |
| FR-ENG-03 | Visitors shall be able to subscribe to and unsubscribe from an email newsletter. | S |
| FR-ENG-04 | Signed-in users shall be able to comment on testimonies; comments are moderated before appearing. | S |
| FR-ENG-05 | The system may provide a "prayer intentions" wall where visitors post short intentions after moderation. | C |
| FR-ENG-06 | Signed-in users may save testimonies to a personal list. | C |

### 6.13 Administration (M13)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-ADM-01 | The system shall provide an administration dashboard showing pending submissions, recent activity and key figures. | M |
| FR-ADM-02 | Administrators shall manage themes, stations, editions and languages. | M |
| FR-ADM-03 | The system shall provide a media library showing all uploaded files, their use and their consent record. | M |
| FR-ADM-04 | Administrators shall edit site-wide settings: name, logo, contact details, social links, upload limits, comment policy. | M |
| FR-ADM-05 | The system shall provide a screen for translating interface text. | S |
| FR-ADM-06 | The system shall keep an audit log of sign-ins, role changes, publications and deletions. | M |
| FR-ADM-07 | Administrators shall be able to export content and user lists. | S |

### 6.14 Analytics and reporting (M14)

| ID | Requirement | Pri |
|---|---|:-:|
| FR-ANL-01 | The system shall report visits, most-viewed content and visitor countries. | S |
| FR-ANL-02 | The system shall report submissions by format, edition, language and status. | S |
| FR-ANL-03 | Analytics shall be collected in a privacy-respecting way consistent with section 8.3. | M |

---

## 7. Key workflows

### 7.1 Testimony submission and moderation

**States:** Draft → Submitted → In review → (Changes requested → Submitted) → Approved → Published → (Unpublished / Withdrawn). A submission in review may also be **Rejected**.

<!-- figure: state -->

1. The contributor signs in and chooses "Share your testimony".
2. They choose a format, fill in the details, attach files, choose how to be named, and accept the consent statements.
3. They submit. The system confirms by email and places the item in the moderation queue.
4. Media is processed in the background (section 7.2).
5. An editor opens the item and checks it against the content guidelines.
6. The editor does one of the following:
    - **Approves** — publishes now or schedules a date.
    - **Requests changes** — returns it to the contributor with a note; the contributor edits and resubmits.
    - **Refers** — sends it to the spiritual reviewer, who returns it with a recommendation.
    - **Rejects** — with a respectful reason sent to the contributor.
7. On publication the contributor is notified with the public link.
8. At any time afterwards the contributor may request withdrawal; an editor unpublishes it.

<!-- figure: swimlane -->

### 7.2 Media processing

1. A file is uploaded; the system checks its type and size and scans it for malware.
2. **Photos:** metadata is stripped; resized versions are generated.
3. **Audio:** converted to the standard web format; duration is recorded.
4. **Video:** stored privately; a poster image is generated. After approval, the editorial team publishes it through the chosen video platform or the site's storage and links it to the testimony.
5. The item is marked ready for review. If processing fails, the contributor and editors see a clear error.

### 7.3 Registration

1. The visitor enters name, email and password and accepts the terms and privacy policy.
2. The system sends a verification email.
3. On verification the account becomes a Contributor.
4. An administrator may later raise the account to Media team, Editor or Administrator.

### 7.4 Preparing and archiving an edition

1. **Before:** the administrator creates the edition, sets dates and theme, and publishes the programme and preparation guide.
2. **During:** the media team uploads daily photos, audio and short videos by stage; editors publish daily updates.
3. **After:** contributors submit testimonies; editors moderate and publish; the edition summary is written.
4. **Close:** the edition is marked archived. It remains open for late submissions.

### 7.5 Content takedown

1. A visitor reports an item, or a person shown in it asks for removal.
2. The report appears in the moderation queue.
3. An editor reviews it and, where justified, unpublishes immediately.
4. The decision is recorded and the reporter is informed.

---

## 8. Non-functional requirements

### 8.1 Performance and low-bandwidth use

| ID | Requirement |
|---|---|
| NFR-PRF-01 | The site shall be designed mobile-first; most contributors and many visitors will use a phone. |
| NFR-PRF-02 | Key pages (home, testimony list, a written testimony) shall become usable within 3 seconds on a typical 3G/4G mobile connection. |
| NFR-PRF-03 | Images shall load only as they scroll into view and in a size suited to the screen. |
| NFR-PRF-04 | Video and audio shall not download until the visitor presses play. |
| NFR-PRF-05 | Static files and media shall be served through a content delivery network so that visitors outside Rwanda get comparable speed. |
| NFR-PRF-06 | The system shall remain responsive during the August peak. The expected peak load is to be estimated (Q3). |

### 8.2 Security

| ID | Requirement |
|---|---|
| NFR-SEC-01 | All traffic shall use HTTPS. |
| NFR-SEC-02 | Passwords shall be stored using a strong, salted, one-way hash. |
| NFR-SEC-03 | The system shall be protected against the common web risks listed in the OWASP Top 10. |
| NFR-SEC-04 | Uploads shall be checked by actual file type, size-limited, virus-scanned, and stored where they cannot be executed. |
| NFR-SEC-05 | Sign-in, registration, submission and contact forms shall be rate-limited and protected against bots. |
| NFR-SEC-06 | Unpublished media shall not be reachable by a public address. |
| NFR-SEC-07 | Access to the administration area shall be limited by role, and every privileged action shall be logged. |
| NFR-SEC-08 | Software dependencies shall be kept up to date, with security patches applied promptly. |

### 8.3 Privacy, consent and data protection

| ID | Requirement |
|---|---|
| NFR-PRV-01 | The system shall comply with Rwanda's Law No. 058/2021 on the protection of personal data and privacy, and with GDPR for visitors in the European Union. |
| NFR-PRV-02 | Because testimonies reveal religious belief, which is sensitive personal data, publication shall rest on the contributor's explicit, recorded consent. |
| NFR-PRV-03 | The consent record (who, what, when, which wording) shall be stored with each submission. |
| NFR-PRV-04 | Content identifying children shall require guardian consent. |
| NFR-PRV-05 | A person shall be able to have their content and account removed on request, within a defined period. |
| NFR-PRV-06 | The site shall publish a clear privacy policy and terms of use in every supported language. |
| NFR-PRV-07 | Only the personal data needed for the stated purposes shall be collected. |
| NFR-PRV-08 | Cookies that are not strictly necessary shall be set only after consent. |

Registration with the national data protection authority and the legal basis for hosting data outside Rwanda should be confirmed with a legal adviser (Q10).

### 8.4 Usability and accessibility

| ID | Requirement |
|---|---|
| NFR-USE-01 | The site shall meet WCAG 2.1 level AA. |
| NFR-USE-02 | All images shall have alternative text; video should have subtitles; audio should have a transcript or summary. |
| NFR-USE-03 | The submission form shall be completable by a first-time user on a phone without instructions. |
| NFR-USE-04 | Text shall be legible at default size, with sufficient contrast, and pages shall work with keyboard navigation and screen readers. |
| NFR-USE-05 | The site shall work on the current and previous major versions of Chrome, Safari, Firefox and Edge, and on common Android browsers. |

### 8.5 Languages

| ID | Requirement |
|---|---|
| NFR-LNG-01 | The interface shall be available in Kinyarwanda, English and French at launch (Q6). |
| NFR-LNG-02 | Further languages (for example Kiswahili) shall be addable without code changes. |
| NFR-LNG-03 | Content is shown in its original language with a clear label; translations are added by editors where available. |
| NFR-LNG-04 | Dates and numbers shall follow the conventions of the selected language. |

### 8.6 Reliability, backup and preservation

| ID | Requirement |
|---|---|
| NFR-REL-01 | The site shall be available at least 99.5% of each month, excluding announced maintenance. |
| NFR-REL-02 | The database shall be backed up daily and media continuously or daily, with copies held in a separate location. |
| NFR-REL-03 | Restoring from backup shall be tested at least twice a year. |
| NFR-REL-04 | Original uploaded media shall be kept unaltered for long-term preservation, in addition to the web versions. |
| NFR-REL-05 | Published content shall keep its web address permanently; changed addresses shall redirect. |

### 8.7 Maintainability and scalability

| ID | Requirement |
|---|---|
| NFR-MNT-01 | Source code shall be kept in version control with a documented setup and deployment procedure. |
| NFR-MNT-02 | There shall be separate test and live environments. |
| NFR-MNT-03 | Media storage shall be able to grow without redesign as editions accumulate. |
| NFR-MNT-04 | Editors shall be able to carry out all routine content tasks without a developer. |
| NFR-MNT-05 | An administrator guide and an editor guide shall be delivered with the system. |

---

## 9. Data model

### 9.1 Main entities

<!-- figure: er -->

| Entity | Key attributes | Relationships |
|---|---|---|
| **User** | name, display name, email, phone (optional), password hash, role, country, bio, photo, preferred language, status | submits many Testimonies; writes many Comments |
| **Edition** | year, title, theme, start date, end date, summary, status | has many Testimonies, Albums, Programme items |
| **Station** | name, district, order on route, description, significance, coordinates, cover image | has many Testimonies, Albums |
| **Stage** | day number, from Station, to Station, distance, description | belongs to the route; has Programme items per Edition |
| **Programme item** | edition, stage or station, date and time, title, description | belongs to Edition |
| **Testimony** | title, slug, body, excerpt, format, language, attribution mode, status, featured flag, published date | belongs to User, Edition, optional Station; has many Media items, Themes, Comments; may be a translation of another Testimony |
| **Media item** | type (photo, video, audio), file reference, external video address, caption, credit, alternative text, duration, size, processing status | belongs to Testimony and/or Album |
| **Album** | title, description, cover, date | belongs to Edition, optional Station; has many Media items |
| **Theme** | name, slug (for example healing, conversion, thanksgiving, youth) | many-to-many with Testimony |
| **Consent record** | user, testimony, consent text version, timestamp, guardian confirmation | belongs to Testimony |
| **Moderation action** | testimony, editor, action, note, timestamp | belongs to Testimony and User |
| **Comment / Intention** | author, text, status, timestamp | belongs to Testimony (comments) |
| **Report** | reporter contact, reason, status, resolution | refers to Testimony or Media item |
| **Page** | title, slug, body, language | static content |
| **Subscriber** | email, language, status, consent timestamp | newsletter |
| **Audit log entry** | actor, action, target, timestamp | system-wide |

### 9.2 Key rules

- A Testimony belongs to exactly one Edition and at most one Station.
- A Testimony cannot be Published without a Consent record and an approving Moderation action.
- Deleting a User does not delete their published testimonies unless they ask; authorship is anonymised instead.
- Translations share the same Edition, Station and Media as the original.

---

## 10. Technical architecture and constraints

### 10.1 Logical architecture

<!-- figure: arch -->

| Layer | Component | Role |
|---|---|---|
| Presentation | Public website (built from the template) | Pages for visitors and contributors, responsive, multilingual |
| Presentation | Administration area | Moderation, content and user management |
| Application | Web application | Business rules, permissions, workflows, search |
| Application | Background workers | Media processing, email sending, scheduled publication |
| Data | Relational database | All structured content and accounts |
| Data | Object storage | Photos, audio, original video files |
| Delivery | Content delivery network | Fast worldwide delivery of static files and media |
| External | Video platform | Hosting and streaming of video |
| External | Email service | Verification, notifications, newsletter |
| External | Map service | Route map |

### 10.2 Recommended technology (to be confirmed once the template is reviewed)

The choice depends on how the template is built (plain HTML/CSS, a WordPress theme, or a JavaScript framework) and on who will maintain the site (Q7). Two viable paths:

| | Path A — Custom application *(recommended)* | Path B — WordPress |
|---|---|---|
| Approach | Laravel (PHP) with a MySQL or PostgreSQL database; template converted to server-rendered views | Template converted to a WordPress theme; custom post types and plugins |
| Fit with requirements | Exact fit for the submission, consent and moderation workflows and the edition/station model | Good for publishing; contributor submission and consent need plugins or custom code |
| Time to first release | Longer | Shorter |
| Maintenance | Needs a developer for changes | Many administrators already know it; plugin updates need discipline for security |
| Best when | A developer or team is available long-term | The team is non-technical and speed matters most |

**Recommendation:** Path A, because the contributor submission, consent and moderation workflow is the core of this product and is where off-the-shelf blog software fits least well. If no developer will be available after launch, choose Path B.

Common to both paths:

- **Video:** embed from YouTube or Vimeo. Self-hosting video streaming is costly and unnecessary at this stage.
- **Media storage:** S3-compatible object storage with a content delivery network.
- **Map:** OpenStreetMap with Leaflet (no licence cost).
- **Search:** database full-text search at launch; a dedicated search engine later if volume requires.
- **Email:** a transactional email service.

### 10.3 Constraints

- The existing template is the design foundation and must be reused.
- The team operating the site is expected to be small and partly volunteer.
- Many contributors will have limited connectivity and mid-range Android phones.
- Budget and hosting location are not yet defined (Q9).
- Usage peaks sharply in August each year.

---

## 11. Delivery phases

The work is delivered in four phases; each closes with a gate before the next begins.

<!-- figure: roadmap -->

### Phase 0 — Foundations

- Owner decisions from section 12 are made.
- Template received and reviewed; section 4 finalised.
- Content guidelines, consent wording, privacy policy and terms drafted.
- Visual design adapted and approved.

### Phase 1 — First release (all "Must" requirements)

- Public website, route and stations, editions.
- Written and photo testimonies; video by embed; audio upload and playback.
- Registration, submission form with consent, moderation queue.
- Search and filters, sharing, contact form.
- Administration area, audit log, backups.
- Three languages for the interface.

**Acceptance:** a pilgrim can register on a phone, submit each of the four formats, and see it published after an editor's approval; a visitor can find it by edition, station, format and keyword in any of the three languages; all section 8 security and privacy requirements pass testing.

**Suggested target:** live with archive content well before the next August edition, so that it is tested before the peak.

### Phase 2 — Enrichment ("Should" requirements)

- Interactive route map, countdown, preparation guide.
- In-browser audio recording, resumable video upload, subtitles and transcripts.
- Comments, newsletter, content translation workflow, scheduled publishing.
- Analytics dashboards, two-step verification for staff.

### Phase 3 — Growth ("Could" requirements and beyond)

- Prayer intentions wall, saved lists, phone or social sign-in.
- Pilgrim registration for upcoming editions.
- Donations, live streaming links, installable mobile experience with offline reading.

---

## 12. Assumptions, risks and open questions

### 12.1 Assumptions

- The four days map onto the four stages as shown in section 2.2.
- The organising committee has the right to publish historical photos and recordings it holds.
- An editorial team of at least two people will be available, with more during August.
- Video will be hosted on an external video platform.
- The template's licence allows modification and use for this project.

### 12.2 Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Content published without proper consent, especially of children or vulnerable people | Harm to individuals; legal exposure | Mandatory consent step, moderation before publishing, fast takedown |
| Testimonies claiming miracles or messages that the Church has not recognised | Doctrinal and reputational harm | Content guidelines, spiritual reviewer role, standard disclaimer on personal testimonies |
| Moderation backlog after each edition | Contributors discouraged | Extra volunteer moderators in August–September; clear queue and status messages |
| Low submission rate due to connectivity or digital literacy | Thin archive | Mobile-first form, assisted submission by the media team at stations, WhatsApp-style simplicity |
| Media storage and bandwidth costs growing each year | Budget overrun | External video hosting, image optimisation, storage quotas, annual cost review |
| Dependence on one developer or volunteer | Site becomes unmaintainable | Documentation, standard technology, at least two trained administrators |
| Spam or abusive submissions | Team time wasted; reputational harm | Verified accounts, bot protection, rate limits, pre-moderation |

### 12.3 Open questions for the project owner

| # | Question | Why it matters |
|---|---|---|
| Q1 | Is the name "KIHEBO PILGRIMS" intentional, or should it be "KIBEHO PILGRIMS"? | Domain, logo, search visibility |
| Q2 | What are the exact daily stages, distances and programme? | Route module content |
| Q3 | What volumes do you expect (pilgrims per edition, submissions, visitors)? | Capacity, cost, measurable targets |
| Q4 | Who gives Church approval for content, and is a formal reviewer needed? | Moderation workflow |
| Q5 | When can the template files be provided, and what is their licence? | Section 4, technology choice |
| Q6 | Which languages at launch? (Proposed: Kinyarwanda, English, French) | Scope and translation effort |
| Q7 | Who will maintain the site after launch, and with what skills? | Path A or Path B in section 10.2 |
| Q8 | Should visitors be able to comment, post prayer intentions, both, or neither? | Engagement module and moderation load |
| Q9 | What is the budget and the preferred hosting location (in Rwanda or abroad)? | Architecture and data protection |
| Q10 | Who owns the platform legally (parish, diocese, association, individual)? | Data controller, policies, domain ownership |
| Q11 | Is there existing material from past editions to load at launch, and in what form? | Migration effort, launch content |
| Q12 | What is the target launch date? | Phase planning |

---

## Appendix A — Proposed site map

<!-- figure: sitemap -->

- **Home**
- **The Pilgrimage** — History · Spiritual meaning · Kibeho and Our Lady of Sorrows · Prepare for the pilgrimage
- **The Route** — Overview and map · Musambira · Ruhango · Nyanza · Murambi · Kibeho
- **Testimonies** — All · Stories · Share your testimony
- **Gallery** — Albums by edition and station
- **Videos**
- **Audio** — Testimonies · Hymns · Homilies · Prayers
- **Editions** — One archive page per year
- **News**
- **About** — Organisers · Partners · Contact
- **Account** — Sign in · Register · My submissions · Profile
- **Footer** — Privacy policy · Terms of use · Content guidelines · Social links

## Appendix B — Documents to prepare alongside the build

1. Content and moderation guidelines.
2. Consent statement wording (adult, guardian).
3. Privacy policy and terms of use.
4. Editor guide and administrator guide.
5. Test plan mapped to the requirement identifiers in this document.

## Appendix C — Traceability: objectives to requirements

| Objective | Modules | Key requirements |
|---|---|---|
| OBJ-1 Preserve | M3, M4–M7, M13 | FR-EDN-01 to 04, NFR-REL-02 to 05 |
| OBJ-2 Collect | M5–M8, M10 | FR-SUB-01 to 09, FR-PHO-02, FR-VID-02, FR-AUD-01, FR-AUD-03 |
| OBJ-3 Share | M1, M11, M12 | FR-PUB-03, FR-SRC-01 to 04, FR-ENG-01, NFR-LNG-01, NFR-PRF-05 |
| OBJ-4 Protect | M8, M9 | FR-SUB-03, FR-SUB-04, FR-MOD-01, FR-MOD-06, FR-PHO-06, NFR-PRV-01 to 05 |
| OBJ-5 Inform | M1, M2, M3 | FR-PUB-04, FR-PUB-05, FR-RTE-01 to 04, FR-EDN-01 |
| OBJ-6 Sustain | M9, M13 | FR-PUB-07, FR-ADM-01 to 07, NFR-MNT-04, NFR-MNT-05 |
