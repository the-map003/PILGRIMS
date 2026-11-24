"""Builds KIHEBO-PILGRIMS-SRS.docx from SRS-Kihebo-Pilgrims.md, drawing the diagrams on the way.

Run:  python build_srs.py
Needs: python-docx, matplotlib
"""
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon, Rectangle, Circle

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "SRS-Kihebo-Pilgrims.md")
OUT = os.path.join(HERE, "KIHEBO-PILGRIMS-SRS.docx")
DIAG = os.path.join(HERE, "diagrams")
os.makedirs(DIAG, exist_ok=True)

# ---------------------------------------------------------------- palette
BLUE, MID, LIGHT = "#1F3F77", "#3E63A8", "#E8EEF7"
GOLD, GOLDL = "#B8892B", "#FBF3E0"
INK, GREY, LINE, WHITE, PALE = "#1B2430", "#5B6573", "#7A8699", "#FFFFFF", "#F6F8FB"

plt.rcParams["font.family"] = ["Segoe UI", "Calibri", "DejaVu Sans"]


# ================================================================ DIAGRAMS
def canvas(h, w=100):
    fig = plt.figure(figsize=(8, 8 * h / w))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    path = os.path.join(DIAG, name + ".png")
    fig.savefig(path, dpi=220, facecolor="white")
    plt.close(fig)
    return path


def box(ax, x, y, w, h, text="", fc=WHITE, ec=LINE, tc=INK, fs=8, bold=False, lw=1.1, r=1.0, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw, ls=ls, zorder=2))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc,
                fontweight="bold" if bold else "normal", zorder=3, linespacing=1.25)


def label(ax, x, y, text, fs=7, color=GREY, ha="center", va="center", bold=False, italic=False, rot=0):
    ax.text(x, y, text, ha=ha, va=va, fontsize=fs, color=color, zorder=4, rotation=rot,
            fontweight="bold" if bold else "normal", fontstyle="italic" if italic else "normal",
            linespacing=1.2)


def arrow(ax, pts, color=LINE, lw=1.2):
    """Poly-line through pts with an arrowhead on the last segment."""
    for a, b in zip(pts[:-2], pts[1:-1]):
        ax.plot([a[0], b[0]], [a[1], b[1]], color=color, lw=lw, zorder=1, solid_capstyle="round")
    ax.annotate("", xy=pts[-1], xytext=pts[-2], zorder=1,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0, mutation_scale=9))


def line(ax, pts, color=LINE, lw=1.1):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, lw=lw, zorder=1)


def fig_context():
    fig, ax = canvas(60)
    label(ax, 11.5, 56.5, "People", fs=9, color=BLUE, bold=True)
    label(ax, 88.5, 56.5, "External services", fs=9, color=BLUE, bold=True)
    box(ax, 38, 5, 24, 48, fc=BLUE, ec=BLUE, r=1.5)
    label(ax, 50, 32, "KIHEBO PILGRIMS\nplatform", fs=10.5, color=WHITE, bold=True)
    label(ax, 50, 23, "public website\nsubmissions\nmoderation\narchive", fs=7.5, color="#D5DEEE")
    ys = [45, 35.5, 26, 16.5, 7]
    left = [("Visitor", "read, search, share"),
            ("Contributor\n(pilgrim, participant)", "submit testimonies"),
            ("Media team", "upload media"),
            ("Editor / moderator", "review and publish"),
            ("Administrator", "manage, configure")]
    right = [("Video platform", "embed video"),
             ("Email service", "notifications"),
             ("Map service", "route map"),
             ("Storage and CDN", "media delivery"),
             ("Search engines and\nsocial networks", "sitemap, previews")]
    for y, (name, act) in zip(ys, left):
        box(ax, 1, y, 21, 7, name, fc=GOLDL, ec=GOLD, fs=8)
        arrow(ax, [(22, y + 3.5), (38, y + 3.5)])
        label(ax, 30, y + 4.6, act)
    for y, (name, act) in zip(ys, right):
        box(ax, 78, y, 21, 7, name, fc=LIGHT, ec=MID, fs=8)
        arrow(ax, [(62, y + 3.5), (78, y + 3.5)])
        label(ax, 70, y + 4.6, act)
    return save(fig, "01-system-context")


def fig_route():
    fig, ax = canvas(32)
    xs = [10, 30, 50, 70, 90]
    names = ["Musambira", "Ruhango", "Nyanza", "Murambi", "Kibeho"]
    dists = ["Kamonyi District", "Ruhango District", "Nyanza District", "Huye District", "Nyaruguru District"]
    notes = ["Starting point", "Shrine of Jesus of\nDivine Mercy", "Christ the King", "Stage stop",
             "Shrine of Our Lady\nof Sorrows"]
    y = 17
    ax.plot([xs[0], xs[-1]], [y, y], color=BLUE, lw=3, zorder=1, solid_capstyle="round")
    for i, x in enumerate(xs):
        last = i == 4
        ax.add_patch(Circle((x, y), 3.0 if last else 2.4, fc=GOLD if last else WHITE,
                            ec=GOLD if last else BLUE, lw=2, zorder=3))
        label(ax, x, y, str(i + 1), fs=9, color=WHITE if last else BLUE, bold=True)
        label(ax, x, 26.5, names[i], fs=10, color=INK, bold=True)
        label(ax, x, 23.3, dists[i], fs=7.2)
        label(ax, x, 10.2, notes[i], fs=7.5, color=INK, va="top")
    for i in range(4):
        label(ax, (xs[i] + xs[i + 1]) / 2, y + 1.9, f"Day {i + 1}*", fs=7.5, color=GOLD, bold=True)
    label(ax, 50, 2.2, "Arrival in preparation for 15 August, the Solemnity of the Assumption.   "
                       "* Daily stages assumed, to be confirmed.", fs=7, italic=True)
    return save(fig, "02-pilgrimage-route")


def fig_usecase():
    fig, ax = canvas(72)
    ax.add_patch(Rectangle((22, 2), 56, 68, fc=PALE, ec=BLUE, lw=1.4, zorder=0))
    label(ax, 50, 67.3, "KIHEBO PILGRIMS", fs=9, color=BLUE, bold=True)

    def ell(cx, cy, text):
        ax.add_patch(Ellipse((cx, cy), 25, 4.7, fc=WHITE, ec=MID, lw=1.1, zorder=2))
        label(ax, cx, cy, text, fs=7.3, color=INK)

    left_groups = [
        ("Visitor", ["Browse and search content", "View testimonies and media", "Share content",
                     "Register and sign in"]),
        ("Contributor", ["Submit a testimony", "Track submission status", "Withdraw a testimony",
                         "Manage own profile"]),
        ("Media team", ["Bulk-upload media", "Create albums"]),
    ]
    y = 62.0
    for actor, cases in left_groups:
        ys = []
        for c in cases:
            ell(36.5, y, c)
            ys.append(y)
            y -= 5.9
        y -= 1.2
        cy = sum(ys) / len(ys)
        box(ax, 1, cy - 3, 15, 6, actor, fc=GOLDL, ec=GOLD, fs=8, bold=True)
        for yy in ys:
            line(ax, [(16, cy), (24, yy)])
    right_groups = [
        ("Editor /\nmoderator", ["Review submissions", "Edit and publish content",
                                 "Moderate comments, reports", "Manage editions and route"]),
        ("Administrator", ["Manage users and roles", "Configure site settings",
                           "View audit log and reports"]),
    ]
    y = 59.0
    for actor, cases in right_groups:
        ys = []
        for c in cases:
            ell(63.5, y, c)
            ys.append(y)
            y -= 7.6
        y -= 4.0
        cy = sum(ys) / len(ys)
        box(ax, 84, cy - 3, 15, 6, actor, fc=GOLDL, ec=GOLD, fs=8, bold=True)
        for yy in ys:
            line(ax, [(84, cy), (76, yy)])
    return save(fig, "03-use-cases")


def fig_modules():
    fig, ax = canvas(50)
    groups = [
        ("Public experience", ["M1  Public website", "M2  Route and stations", "M3  Editions archive",
                               "M11  Search and discovery", "M12  Engagement"]),
        ("Content formats", ["M4  Testimonies", "M5  Photo gallery", "M6  Video", "M7  Audio"]),
        ("Contribution and\neditorial", ["M8  Submission", "M9  Moderation and\npublishing",
                                        "M10  Accounts and roles"]),
        ("Operations", ["M13  Administration", "M14  Analytics and\nreporting"]),
    ]
    for i, (name, mods) in enumerate(groups):
        x = 1 + i * 25
        box(ax, x, 2, 23, 46, fc=LIGHT, ec=MID, r=1.2)
        label(ax, x + 11.5, 44, name, fs=8.8, color=BLUE, bold=True)
        y = 33.8
        for m in mods:
            box(ax, x + 1.5, y, 20, 5.8, m, fs=7.6)
            y -= 7.2
    return save(fig, "04-modules")


def fig_state():
    fig, ax = canvas(38)
    top = [("Draft", 2), ("Submitted", 22), ("In review", 42), ("Approved", 62), ("Published", 83)]
    for name, x in top:
        pub = name == "Published"
        box(ax, x, 24, 15, 7, name, fc=BLUE if pub else LIGHT, ec=BLUE if pub else MID,
            tc=WHITE if pub else INK, fs=8.5, bold=True)
    for (x1, lab) in [(17, "submit"), (37, "editor opens"), (57, "approve")]:
        arrow(ax, [(x1, 27.5), (x1 + 5, 27.5)])
        label(ax, x1 + 2.5, 33, lab)
    arrow(ax, [(77, 27.5), (83, 27.5)])
    label(ax, 80, 33, "publish or schedule")
    box(ax, 20, 6, 17, 7, "Changes\nrequested", fc=GOLDL, ec=GOLD, fs=8)
    box(ax, 56, 6, 14, 7, "Rejected", fc=PALE, ec=LINE, fs=8)
    box(ax, 83, 6, 15, 7, "Withdrawn or\nunpublished", fc=PALE, ec=LINE, fs=8)
    arrow(ax, [(45, 24), (37, 10.5)])
    label(ax, 43.5, 15.5, "request changes", ha="left")
    arrow(ax, [(28.5, 13), (28.5, 24)])
    label(ax, 27.5, 18.5, "resubmit", ha="right")
    arrow(ax, [(53, 24), (63, 13)])
    label(ax, 60.5, 19.5, "reject", ha="left")
    arrow(ax, [(90.5, 24), (90.5, 13)])
    label(ax, 89.5, 18.5, "withdrawal\nor takedown", ha="right")
    return save(fig, "05-testimony-lifecycle")


def fig_swimlane():
    fig, ax = canvas(49)
    lanes = [("Contributor", 33, 15.5, WHITE), ("System", 19.5, 13.5, PALE), ("Editor", 0.5, 19, WHITE)]
    for name, y, h, fc in lanes:
        ax.add_patch(Rectangle((0.5, y), 99, h, fc=fc, ec=LINE, lw=1, zorder=0))
        ax.add_patch(Rectangle((0.5, y), 5, h, fc=LIGHT, ec=LINE, lw=1, zorder=0))
        label(ax, 3, y + h / 2, name, fs=8, color=BLUE, bold=True, rot=90)
    W, H = 17, 7
    box(ax, 8, 37, W, H, "Complete form,\nattach files, consent", fs=7.4)
    box(ax, 70.5, 37, W, H, "Revise and\nresubmit", fs=7.4, fc=GOLDL, ec=GOLD)
    box(ax, 30, 22.8, W, H, "Validate, scan and\nprocess media", fs=7.4)
    box(ax, 51, 22.8, W, H, "Add to review\nqueue", fs=7.4)
    box(ax, 85, 22.8, 14, H, "Publish and\nnotify", fs=7.4, fc=BLUE, ec=BLUE, tc=WHITE, bold=True)
    box(ax, 51, 8.5, W, H, "Review against\ncontent guidelines", fs=7.4)
    ax.add_patch(Polygon([(71, 12), (79, 17.5), (87, 12), (79, 6.5)], closed=True, fc=LIGHT, ec=MID, lw=1.2,
                         zorder=2))
    label(ax, 79, 12, "Decision", fs=7.6, color=INK, bold=True)
    box(ax, 85, 1.5, 14, 5.6, "Reject with\nreason", fs=7.2, fc=PALE)
    arrow(ax, [(25, 40.5), (35, 40.5), (35, 29.8)])
    arrow(ax, [(70.5, 40.5), (43, 40.5), (43, 29.8)])
    arrow(ax, [(47, 26.3), (51, 26.3)])
    arrow(ax, [(59.5, 22.8), (59.5, 15.5)])
    arrow(ax, [(68, 12), (71, 12)])
    arrow(ax, [(79, 17.5), (79, 37)])
    label(ax, 78.2, 27.5, "changes\nrequested", ha="right")
    arrow(ax, [(87, 12), (92, 12), (92, 22.8)])
    label(ax, 93, 16.5, "approve", ha="left")
    arrow(ax, [(79, 6.5), (79, 4.3), (85, 4.3)])
    label(ax, 78.2, 4.3, "reject", ha="right")
    return save(fig, "06-submission-flow")


def fig_er():
    fig, ax = canvas(62, w=104)

    def ent(x, y, name, attrs, w=16, h=8, main=False):
        box(ax, x, y, w, h, fc=BLUE if main else WHITE, ec=BLUE if main else MID, lw=1.3)
        label(ax, x + w / 2, y + h - 2.6, name, fs=8.3, color=WHITE if main else BLUE, bold=True)
        label(ax, x + w / 2, y + 2.6, attrs, fs=6.2, color="#D5DEEE" if main else GREY)

    def rel(p1, p2, c1="", c2="", off=1.3, d2=None):
        line(ax, [p1, p2])
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        L = (dx * dx + dy * dy) ** 0.5
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        d = min(2.4, L * 0.3)
        if c1:
            label(ax, p1[0] + ux * d + nx * off, p1[1] + uy * d + ny * off, c1, fs=7, color=INK, bold=True)
        if c2:
            d = d2 or d
            label(ax, p2[0] - ux * d + nx * off, p2[1] - uy * d + ny * off, c2, fs=7, color=INK, bold=True)

    ent(2, 44, "Programme item", "date, time, title")
    ent(24, 44, "Edition", "year, theme, dates")
    ent(46, 44, "Station", "name, district, order")
    ent(68, 44, "Stage", "day, distance")
    ent(2, 24.5, "User", "name, email, role")
    ent(40, 24, "Testimony", "title, format, language,\nstatus, attribution", w=19, h=9.5, main=True)
    ent(65, 24.5, "Media item", "type, file, caption")
    ent(87, 24.5, "Album", "title, date, cover")
    ent(2, 4, "Consent record", "wording, timestamp")
    ent(24, 4, "Moderation action", "action, note, editor")
    ent(46, 4, "Comment", "text, status")
    ent(68, 4, "Theme", "name")

    rel((24, 48), (18, 48), "1", "N")
    rel((62, 48), (68, 48), "2", "N")
    rel((34, 44), (45, 33.5), "1", "N")
    rel((54, 44), (52, 33.5), "0..1", "N", off=-2.0)
    rel((18, 28.5), (40, 28.5), "1", "N")
    rel((59, 28.5), (65, 28.5), "1", "N")
    rel((81, 28.5), (87, 28.5), "N", "1")
    rel((42, 24), (12, 12), "1", "1", d2=5)
    rel((46, 24), (33, 12), "1", "N", d2=3.2)
    rel((51, 24), (54, 12), "1", "N", off=-1.3, d2=3.2)
    rel((56, 24), (75, 12), "N", "N", off=-1.3, d2=4.5)
    # Edition 1 - N Album, routed above the top row
    line(ax, [(32, 52), (32, 58), (95, 58), (95, 32.5)])
    label(ax, 33.3, 54.5, "1", fs=7, color=INK, bold=True)
    label(ax, 96.3, 35, "N", fs=7, color=INK, bold=True)
    return save(fig, "07-data-model")


def fig_arch():
    fig, ax = canvas(62)
    for x, name in [(3, "Visitors"), (27, "Contributors"), (51, "Editors and\nadministrators")]:
        box(ax, x, 53, 22, 7, name, fc=GOLDL, ec=GOLD, fs=8)
        arrow(ax, [(x + 11, 53), (x + 11, 48)])
    box(ax, 3, 41, 70, 7, "HTTPS   ·   Content delivery network (pages, images, audio)", fc=PALE, fs=8)
    arrow(ax, [(38, 41), (38, 37)])
    box(ax, 3, 16, 70, 21, fc=LIGHT, ec=MID, r=1.2)
    label(ax, 38, 34.2, "Web application", fs=9, color=BLUE, bold=True)
    box(ax, 5.5, 18.5, 21, 12.5, "Public website\n(built from the\ntemplate)", fs=7.6)
    box(ax, 27.5, 18.5, 21, 12.5, "Administration area\n(moderation, content,\nusers)", fs=7.6)
    box(ax, 49.5, 18.5, 21, 12.5, "Background workers\n(media processing,\nemail, scheduling)", fs=7.6)
    arrow(ax, [(19.5, 16), (19.5, 11.5)])
    arrow(ax, [(56.5, 16), (56.5, 11.5)])
    box(ax, 3, 2.5, 33, 9, "Relational database\n(content, accounts, audit log)", fc=BLUE, ec=BLUE, tc=WHITE, fs=7.8)
    box(ax, 40, 2.5, 33, 9, "Object storage\n(photos, audio, original video)", fc=BLUE, ec=BLUE, tc=WHITE,
        fs=7.8)
    box(ax, 79, 2.5, 20, 57.5, fc=WHITE, ec=LINE, ls="--", r=1.2)
    label(ax, 89, 56.3, "External services", fs=8.5, color=BLUE, bold=True)
    for y, name in [(41, "Video platform\n(YouTube or Vimeo)"), (24, "Email service"),
                    (7, "Map service\n(OpenStreetMap)")]:
        box(ax, 80.5, y, 17, 10, name, fc=LIGHT, ec=MID, fs=7.3)
    arrow(ax, [(73, 26.5), (79, 26.5)])
    return save(fig, "08-architecture")


def fig_roadmap():
    fig, ax = canvas(42)
    phases = [
        ("Phase 0", "Foundations", ["Owner decisions made", "Template reviewed", "Policies and consent\n   wording drafted",
                                    "Visual design approved"], "Gate: scope and design\nsigned off"),
        ("Phase 1", "First release", ["Public site, route, editions", "Four testimony formats",
                                      "Submission and moderation", "Search, admin, backups", "Three languages"],
         "Gate: all Must\nrequirements accepted"),
        ("Phase 2", "Enrichment", ["Interactive route map", "In-browser audio recording", "Comments, newsletter",
                                   "Translations, scheduling", "Analytics dashboards"],
         "Gate: Should\nrequirements accepted"),
        ("Phase 3", "Growth", ["Prayer intentions wall", "Pilgrim registration", "Donations", "Live-stream links",
                               "Offline mobile reading"], "Ongoing, by priority"),
    ]
    for i, (ph, name, items, gate) in enumerate(phases):
        x = 1 + i * 25
        main = i == 1
        fc = GOLD if main else BLUE
        ax.add_patch(Polygon([(x, 33), (x + 20.5, 33), (x + 23.5, 37), (x + 20.5, 41), (x, 41), (x + 3, 37)],
                             closed=True, fc=fc, ec=fc, zorder=2))
        label(ax, x + 12.5, 38.3, ph, fs=7.5, color=WHITE)
        label(ax, x + 12.5, 35.6, name, fs=9, color=WHITE, bold=True)
        box(ax, x, 9.5, 23, 21.5, fc=GOLDL if main else PALE, ec=GOLD if main else LINE, r=0.8)
        y = 28
        for it in items:
            label(ax, x + 1.5, y, "•  " + it, fs=7.2, color=INK, ha="left", va="top")
            y -= 5.2 if "\n" in it else 3.7
        label(ax, x + 11.5, 4.8, gate, fs=7, color=GOLD if main else BLUE, bold=True)
    return save(fig, "09-delivery-phases")


def fig_sitemap():
    fig, ax = canvas(60)
    box(ax, 42, 52.5, 16, 6, "Home", fc=BLUE, ec=BLUE, tc=WHITE, fs=9.5, bold=True)
    rows = [
        (30, 46.5, [("The Pilgrimage", ["History", "Spiritual meaning", "Kibeho shrine", "Prepare to walk"]),
                    ("The Route", ["Overview and map", "Five station pages"]),
                    ("Testimonies", ["All testimonies", "Stories", "Share your testimony"]),
                    ("Gallery", ["Albums by edition", "Albums by station"]),
                    ("Videos", ["Testimonies", "Documentaries"])]),
        (6, 22.5, [("Audio", ["Testimonies", "Hymns", "Homilies", "Prayers"]),
                   ("Editions", ["One archive per year"]),
                   ("News", ["Announcements", "Daily updates"]),
                   ("About", ["Organisers", "Partners", "Contact"]),
                   ("Account", ["Sign in, register", "My submissions", "Profile"])]),
    ]
    line(ax, [(50, 52.5), (50, 49.5)])
    for y, top, cards in rows:
        line(ax, [(10, top + 3), (90, top + 3)])
        for i, (name, subs) in enumerate(cards):
            x = 1 + i * 20
            line(ax, [(x + 9, top + 3), (x + 9, top)])
            box(ax, x, y, 18, top - y, fc=WHITE, ec=MID, r=0.8)
            ax.add_patch(Rectangle((x + 0.25, top - 4.6), 17.5, 4.35, fc=LIGHT, ec="none", zorder=2))
            label(ax, x + 9, top - 2.5, name, fs=8.2, color=BLUE, bold=True)
            yy = top - 6.6
            for s in subs:
                label(ax, x + 1.5, yy, s, fs=7.1, color=INK, ha="left")
                yy -= 2.55
    line(ax, [(20, 49.5), (20, 25.5)])   # trunk to the second row, through the gap between cards
    label(ax, 50, 2.5, "Footer on every page:  Privacy policy   ·   Terms of use   ·   Content guidelines   ·   "
                       "Social links", fs=7.2, italic=True)
    return save(fig, "10-site-map")


FIGURES = {
    "context": (fig_context, "System context: who uses the platform and which external services it relies on."),
    "route": (fig_route, "The pilgrimage route: five stations walked over four days."),
    "usecase": (fig_usecase, "Use case overview by role."),
    "modules": (fig_modules, "The fourteen modules, grouped by purpose."),
    "state": (fig_state, "Life cycle of a testimony, from draft to publication."),
    "swimlane": (fig_swimlane, "Submission and moderation: who does what."),
    "er": (fig_er, "Main entities and their relationships (1 = one, N = many)."),
    "arch": (fig_arch, "Logical architecture."),
    "roadmap": (fig_roadmap, "Delivery phases and the gate that closes each one."),
    "sitemap": (fig_sitemap, "Proposed site map."),
}

# ================================================================ DOCUMENT
C_BLUE, C_MID = RGBColor(0x1F, 0x3F, 0x77), RGBColor(0x3E, 0x63, 0xA8)
C_GOLD, C_GREY, C_INK = RGBColor(0xB8, 0x89, 0x2B), RGBColor(0x5B, 0x65, 0x73), RGBColor(0x1B, 0x24, 0x30)
FONT = "Calibri"
PAGE_W = 6.27  # A4 text width in inches with 1 in margins

TOK = re.compile(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*|`[^`]+?`)")


def set_font(run, name=FONT, size=None, color=None, bold=None, italic=None):
    run.font.name = name
    rpr = run._r.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), name)
    if size:
        run.font.size = Pt(size)
    if color is not None:
        run.font.color.rgb = color
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def add_inline(p, text, size=None, color=None, bold=None):
    for part in TOK.split(text):
        if not part:
            continue
        if part.startswith("**"):
            set_font(p.add_run(part[2:-2]), size=size, color=color, bold=True)
        elif part.startswith("`"):
            set_font(p.add_run(part[1:-1]), name="Consolas", size=(size or 11) - 1, color=color, bold=bold)
        elif part.startswith("*"):
            set_font(p.add_run(part[1:-1]), size=size, color=color, bold=bold, italic=True)
        elif "✓" in part:
            set_font(p.add_run(part), name="Segoe UI Symbol", size=size, color=C_BLUE, bold=True)
        else:
            set_font(p.add_run(part), size=size, color=color, bold=bold)


def plain(text):
    return re.sub(r"[*`]", "", text)


def shade(el_pr, fill):
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    el_pr.append(shd)


def add_field(p, instr, placeholder="", size=None, color=None):
    def fld(kind):
        r = p.add_run()
        f = OxmlElement("w:fldChar")
        f.set(qn("w:fldCharType"), kind)
        r._r.append(f)
    fld("begin")
    r = p.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = instr
    r._r.append(it)
    fld("separate")
    set_font(p.add_run(placeholder), size=size, color=color)
    fld("end")


def para(doc, text="", size=None, color=None, bold=None, align=None, before=None, after=None, keep=False):
    p = doc.add_paragraph()
    if text:
        add_inline(p, text, size=size, color=color, bold=bold)
    pf = p.paragraph_format
    if align is not None:
        p.alignment = align
    if before is not None:
        pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    pf.keep_with_next = keep
    return p


def callout(doc, text):
    p = para(doc, text, size=10.5, before=4, after=10)
    p.paragraph_format.left_indent = Inches(0.12)
    p.paragraph_format.right_indent = Inches(0.12)
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    left = OxmlElement("w:left")
    for k, v in (("w:val", "single"), ("w:sz", "24"), ("w:space", "8"), ("w:color", "B8892B")):
        left.set(qn(k), v)
    bdr.append(left)
    ppr.append(bdr)
    shade(ppr, "FBF3E0")


def add_table(doc, rows, aligns, header=True, font=9.5):
    ncol = len(rows[0])
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b = OxmlElement(f"w:{side}")
        for k, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "0"), ("w:color", "BFC8D6")):
            b.set(qn(k), v)
        borders.append(b)
    mar = OxmlElement("w:tblCellMar")
    for side, w in (("top", 55), ("left", 100), ("bottom", 55), ("right", 100)):
        m = OxmlElement(f"w:{side}")
        m.set(qn("w:w"), str(w))
        m.set(qn("w:type"), "dxa")
        mar.append(m)
    layout = tblPr.find(qn("w:tblLayout"))
    look = tblPr.find(qn("w:tblLook"))
    (layout if layout is not None else look).addprevious(borders)
    if look is not None:
        look.addprevious(mar)
    else:
        tblPr.append(mar)

    # column widths: room for the longest word, the rest shared by text length
    per_char = 0.078 * font / 9.5
    minw, weight = [], []
    for c in range(ncol):
        cells = [plain(r[c]) for r in rows]
        longest_word = max((len(w) for cell in cells for w in re.split(r"[\s/]+", cell)), default=1)
        minw.append(min(max(longest_word * per_char + 0.2, 0.45), 1.7))
        weight.append(max(min(max(len(x) for x in cells), 70) - longest_word, 0) ** 0.8)
    spare = PAGE_W - sum(minw)
    if spare < 0:
        widths = [w * PAGE_W / sum(minw) for w in minw]
    elif sum(weight) == 0:
        widths = [w + spare / ncol for w in minw]
    else:
        widths = [w + spare * wt / sum(weight) for w, wt in zip(minw, weight)]

    for ri, row in enumerate(rows):
        tr = t.rows[ri]._tr
        trPr = tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        trPr.append(cs)
        if header and ri == 0:
            th = OxmlElement("w:tblHeader")
            trPr.append(th)
        for ci, text in enumerate(row):
            cell = t.cell(ri, ci)
            cell.width = Inches(widths[ci])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            p.paragraph_format.keep_with_next = ri < 2 and len(rows) > 2   # no orphaned header row
            if aligns[ci] == "c":
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if header and ri == 0:
                add_inline(p, plain(text), size=font, color=RGBColor(0xFF, 0xFF, 0xFF), bold=True)
                shade(cell._tc.get_or_add_tcPr(), "1F3F77")
            else:
                add_inline(p, text, size=font, color=C_INK)
                if (ri % 2 == 0) if header else (ri % 2 == 1):
                    shade(cell._tc.get_or_add_tcPr(), "F4F7FB")
    for ci in range(ncol):
        t.columns[ci].width = Inches(widths[ci])
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)
    return t


def style_doc(doc):
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Inches(1))
    st = doc.styles
    n = st["Normal"]
    n.font.name = FONT
    n.font.size = Pt(11)
    n.font.color.rgb = C_INK
    n.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    n.paragraph_format.space_after = Pt(7)
    n.paragraph_format.line_spacing = 1.12
    for name, size, color, before, after in (("Heading 1", 19, C_BLUE, 26, 10), ("Heading 2", 13.5, C_MID, 16, 6)):
        h = st[name]
        h.font.name = FONT
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = color
        rpr = h.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.insert(0, rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.keep_with_next = True
    # gold rule under Heading 1
    ppr = st["Heading 1"].element.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "8"), ("w:space", "4"), ("w:color", "B8892B")):
        bot.set(qn(k), v)
    bdr.append(bot)
    ppr.append(bdr)
    for name in ("List Bullet", "List Bullet 2"):
        st[name].font.name = FONT
        st[name].paragraph_format.space_after = Pt(3)

    # header and footer (not on the cover)
    sec.different_first_page_header_footer = True
    hp = sec.header.paragraphs[0]
    set_font(hp.add_run("KIHEBO PILGRIMS  ·  Software Requirements Specification"), size=8.5, color=C_GREY)
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(fp.add_run("Version 0.1 draft   ·   Page "), size=8.5, color=C_GREY)
    add_field(fp, "PAGE", "1", size=8.5, color=C_GREY)
    set_font(fp.add_run(" of "), size=8.5, color=C_GREY)
    add_field(fp, "NUMPAGES", "1", size=8.5, color=C_GREY)


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def cover(doc):
    for _ in range(5):
        para(doc, "", after=12)
    para(doc, "SOFTWARE REQUIREMENTS SPECIFICATION", size=11, color=C_GOLD, bold=True, after=6)
    p = para(doc, "KIHEBO PILGRIMS", size=40, color=C_BLUE, bold=True, after=2)
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "18"), ("w:space", "10"), ("w:color", "B8892B")):
        bot.set(qn(k), v)
    bdr.append(bot)
    ppr.append(bdr)
    para(doc, "A global digital home for the Musambira – Kibeho pilgrimage", size=15, color=C_GREY, before=14,
         after=4)
    para(doc, "Documenting, preserving and sharing the four-day walk to the Shrine of Our Lady of Sorrows",
         size=11, color=C_GREY, after=60)
    add_table(doc, [["Version", "0.1 — draft for review"],
                    ["Date", "24 November 2026"],
                    ["Status", "Awaiting owner decisions listed in section 12"],
                    ["Product", "KIHEBO PILGRIMS website"]], ["l", "l"], header=False, font=10.5)
    page_break(doc)


def front_matter(doc, captions):
    para(doc, "Document control", size=15, color=C_BLUE, bold=True, after=8)
    add_table(doc, [["Version", "Date", "Change"],
                    ["0.1", "24 November 2026", "First draft for owner review. Template review (section 4) pending."]],
              ["l", "l", "l"])
    para(doc, "Contents", size=15, color=C_BLUE, bold=True, before=14, after=8)
    p = doc.add_paragraph()
    add_field(p, 'TOC \\o "1-2" \\h \\z \\u', "Right-click here and choose Update Field to build the contents.")
    para(doc, "Figures", size=15, color=C_BLUE, bold=True, before=14, after=8)
    for i, cap in enumerate(captions, 1):
        para(doc, f"**Figure {i}.** {cap}", size=10, after=2)
    page_break(doc)


def numbered(doc, num, text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Inches(0.35)
    pf.first_line_indent = Inches(-0.28)
    pf.space_after = Pt(3)
    pf.tab_stops.add_tab_stop(Inches(0.35))
    set_font(p.add_run(f"{num}\t"), color=C_BLUE, bold=True)
    add_inline(p, text)


def build():
    with open(SRC, encoding="utf-8") as f:
        lines = f.read().split("\n")

    order = [m.group(1) for ln in lines for m in [re.match(r"<!-- figure: (\w+) -->", ln.strip())] if m]
    paths = {k: FIGURES[k][0]() for k in order}
    fignum = {k: i + 1 for i, k in enumerate(order)}

    doc = Document()
    style_doc(doc)
    cover(doc)
    front_matter(doc, [FIGURES[k][1] for k in order])

    i, seen_h1, skipped_meta = 0, False, False
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s or s == "---":
            i += 1
            continue
        m = re.match(r"<!-- figure: (\w+) -->", s)
        if m:
            k = m.group(1)
            if doc.paragraphs and doc.element.body[-2].tag == qn("w:p"):
                doc.paragraphs[-1].paragraph_format.keep_with_next = True   # lead-in stays with its figure
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(4)
            p.add_run().add_picture(paths[k], width=Inches(PAGE_W))
            c = para(doc, f"**Figure {fignum[k]}.** {FIGURES[k][1]}", size=9.5, color=C_GREY,
                     align=WD_ALIGN_PARAGRAPH.CENTER, after=12)
            i += 1
            continue
        if s.startswith("# ") and not seen_h1:
            seen_h1 = True
            i += 1
            continue
        if s.startswith("### "):
            doc.add_heading(s[4:], level=2)
            i += 1
            continue
        if s.startswith("## "):
            doc.add_heading(s[3:], level=1)
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            if not skipped_meta:          # the version/date table lives on the cover instead
                skipped_meta = True
                continue
            rows = [[c.strip() for c in r.strip("|").split("|")] for r in block]
            aligns = ["c" if re.fullmatch(r":-+:", c) else "l" for c in rows[1]]
            add_table(doc, [rows[0]] + rows[2:], aligns)
            continue
        if s.startswith(">"):
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(lines[i].strip().lstrip(">").strip())
                i += 1
            callout(doc, " ".join(block))
            continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
        if m:
            indent, marker, text = len(m.group(1)), m.group(2), m.group(3)
            if marker[0].isdigit():
                numbered(doc, marker, text)
            else:
                p = doc.add_paragraph(style="List Bullet 2" if indent >= 2 else "List Bullet")
                add_inline(p, text)
            i += 1
            continue
        block = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(\s*)([-*]|\d+\.)\s+|^[|>#]|^<!--|^---",
                                                                     lines[i].strip()):
            block.append(lines[i].strip())
            i += 1
        text = " ".join(block)
        lead_in = bool(re.fullmatch(r"\*\*[^*]+\*\*.{0,60}", text)) and len(text) < 90
        para(doc, text, keep=lead_in)

    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    build()
