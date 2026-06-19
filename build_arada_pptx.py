#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a stylized PowerPoint proposal deck for the Arada Group
Global Website Digital Transformation RFP.

Style: elevated "architectural editorial" — light architectural minimal base
with dramatic dark bookend slides, oversized Playfair serif, decisive gold
accent, faint watermark numerals, hairline frames and shape-built diagrams.
Fully native / editable .pptx (no external assets).
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
import math

# ------------------------------------------------------------------ palette
INK    = RGBColor(0x17, 0x17, 0x17)   # primary ink
INK2   = RGBColor(0x44, 0x40, 0x3C)   # secondary text
MUTED  = RGBColor(0x6B, 0x6B, 0x66)   # tertiary / captions
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
PAPER  = RGBColor(0xFA, 0xFA, 0xF9)   # warm off-white panel
GOLD   = RGBColor(0xA1, 0x62, 0x07)   # refined gold accent
GOLDT  = RGBColor(0xF4, 0xEC, 0xDD)   # gold tint fill
DARK   = RGBColor(0x1A, 0x17, 0x14)   # warm near-black (bookends)
DARK2  = RGBColor(0x26, 0x22, 0x1D)   # watermark on dark
LINE   = RGBColor(0xD6, 0xD3, 0xCD)   # hairline
LINE2  = RGBColor(0xE5, 0xE2, 0xDC)   # faint hairline
PAPERW = RGBColor(0xEE, 0xEB, 0xE4)   # light watermark on white

# ------------------------------------------------------------------ fonts
DISPLAY = "Playfair Display"   # editorial serif (install if substituted)
BODY    = "Inter"              # clean sans
MONO    = "JetBrains Mono"     # labels (falls back to Consolas)

SW, SH = 13.333, 7.5           # 16:9 slide in inches
FRAME  = 0.40                  # architectural plate inset
CL     = 0.92                  # content left
CW     = SW - 2 * CL           # content width

prs = Presentation()
prs.slide_width  = Inches(SW)
prs.slide_height = Inches(SH)
BLANK = prs.slide_layouts[6]

# ------------------------------------------------------------------ helpers
def slide():
    return prs.slides.add_slide(BLANK)

def bg(s, color):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = color

def _spc(run, pts):
    """letter-spacing in points (editorial tracking)."""
    run.font._rPr.set('spc', str(int(pts * 100)))

def rect(s, x, y, w, h, fill=None, line=None, line_w=0.75, shape=MSO_SHAPE.RECTANGLE, shadow=False):
    sp = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(line_w)
    sp.shadow.inherit = False
    if shadow:
        el = sp._element.spPr
        # subtle soft shadow
        ef = el.makeelement(qn('a:effectLst'), {}); el.append(ef)
        sh = ef.makeelement(qn('a:outerShdw'),
                            {'blurRad':'90000','dist':'40000','dir':'5400000','rotWithShape':'0'})
        ef.append(sh)
        clr = sh.makeelement(qn('a:srgbClr'), {'val':'171717'}); sh.append(clr)
        a = clr.makeelement(qn('a:alpha'), {'val':'14000'}); clr.append(a)
    return sp

def line(s, x, y, w, h, color=GOLD, weight=1.5):
    sp = s.shapes.add_connector(2, Inches(x), Inches(y), Inches(x + w), Inches(y + h))
    sp.line.color.rgb = color; sp.line.width = Pt(weight)
    sp.shadow.inherit = False
    return sp

def txt(s, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
        line_spacing=None, space_after=None, wrap=True):
    """runs = list of (text, font, size, color, bold, italic, tracking) tuples
       or a single such tuple; supports multiple paragraphs via '\n' in text."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = wrap
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(runs, tuple):
        runs = [runs]
    first = True
    for (text, font, size, color, bold, italic, track) in runs:
        for li, linetext in enumerate(text.split('\n')):
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.alignment = align
            if line_spacing: p.line_spacing = line_spacing
            if space_after is not None: p.space_after = Pt(space_after)
            r = p.add_run(); r.text = linetext
            r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
            r.font.italic = italic; r.font.color.rgb = color
            if track: _spc(r, track)
    return tb

def kicker(s, label, num, color=GOLD):
    # small gold square + tracked caps label
    rect(s, CL, 0.92, 0.085, 0.085, fill=color)
    txt(s, CL + 0.18, 0.83, 8, 0.3,
        (f"{label}    /    {num}", MONO, 11.5, color, False, False, 2.4),
        anchor=MSO_ANCHOR.MIDDLE)

def title(s, text, size=33, y=1.32, color=INK, w=CW, em_tail=None):
    runs = [(text, DISPLAY, size, color, True, False, 0)]
    txt(s, CL, y, w, 1.4, runs, line_spacing=1.02)

def lead(s, text, y, w=CW - 0.4, color=INK2, size=14):
    txt(s, CL, y, w, 0.9, (text, BODY, size, color, False, False, 0),
        line_spacing=1.28)

def underrule(s, y, x=CL, w=1.05):
    rect(s, x, y, w, 0.028, fill=GOLD)

def frame(s, page, foot, dark=False):
    """architectural plate frame + gold corner + footer + page number."""
    fcol = RGBColor(0x4A, 0x44, 0x3A) if dark else LINE
    pc   = RGBColor(0x9A, 0x95, 0x8B) if dark else MUTED
    # inset hairline rectangle
    rect(s, FRAME, FRAME, SW - 2*FRAME, SH - 2*FRAME, fill=None, line=fcol, line_w=0.75)
    # gold corner square on the plate's top-left
    rect(s, FRAME - 0.05, FRAME - 0.05, 0.11, 0.11, fill=GOLD)
    # footer (bottom-left) + page (bottom-right)
    txt(s, CL, SH - 0.62, 6, 0.3, (foot, MONO, 9, pc, False, False, 2.2),
        anchor=MSO_ANCHOR.MIDDLE)
    txt(s, SW - CL - 3, SH - 0.62, 3, 0.3, (page, MONO, 9.5, pc, False, False, 2.4),
        align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

def watermark(s, text, color=PAPERW, size=210, x=CL-0.2, y=2.0):
    txt(s, x, y, CW, 4.5, (text, DISPLAY, size, color, True, True, 0))

def card(s, x, y, w, h, title_t, body_t, idx=None, tag=None,
         fill=WHITE, accent=False, title_sz=15, body_sz=10.5):
    bcol = GOLD if accent else LINE2
    fcol = GOLDT if accent else fill
    rect(s, x, y, w, h, fill=fcol, line=bcol, line_w=1.0)
    iy = y + 0.18
    if tag:
        txt(s, x + 0.22, iy, w - 0.4, 0.25,
            (tag.upper(), MONO, 8.5, GOLD, False, False, 1.8))
        iy += 0.30
    elif idx:
        txt(s, x + 0.22, iy, w - 0.4, 0.25,
            (idx, MONO, 9.5, GOLD, False, False, 1.2))
        iy += 0.30
    txt(s, x + 0.22, iy, w - 0.4, 0.6,
        (title_t, DISPLAY, title_sz, INK, True, False, 0), line_spacing=1.0)
    ty = iy + 0.07 + (0.34 if title_sz <= 16 else 0.5) + (0.28 if '\n' in title_t else 0)
    if body_t:
        txt(s, x + 0.22, ty, w - 0.4, h - (ty - y) - 0.15,
            (body_t, BODY, body_sz, INK2, False, False, 0), line_spacing=1.18)

def chevron(s, x, y, color=GOLD, sz=0.16):
    sp = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(x), Inches(y), Inches(sz), Inches(sz))
    sp.rotation = 90
    sp.fill.solid(); sp.fill.fore_color.rgb = color
    sp.line.fill.background(); sp.shadow.inherit = False

# ================================================================== SLIDE 1 · COVER
s = slide(); bg(s, DARK)
# faint oversized watermark word
watermark(s, "ARADA", color=DARK2, size=300, x=2.4, y=0.2)
frame(s, "01 / 24", "ARADA · GLOBAL WEBSITE", dark=True)
rect(s, CL, 1.05, 0.085, 0.085, fill=GOLD)
txt(s, CL + 0.18, 0.96, 9, 0.3,
    ("ARADA GROUP — DIGITAL TRANSFORMATION", MONO, 11.5, GOLD, False, False, 3.0),
    anchor=MSO_ANCHOR.MIDDLE)
# two stacked title lines; gold italic emphasis on the payoff
txt(s, CL, 2.5, CW, 1.2, ("Transforming Arada.com", DISPLAY, 54, WHITE, True, False, 0))
txt(s, CL, 3.35, CW, 1.2, [
    ("into a ", DISPLAY, 54, WHITE, True, False, 0),
    ("scalable digital ecosystem", DISPLAY, 54, GOLD, True, True, 0),
])
line(s, CL, 4.62, 1.4, 0, color=GOLD, weight=2)
txt(s, CL, 4.85, CW - 1.5, 0.9,
    ("A strategic transformation programme for brand, business growth and customer "
     "engagement — built on enterprise WordPress, bilingual by design, future-ready by architecture.",
     BODY, 13.5, RGBColor(0xCF,0xCB,0xC3), False, False, 0), line_spacing=1.3)
# meta row
meta = [("Global Website", "Digital Transformation"),
        ("Submission", "17 July 2026"),
        ("Launch Target", "End Q4 2026")]
mx = CL
for top, bot in meta:
    txt(s, mx, 6.05, 3.0, 0.6, [
        (top.upper(), MONO, 9, RGBColor(0x9A,0x95,0x8B), False, False, 2.0),
        (bot.upper(), MONO, 11, WHITE, True, False, 2.0),
    ], line_spacing=1.25)
    mx += 3.1

# ================================================================== SLIDE 2 · ECOSYSTEM
s = slide(); bg(s, WHITE)
frame(s, "02 / 24", "STRATEGIC POSITIONING")
kicker(s, "UNDERSTANDING", "01")
title(s, "We see Arada as you see Arada", size=33)
underrule(s, 2.05)
lead(s, "Not a property company with a website — a diversified lifestyle & real estate "
        "ecosystem spanning developments, destinations and verticals across four markets.",
     y=2.2, w=CW-0.3)
# constellation
cx, cy, R = 6.95, 4.95, 1.78
# dashed ring
ring = rect(s, cx - R, cy - R, 2*R, 2*R, fill=None, line=LINE, line_w=1.0, shape=MSO_SHAPE.OVAL)
ring.line.dash_style = None
# geo label
txt(s, cx - 3, cy - R - 0.5, 6, 0.3,
    ("UAE · KSA · LONDON · AUSTRALIA", MONO, 9.5, MUTED, False, False, 2.4),
    align=PP_ALIGN.CENTER)
verticals = ["Real Estate\nDevelopment", "Hospitality &\nEntertainment", "Lifestyle\nDestinations",
             "Wellness &\nFitness", "Asset\nManagement", "Construction &\nIndustrial",
             "Customer Care\n& Services", "Foundation &\nESG"]
nodew, nodeh = 1.85, 0.62
for i, v in enumerate(verticals):
    ang = -90 + i * (360/len(verticals))
    rad = math.radians(ang)
    nx = cx + R * math.cos(rad) - nodew/2
    ny = cy + R * math.sin(rad) - nodeh/2
    rect(s, nx, ny, nodew, nodeh, fill=WHITE, line=LINE, line_w=1.0)
    txt(s, nx, ny, nodew, nodeh, (v, BODY, 9.5, INK, False, False, 0),
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
# core
core_d = 1.65
rect(s, cx - core_d/2, cy - core_d/2, core_d, core_d, fill=WHITE, line=INK, line_w=2.0, shape=MSO_SHAPE.OVAL)
txt(s, cx - core_d/2, cy - 0.34, core_d, 0.5, ("ARADA", DISPLAY, 24, INK, True, False, 0),
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
txt(s, cx - core_d/2, cy + 0.06, core_d, 0.3, ("THE ECOSYSTEM", MONO, 8, GOLD, False, False, 2.0),
    align=PP_ALIGN.CENTER)

# ================================================================== SLIDE 3 · COMPLEXITY
s = slide(); bg(s, PAPER)
watermark(s, "01", color=RGBColor(0xEE,0xEB,0xE3), size=200, x=10.0, y=0.55)
frame(s, "03 / 24", "STRATEGIC POSITIONING")
kicker(s, "UNDERSTANDING", "02")
title(s, "Scale has outpaced the current site", size=33)
underrule(s, 2.05)
lead(s, "The ambition is real — but complexity hides it. The challenge is to turn breadth into clarity.",
     y=2.2)
stats = [("9", "VERTICALS", "Distinct business areas to structure."),
         ("9", "AUDIENCES", "Each with a different intent & journey."),
         ("2+", "LANGUAGES", "English & Arabic at launch, full RTL parity."),
         ("4", "MARKETS", "UAE · KSA · London · Australia, & growing.")]
gx, gw, gap = CL, (CW - 3*0.0)/4, 0
cw_each = CW/4
for i,(big,lab,desc) in enumerate(stats):
    x = CL + i*cw_each
    if i>0: line(s, x, 3.1, 0, 1.9, color=LINE, weight=1.0)
    txt(s, x+0.1, 3.0, cw_each-0.3, 1.0, (big, DISPLAY, 64, INK, True, False, 0))
    txt(s, x+0.12, 4.15, cw_each-0.3, 0.3, (lab, MONO, 10, GOLD, False, False, 2.0))
    txt(s, x+0.12, 4.5, cw_each-0.4, 0.8, (desc, BODY, 10.5, INK2, False, False, 0), line_spacing=1.2)
line(s, CL, 5.7, CW, 0, color=LINE, weight=1.0)
txt(s, CL, 5.85, CW, 0.4,
    ("THE METHOD IN ONE LINE  →  COMPLEXITY, MADE SIMPLE.", MONO, 12, GOLD, True, False, 2.4))

# ================================================================== SLIDE 4 · AUDIENCES
s = slide(); bg(s, WHITE)
frame(s, "04 / 24", "STRATEGIC POSITIONING")
kicker(s, "UNDERSTANDING", "03")
title(s, "Nine audiences, nine intentions", size=33)
underrule(s, 2.05)
lead(s, "One platform serves all — without diluting any. Best-in-class is the shortest path from intent to action.",
     y=2.18)
aud = [("Buy","Prospective home buyers","Find, compare & register interest."),
       ("Invest","Investors","Track record, returns & confidence."),
       ("Buy · Global","International buyers","Remote discovery & trust signals."),
       ("Invest · Private","Ultra high net worth","Flagship projects, discreet contact."),
       ("Partner","Brokers & agents","Inventory, collateral & registration."),
       ("Partner","Partners & suppliers","Clear routes to engage with Arada."),
       ("Inform","Media","Newsroom, press kits & assets."),
       ("Join","Prospective employees","Culture, EVP & a smooth apply path."),
       ("Inform","Corporate stakeholders","Governance, ESG & the full story.")]
cols, gap = 3, 0.22
cwd = (CW - (cols-1)*gap)/cols
chd, vgap = 1.18, 0.18
y0 = 2.95
for i,(tag,t,b) in enumerate(aud):
    r, c = divmod(i, cols)
    x = CL + c*(cwd+gap); y = y0 + r*(chd+vgap)
    card(s, x, y, cwd, chd, t, b, tag=tag, title_sz=13, body_sz=9.5)

# ================================================================== SLIDE 5 · THESIS
s = slide(); bg(s, WHITE)
frame(s, "05 / 24", "STRATEGIC POSITIONING")
kicker(s, "OUR THESIS", "04")
title(s, "This is a transformation, not a redesign", size=33)
underrule(s, 2.05)
lead(s, "Five pillars carry the programme — from strategy through to measurable growth.", y=2.18)
pillars = [("01","Brand-grade experience","A best-in-class platform reflecting Arada's scale."),
           ("02","Audience journeys","Intent-first paths for nine audiences."),
           ("03","Future-proof WordPress","Enterprise architecture, optimised & scalable."),
           ("04","Marketing-led governance","Content managed with minimal dev dependency."),
           ("05","Growth & measurement","SEO, performance & conversion engineered in.")]
cols=5; gap=0.2; cwd=(CW-(cols-1)*gap)/cols
for i,(idx,t,b) in enumerate(pillars):
    x = CL + i*(cwd+gap)
    card(s, x, 3.0, cwd, 2.2, t, b, idx=idx, fill=PAPER, title_sz=14, body_sz=9.5)
txt(s, CL, 5.55, CW, 0.6,
    ("“Strategy, experience, platform, governance and growth — delivered as one programme.”",
     DISPLAY, 18, INK, False, True, 0))

# ================================================================== SLIDE 6 · IA LENSES
s = slide(); bg(s, WHITE)
frame(s, "06 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "05")
title(s, "Audience-led, intent-first architecture", size=32)
underrule(s, 2.05)
lead(s, "We organise around audience intent and the Arada ecosystem — never the org chart. "
        "Three lenses unify every journey.", y=2.2, w=CW-0.3)
lenses=[("Lens 01","Discover the brand","Who Arada is — ecosystem, vision, track record, ESG and people."),
        ("Lens 02","Explore developments & destinations","Immersive, repeatable templates that scale across projects."),
        ("Lens 03","Engage & enquire","Every path resolves to a measurable action, wired to Salesforce.")]
cols=3; gap=0.25; cwd=(CW-(cols-1)*gap)/cols
for i,(idx,t,b) in enumerate(lenses):
    x=CL+i*(cwd+gap)
    card(s, x, 3.1, cwd, 2.3, t, b, idx=idx, title_sz=18, body_sz=11.5)
txt(s, CL, 5.7, CW, 0.4,
    ("DISCOVER → EXPLORE → ENGAGE   ·   ONE COHERENT EXPERIENCE LAYER", MONO, 11, MUTED, False, False, 2.2))

# ================================================================== SLIDE 7 · SITEMAP
s = slide(); bg(s, WHITE)
frame(s, "07 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "06")
title(s, "A scalable hub-and-spoke sitemap", size=32)
underrule(s, 2.05)
lead(s, "New verticals, developments and markets slot in without restructuring — built from repeatable templates.",
     y=2.18)
# root
rw=2.4
rect(s, SW/2 - rw/2, 2.95, rw, 0.55, fill=WHITE, line=INK, line_w=2.0)
txt(s, SW/2 - rw/2, 2.95, rw, 0.55, ("Arada.com", DISPLAY, 17, INK, True, False, 0),
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
line(s, SW/2, 3.5, 0, 0.28, color=LINE, weight=1.0)
row1=[("Developments","Listing → Detail"),("Destinations & Lifestyle","Listing → Detail"),
      ("About Arada","The ecosystem"),("Investors & Corporate","Track record")]
row2=[("Newsroom","Editorial · assets"),("Careers","EVP · apply"),
      ("Foundation & ESG","Impact · ESG"),("Enquire / Contact","Lead → Salesforce")]
def tree_row(items, y, accent_last=False):
    n=len(items); gap=0.22; w=(CW-(n-1)*gap)/n
    for i,(t,sub) in enumerate(items):
        x=CL+i*(w+gap)
        acc = accent_last and i==n-1
        rect(s, x, y, w, 0.92, fill=GOLDT if acc else WHITE, line=GOLD if acc else LINE2, line_w=1.0)
        txt(s, x+0.12, y+0.16, w-0.24, 0.4, (t, BODY, 12, INK, True, False, 0),
            align=PP_ALIGN.CENTER, line_spacing=0.95)
        txt(s, x+0.1, y+0.58, w-0.2, 0.3, (sub, MONO, 8, MUTED, False, False, 0.8),
            align=PP_ALIGN.CENTER)
tree_row(row1, 3.85)
tree_row(row2, 4.95, accent_last=True)
txt(s, CL, 6.05, CW, 0.4,
    ("GOLD = REPEATABLE TEMPLATE  ·  SCALE WITHOUT DEVELOPERS", MONO, 10.5, GOLD, True, False, 2.0))

# ================================================================== SLIDE 8 · NAV
s = slide(); bg(s, WHITE)
frame(s, "08 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "07")
title(s, "Navigation: progressive disclosure", size=32)
underrule(s, 2.05)
lead(s, "Surface the right depth at the right moment — so users never feel the org-chart complexity beneath.",
     y=2.2)
left=["Consistent placement across every page type; current location always clear.",
      "Ecosystem mega-menu — organised by verticals & destinations, not a flat list.",
      "Audience-aware entry points guide buyers, investors, brokers and talent."]
right=["Breadcrumbs for deep hierarchies; predictable back behaviour, state preserved.",
       "Persistent enquiry CTA — unobtrusive, always within reach.",
       "Mobile keeps key actions reachable; no mixing of nav patterns."]
def blist(items, x, y, w):
    yy=y
    for it in items:
        rect(s, x, yy+0.07, 0.13, 0.13, fill=None, line=GOLD, line_w=1.5)
        txt(s, x+0.32, yy-0.02, w-0.32, 0.7, (it, BODY, 13, INK2, False, False, 0), line_spacing=1.2)
        yy+=0.92
blist(left, CL, 3.1, CW/2-0.4)
blist(right, CL+CW/2+0.2, 3.1, CW/2-0.4)

# ================================================================== SLIDE 9 · CONTENT MODEL
s = slide(); bg(s, WHITE)
frame(s, "09 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "08")
title(s, "Content modelled as reusable objects", size=31)
underrule(s, 2.05)
lead(s, "Model once, publish everywhere — in two languages. One Development object powers its listing, "
        "detail, map and related blocks.", y=2.18, w=CW-0.3)
objs=[("Object","Development","Status, location, units, gallery, masterplan."),
      ("Object","Destination","Story, amenities, media, nearby developments."),
      ("Object","Unit / Residence","Type, price band, floorplan, availability."),
      ("Object","Article / News","Editorial, categories, assets, SEO fields."),
      ("Object","Leadership","Profiles, roles, governance relationships."),
      ("Object","Vacancy","Department, location, requirements, apply."),
      ("Object","Investor Update","Reports, milestones, performance data."),
      ("Principle","EN / AR parity","Enforced at the model level — never an afterthought.")]
cols=4; gap=0.2; cwd=(CW-(cols-1)*gap)/cols; chd=1.32
for i,(tag,t,b) in enumerate(objs):
    r,c=divmod(i,cols); x=CL+c*(cwd+gap); y=2.95+r*(chd+0.2)
    card(s, x, y, cwd, chd, t, b, tag=tag, accent=(i==len(objs)-1), title_sz=14, body_sz=9.5)

# ================================================================== SLIDE 10 · JOURNEYS
s = slide(); bg(s, WHITE)
frame(s, "10 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "09")
title(s, "Journeys from intent to action", size=32)
underrule(s, 2.05)
lead(s, "Every journey ends in a measurable action wired to Salesforce.", y=2.18)
journeys=[("Home buyer","Buy",["Home","Developments","Filter","Detail"],"Register interest → Lead"),
          ("UHNW investor","Invest · Private",["Investors hub","Track record","Flagship project"],"Private / RM enquiry"),
          ("Broker / agent","Partner",["Brokers entry","Inventory & collateral"],"Register (portal roadmap)")]
y0=3.05
for (who,intent,steps,end) in journeys:
    txt(s, CL, y0, 1.85, 0.7, [
        (who, DISPLAY, 15, INK, True, False, 0),
        (intent.upper(), MONO, 8, GOLD, False, False, 1.6)], line_spacing=1.05)
    x = CL+2.0
    sx = x
    stepw=1.3; sgap=0.36
    for st in steps:
        rect(s, sx, y0+0.02, stepw, 0.52, fill=WHITE, line=LINE, line_w=1.0)
        txt(s, sx, y0+0.02, stepw, 0.52, (st, BODY, 9.5, INK2, False, False, 0),
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        line(s, sx+stepw, y0+0.28, sgap-0.14, 0, color=LINE, weight=1.2)
        chevron(s, sx+stepw+sgap-0.16, y0+0.21, sz=0.13)
        sx += stepw+sgap
    # end pill (gold)
    endw=2.6
    rect(s, sx, y0+0.02, endw, 0.52, fill=GOLD, line=GOLD, line_w=1.0)
    txt(s, sx, y0+0.02, endw, 0.52, (end, BODY, 10.5, WHITE, True, False, 0),
        align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    y0 += 1.12

# ================================================================== SLIDE 11 · ARABIC / RTL
s = slide(); bg(s, WHITE)
frame(s, "11 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "10")
title(s, "Arabic is a first-class experience", size=32)
underrule(s, 2.05)
lead(s, "Not a translation layer — full RTL mirroring with content & functionality parity, mobile-first throughout.",
     y=2.18)
# two mirrored mock panes
pw, ph, py = (CW-0)/2, 2.7, 2.95
# EN pane
rect(s, CL, py, pw, ph, fill=WHITE, line=LINE, line_w=1.2)
txt(s, CL+0.25, py+0.12, pw-0.5, 0.25, ("ENGLISH · LTR", MONO, 9, MUTED, False, False, 1.8))
line(s, CL, py+0.5, pw, 0, color=LINE2, weight=1.0)
txt(s, CL+0.25, py+0.62, 2, 0.3, ("ARADA", DISPLAY, 14, INK, True, False, 0))
txt(s, CL+pw-3.4, py+0.66, 3.2, 0.3, ("Developments   Destinations   Investors", BODY, 8.5, MUTED, False, False, 0),
    align=PP_ALIGN.RIGHT)
txt(s, CL+0.25, py+1.25, pw-0.5, 0.5, ("A new way to live", DISPLAY, 20, INK, True, False, 0))
rect(s, CL+0.25, py+1.95, pw*0.7, 0.1, fill=PAPER)
rect(s, CL+0.25, py+2.15, pw*0.55, 0.1, fill=PAPER)
rect(s, CL+0.25, py+2.35, 1.5, 0.3, fill=GOLD)
txt(s, CL+0.25, py+2.35, 1.5, 0.3, ("Register interest", BODY, 8, WHITE, True, False, 0),
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
# AR pane (mirrored)
ax = CL+pw
rect(s, ax, py, pw, ph, fill=PAPER, line=LINE, line_w=1.2)
txt(s, ax+0.25, py+0.12, pw-0.5, 0.25, ("عربي · RTL", MONO, 9, MUTED, False, False, 1.8),
    align=PP_ALIGN.RIGHT)
line(s, ax, py+0.5, pw, 0, color=LINE2, weight=1.0)
txt(s, ax+pw-2.0, py+0.62, 1.75, 0.3, ("أرادَه", DISPLAY, 14, INK, True, False, 0),
    align=PP_ALIGN.RIGHT)
txt(s, ax+0.25, py+0.66, 3.2, 0.3, ("المستثمرون   الوجهات   المشاريع", BODY, 8.5, MUTED, False, False, 0))
txt(s, ax+0.25, py+1.25, pw-0.5, 0.5, ("طريقة جديدة للحياة", DISPLAY, 20, INK, True, False, 0),
    align=PP_ALIGN.RIGHT)
rect(s, ax+pw-0.25-pw*0.7, py+1.95, pw*0.7, 0.1, fill=RGBColor(0xEC,0xE8,0xE0))
rect(s, ax+pw-0.25-pw*0.55, py+2.15, pw*0.55, 0.1, fill=RGBColor(0xEC,0xE8,0xE0))
rect(s, ax+pw-0.25-1.5, py+2.35, 1.5, 0.3, fill=GOLD)
txt(s, ax+pw-0.25-1.5, py+2.35, 1.5, 0.3, ("سجّل اهتمامك", BODY, 8, WHITE, True, False, 0),
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
txt(s, CL, 5.95, CW, 0.4,
    ("MIRRORED LAYOUT · NAVIGATION · ICONOGRAPHY · NUMBER & DATE FORMATS · FUTURE-LANGUAGE READY",
     MONO, 9.5, GOLD, False, False, 1.8))

# ================================================================== SLIDE 12 · ACCESSIBILITY
s = slide(); bg(s, WHITE)
frame(s, "12 / 24", "UX & INFORMATION ARCHITECTURE")
kicker(s, "UX · IA", "11")
title(s, "Accessible & usable by design", size=32)
underrule(s, 2.05)
lead(s, "Target WCAG 2.1 AA (standard to confirm) — applied equally across English and Arabic.", y=2.18)
acc=[("Perceivable","Contrast ≥ 4.5:1, descriptive alt text, colour never the sole signal."),
     ("Operable","Full keyboard navigation, visible focus, reduced-motion support."),
     ("Understandable","Semantic heading hierarchy, clear labels, predictable patterns."),
     ("Robust","Valid semantic markup; screen-reader parity in EN & AR."),
     ("Touch-ready","≥ 44px targets, comfortable spacing, mobile-first ergonomics."),
     ("AA Conformance","Tested and documented as part of QA — not assumed.")]
cols=3; gap=0.22; cwd=(CW-(cols-1)*gap)/cols; chd=1.45
for i,(t,b) in enumerate(acc):
    r,c=divmod(i,cols); x=CL+c*(cwd+gap); y=2.95+r*(chd+0.22)
    card(s, x, y, cwd, chd, t, b, accent=(i==len(acc)-1), title_sz=16, body_sz=10.5)

# ================================================================== SLIDE 13 · EXPERIENCE DIRECTION
s = slide(); bg(s, WHITE)
frame(s, "13 / 24", "CREATIVE & EXPERIENCE DIRECTION")
kicker(s, "CREATIVE", "12")
title(s, "Premium but clean — design gets out of the way", size=29)
underrule(s, 2.05)
lead(s, "Architecture and lifestyle do the talking. One design system, expressed in the right voice for each audience.",
     y=2.18, w=CW-0.3)
cols=3; gap=0.25; cwd=(CW-(cols-1)*gap)/cols; cy=3.0; chd=2.5
swatch=[DARK, PAPER, WHITE]
cap=[("Immersive developments","Cinematic media, galleries, masterplans, related discovery."),
     ("Editorial storytelling","A genuine newsroom driving organic visibility & non-branded traffic."),
     ("Investor clarity","Calm, structured, credible — conversion-led enquiry throughout.")]
for i,(t,b) in enumerate(cap):
    x=CL+i*(cwd+gap)
    rect(s, x, cy, cwd, chd, fill=WHITE, line=LINE2, line_w=1.0)
    rect(s, x, cy, cwd, 1.15, fill=swatch[i], line=LINE2 if i>0 else swatch[i], line_w=1.0)
    if i==1:
        txt(s, x, cy, cwd, 1.15, ("Newsroom", DISPLAY, 20, INK, False, True, 0),
            align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    if i==2:
        rect(s, x+cwd/2-0.6, cy+0.35, 0.45, 0.45, fill=None, line=GOLD, line_w=1.5)
        rect(s, x+cwd/2+0.1, cy+0.35, 0.45, 0.45, fill=GOLDT, line=GOLD, line_w=1.0)
    txt(s, x+0.22, cy+1.32, cwd-0.44, 0.4, (t, DISPLAY, 15, INK, True, False, 0))
    txt(s, x+0.22, cy+1.78, cwd-0.44, 0.7, (b, BODY, 10.5, INK2, False, False, 0), line_spacing=1.18)

# ================================================================== SLIDE 14 · DESIGN SYSTEM
s = slide(); bg(s, WHITE)
frame(s, "14 / 24", "CREATIVE & EXPERIENCE DIRECTION")
kicker(s, "CREATIVE", "13")
title(s, "Components, not pages", size=33)
underrule(s, 2.05)
lead(s, "Marketing assembles new pages from a governed kit — EN/AR-aware and accessible by default.", y=2.18)
steps=[("STEP 01","Atomic components","Hero · gallery · stat · CTA · listing · map · quote · timeline", WHITE, LINE2),
       ("STEP 02","Templates","Development · Destination · Newsroom · Investor · Careers", WHITE, LINE2),
       ("STEP 03","Pages","Assembled by marketing — no developer dependency.", GOLDT, GOLD)]
bw=3.5; gap=0.85; total=3*bw+2*gap; x0=(SW-total)/2; y=3.4; bh=1.9
for i,(st,t,b,fill,ln) in enumerate(steps):
    x=x0+i*(bw+gap)
    rect(s, x, y, bw, bh, fill=fill, line=ln, line_w=1.2)
    txt(s, x, y+0.25, bw, 0.3, (st, MONO, 9.5, GOLD, False, False, 1.8), align=PP_ALIGN.CENTER)
    txt(s, x, y+0.62, bw, 0.45, (t, DISPLAY, 19, INK, True, False, 0), align=PP_ALIGN.CENTER)
    txt(s, x+0.3, y+1.15, bw-0.6, 0.7, (b, BODY, 10, INK2, False, False, 0),
        align=PP_ALIGN.CENTER, line_spacing=1.15)
    if i<2:
        chevron(s, x+bw+gap/2-0.13, y+bh/2-0.13, sz=0.26)

# ================================================================== SLIDE 15 · WP ARCHITECTURE
s = slide(); bg(s, WHITE)
frame(s, "15 / 24", "TECHNICAL APPROACH")
kicker(s, "TECHNICAL", "14")
title(s, "Enterprise WordPress, engineered to scale", size=30)
underrule(s, 2.05)
lead(s, "WordPress stays — the strategic CMS — and we make it behave like an enterprise platform.", y=2.15)
layers=[("L1","Content layer","Structured content models, governed blocks, EN/AR parity.", False),
        ("L2","WordPress core / CMS","Custom theme + component system, roles & workflows, hardened.", True),
        ("L3","API layer","API-first, headless-ready where it adds value.", False),
        ("L4","Presentation","Mobile-first, accessible, performant templates & design system.", False),
        ("L5","Integrations","Salesforce, analytics & future services — no re-platforming.", False)]
y=2.85; lh=0.74; gap=0.12
for (no,t,d,core) in layers:
    rect(s, CL, y, CW, lh, fill=(INK if core else WHITE), line=(INK if core else LINE), line_w=1.2)
    tc = WHITE if core else INK; dc = RGBColor(0xCF,0xCB,0xC3) if core else INK2
    txt(s, CL+0.3, y, 0.7, lh, (no, MONO, 12, GOLD, True, False, 0), anchor=MSO_ANCHOR.MIDDLE)
    txt(s, CL+1.1, y, 3.5, lh, (t, DISPLAY, 16, tc, True, False, 0), anchor=MSO_ANCHOR.MIDDLE)
    txt(s, CL+4.7, y, CW-5.0, lh, (d, BODY, 11.5, dc, False, False, 0), anchor=MSO_ANCHOR.MIDDLE)
    y += lh+gap

# ================================================================== SLIDE 16 · GOVERNANCE
s = slide(); bg(s, WHITE)
frame(s, "16 / 24", "TECHNICAL APPROACH")
kicker(s, "TECHNICAL", "15")
title(s, "Marketing-led publishing, with control", size=31)
underrule(s, 2.05)
lead(s, "Role-based access, structured approvals, version control and audit trails — minimal developer dependency.",
     y=2.18)
flow=[("01","Draft","Authors build pages from the component kit.", False),
      ("02","Review","Editorial & brand review with inline comments.", False),
      ("03","EN / AR parity gate","Both languages verified before approval.", True),
      ("04","Approve & publish","Staging → production, fully audit-logged.", False)]
n=len(flow); gap=0.55; bw=(CW-(n-1)*gap)/n; y=3.2; bh=1.85
for i,(no,t,d,gate) in enumerate(flow):
    x=CL+i*(bw+gap)
    rect(s, x, y, bw, bh, fill=(GOLDT if gate else WHITE), line=(GOLD if gate else LINE), line_w=1.2)
    txt(s, x+0.22, y+0.22, bw-0.4, 0.3, (no, MONO, 10, GOLD, False, False, 1.4))
    txt(s, x+0.22, y+0.6, bw-0.4, 0.6, (t, DISPLAY, 15, INK, True, False, 0), line_spacing=1.0)
    txt(s, x+0.22, y+1.2, bw-0.4, 0.6, (d, BODY, 10, INK2, False, False, 0), line_spacing=1.15)
    if i<n-1: chevron(s, x+bw+gap/2-0.1, y+bh/2-0.1, sz=0.2)
txt(s, CL, 5.5, CW, 0.4,
    ("VERSION CONTROL · AUDIT TRAILS · SEPARATE STAGING & PRODUCTION ENVIRONMENTS",
     MONO, 10.5, MUTED, False, False, 1.8))

# ================================================================== SLIDE 17 · INTEGRATIONS
s = slide(); bg(s, WHITE)
frame(s, "17 / 24", "TECHNICAL APPROACH")
kicker(s, "TECHNICAL", "16")
title(s, "API-first & Salesforce-ready from day one", size=29)
underrule(s, 2.05)
lead(s, "Lead flows to Salesforce at launch; an extensible foundation for the wider enterprise stack.", y=2.15)
hcx, hcy = SW/2, 4.55
# spokes
spokes=[("Salesforce","Lead capture · CRM (roadmap)", -0.62, 0.62),
        ("Analytics","GA4 · reporting", 0.62, 0.62),
        ("Marketing automation","Future CRM journeys", -0.95, -0.05),
        ("Future services","DAM · search · personalisation", 0.95, -0.05),
        ("Consent & privacy","Cookie consent · governance", 0.0, -0.95)]
sw_, sh_ = 2.4, 0.74
for (t,d,dx,dy) in spokes:
    sx = hcx + dx*3.4 - sw_/2
    sy = hcy - dy*1.55 - sh_/2
    line(s, hcx, hcy, (sx+sw_/2)-hcx, (sy+sh_/2)-hcy, color=LINE, weight=1.0)
for (t,d,dx,dy) in spokes:
    sx = hcx + dx*3.4 - sw_/2
    sy = hcy - dy*1.55 - sh_/2
    rect(s, sx, sy, sw_, sh_, fill=WHITE, line=LINE, line_w=1.0)
    txt(s, sx, sy+0.1, sw_, 0.3, (t, BODY, 11, INK, True, False, 0), align=PP_ALIGN.CENTER)
    txt(s, sx, sy+0.4, sw_, 0.3, (d, MONO, 7.5, MUTED, False, False, 0.6), align=PP_ALIGN.CENTER)
# core
cw_, ch_ = 2.3, 1.0
rect(s, hcx-cw_/2, hcy-ch_/2, cw_, ch_, fill=WHITE, line=INK, line_w=2.0)
txt(s, hcx-cw_/2, hcy-0.32, cw_, 0.4, ("WordPress", DISPLAY, 17, INK, True, False, 0),
    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
txt(s, hcx-cw_/2, hcy+0.08, cw_, 0.3, ("API LAYER", MONO, 8.5, GOLD, False, False, 2.0), align=PP_ALIGN.CENTER)
txt(s, CL, 6.15, CW, 0.3,
    ("EXACT SALESFORCE PRODUCTS & LAUNCH INTEGRATIONS TO BE CONFIRMED IN CHEMISTRY SESSION",
     MONO, 9, MUTED, False, False, 1.6), align=PP_ALIGN.CENTER)

# ================================================================== SLIDE 18 · PERF/SEO/SEC/OPS
s = slide(); bg(s, WHITE)
frame(s, "18 / 24", "TECHNICAL APPROACH")
kicker(s, "TECHNICAL", "17")
title(s, "Fast, findable, secure, well-operated", size=31)
underrule(s, 2.05)
quad=[("Performance","Core Web Vitals","Media optimisation, CDN, lazy loading, reserved layout.","Target → CWV “Good”"),
      ("Discovery","SEO foundation","Clean semantics, schema, hreflang EN/AR, sitemaps.","Goal → Non-branded organic growth"),
      ("Trust","Security hardening","Least-privilege roles, secure integrations, consent.","Outcome → Stable & secure"),
      ("Operations","Hosting & analytics","Staging/production, dashboards mapped to metrics.","Measure → Engagement · leads")]
gw=(CW-0.0)/2; gh=1.62; y0=2.75
for i,(qn_,t,b,tg) in enumerate(quad):
    r,c=divmod(i,2); x=CL+c*gw; y=y0+r*(gh+0.0)
    rect(s, x, y, gw, gh, fill=WHITE, line=LINE, line_w=1.0)
    txt(s, x+0.28, y+0.2, gw-0.5, 0.3, (qn_.upper(), MONO, 9.5, GOLD, False, False, 1.8))
    txt(s, x+0.28, y+0.5, gw-0.5, 0.4, (t, DISPLAY, 17, INK, True, False, 0))
    txt(s, x+0.28, y+0.95, gw-0.6, 0.4, (b, BODY, 10.5, INK2, False, False, 0), line_spacing=1.12)
    txt(s, x+0.28, y+gh-0.32, gw-0.5, 0.3, (tg, MONO, 9.5, INK, True, False, 0.4))

# ================================================================== SLIDE 19 · ROADMAP
s = slide(); bg(s, WHITE)
frame(s, "19 / 24", "FUTURE-STATE ROADMAP")
kicker(s, "ROADMAP", "18")
title(s, "Ambitious vision, honest sequencing", size=31)
underrule(s, 2.05)
lead(s, "We launch the right MVP foundation for Q4 2026 — then sequence ambition. Not every feature ships at launch.",
     y=2.15)
cols=[("Launch","NOW · Q4 2026", GOLDT, GOLD,
       ["Core rebuild on enterprise WordPress","English + Arabic, full RTL & parity",
        "IA / UX / UI + modular design system","CMS governance · key templates",
        "Lead journeys · Salesforce readiness","SEO · performance · accessibility","Launch + hypercare"],
       "◆ COMMITTED LAUNCH SCOPE"),
      ("Next","POST-LAUNCH", WHITE, LINE,
       ["AI-powered search","Personalisation & geo-targeting","Dynamic content & CTAs",
        "Broker / partner portal readiness","CRO & experimentation"], "SEQUENCED"),
      ("Later","MATURE STATE", WHITE, LINE,
       ["Customer account areas","Secure document access","Predictive personalisation",
        "Conversational assistants & AI content","Loyalty & engagement services"], "ARCHITECTED FOR")]
widths=[CW*0.38, CW*0.31, CW*0.31]; x=CL; y=2.85; h=3.55
for i,(t,when,fill,ln,items,foot) in enumerate(cols):
    w=widths[i]
    rect(s, x, y, w, h, fill=fill, line=ln, line_w=1.2)
    txt(s, x+0.25, y+0.22, w-1.4, 0.5, (t, DISPLAY, 21, INK, True, False, 0))
    txt(s, x+w-1.7, y+0.3, 1.5, 0.3, (when, MONO, 8, GOLD, False, False, 1.2), align=PP_ALIGN.RIGHT)
    yy=y+0.85
    for it in items:
        rect(s, x+0.25, yy+0.05, 0.1, 0.1, fill=(GOLD if i==0 else None), line=GOLD, line_w=1.3)
        txt(s, x+0.5, yy-0.04, w-0.7, 0.4, (it, BODY, 10, INK2, False, False, 0), line_spacing=1.05)
        yy+=0.36
    line(s, x+0.25, y+h-0.45, w-0.5, 0, color=(GOLD if i==0 else LINE), weight=1.0)
    txt(s, x+0.25, y+h-0.35, w-0.5, 0.3, (foot, MONO, 8.5, (INK if i==0 else MUTED), True, False, 1.2))
    x+=w

# ================================================================== SLIDE 20 · DELIVERY
s = slide(); bg(s, WHITE)
frame(s, "20 / 24", "DELIVERY APPROACH")
kicker(s, "DELIVERY", "19")
title(s, "A phased programme, Aug → Q4 2026", size=31)
underrule(s, 2.05)
lead(s, "Clear gates, parallel workstreams — design & architecture run concurrently; migration begins during build.",
     y=2.12)
phases=[("01","Discovery & current-state audit","Content, technical, SEO, analytics & integration baseline.",0.0,0.16),
        ("02","Strategy & IA","Audience strategy, sitemap, content model, governance.",0.10,0.18),
        ("03","UX / UI design","Wireframes → design system → key templates (EN + AR).",0.22,0.24),
        ("04","Architecture & WordPress build","Theme, components, templates, workflows & permissions.",0.38,0.34),
        ("05","Integrations & content migration","Salesforce + analytics; structured migration.",0.58,0.24),
        ("06","QA · accessibility · performance · security","Cross-device & EN/AR parity testing.",0.74,0.16),
        ("07","Launch · hypercare · optimisation","Go-live, stabilisation, measurement-led iteration.",0.88,0.12)]
y=2.85; rh=0.52
for (no,t,d,off,wd) in phases:
    txt(s, CL, y, 0.5, rh, (no, MONO, 11, GOLD, True, False, 0), anchor=MSO_ANCHOR.MIDDLE)
    txt(s, CL+0.55, y, 4.1, rh, (t, DISPLAY, 14, INK, True, False, 0), anchor=MSO_ANCHOR.MIDDLE)
    txt(s, CL+4.8, y, 4.4, rh, (d, BODY, 10, INK2, False, False, 0), anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    # progress bar
    bx=CL+CW-2.4; bw=2.4
    rect(s, bx, y+rh/2-0.05, bw, 0.1, fill=PAPER)
    rect(s, bx+off*bw, y+rh/2-0.05, max(wd*bw,0.1), 0.1, fill=(INK if no=="07" else GOLD))
    line(s, CL, y+rh, CW, 0, color=LINE2, weight=0.75)
    y+=rh+0.06

# ================================================================== SLIDE 21 · TEAM
s = slide(); bg(s, WHITE)
frame(s, "21 / 24", "TEAM & DELIVERY")
kicker(s, "TEAM", "20")
title(s, "Senior-led, integrated, embedded", size=32)
underrule(s, 2.05)
lead(s, "One accountable pod — strategy, experience design and engineering working as a single team alongside Arada.",
     y=2.18)
team=[("Lead","Strategy & account lead","Owns the business outcome & the client relationship."),
      ("Experience","IA / UX & design","Architecture, journeys, design system, EN/AR."),
      ("Engineering","WordPress tech lead + engineers","Architecture, build, integrations, performance."),
      ("Quality","QA / accessibility + PM","Testing, governance cadence, delivery assurance.")]
cols=4; gap=0.22; cwd=(CW-(cols-1)*gap)/cols
for i,(tag,t,b) in enumerate(team):
    x=CL+i*(cwd+gap)
    card(s, x, 3.0, cwd, 2.1, t, b, tag=tag, title_sz=14, body_sz=10)
txt(s, CL, 5.5, CW, 0.4,
    ("CLEAR RACI · REGULAR GOVERNANCE CADENCE · KNOWLEDGE TRANSFER & FULL HANDOVER",
     MONO, 10.5, MUTED, False, False, 1.8))

# ================================================================== SLIDE 22 · DIFFERENTIATION
s = slide(); bg(s, WHITE)
frame(s, "22 / 24", "DIFFERENTIATION")
kicker(s, "WHY US", "21")
title(s, "A rare combination", size=33)
underrule(s, 2.05)
diff=[("01","Senior-led strategy","Strategists in the room — not just builders."),
      ("02","Ecosystem experience","Real estate & multi-vertical corporate fluency."),
      ("03","Design + delivery","One partner, strategy through code."),
      ("04","Enterprise WordPress","Scale, security & governance expertise."),
      ("05","Salesforce-ready","Built for CRM-driven growth from day one."),
      ("06","Arabic / RTL fluency","First-class bilingual, regional understanding."),
      ("07","Performance & SEO","Measurable growth in organic, engagement & leads."),
      ("08","Pragmatic ambition","Bold roadmap, honest launch scope.")]
cols=4; gap=0.22; cwd=(CW-(cols-1)*gap)/cols; chd=1.55
for i,(idx,t,b) in enumerate(diff):
    r,c=divmod(i,cols); x=CL+c*(cwd+gap); y=2.9+r*(chd+0.22)
    card(s, x, y, cwd, chd, t, b, idx=idx, fill=PAPER, accent=(i==len(diff)-1), title_sz=14, body_sz=9.5)

# ================================================================== SLIDE 23 · COMMERCIAL
s = slide(); bg(s, WHITE)
frame(s, "23 / 24", "COMMERCIAL FRAMING")
kicker(s, "COMMERCIAL", "22")
title(s, "Transparent & de-risked", size=33)
underrule(s, 2.05)
lead(s, "Clear one-time implementation, optional future phases, and stated run costs — detailed figures in the appendix.",
     y=2.18)
rows=[("One-time implementation","Phased by milestone, Discovery → Launch — clearly itemised.", False),
      ("Optional future phases","AI search, personalisation, portals, account areas, CRO — separately priced.", True),
      ("Hosting · licensing · subscriptions","Environments, CDN, third-party licences, monitoring — run-rate.", False),
      ("Maintenance & optimisation retainer","Support, performance/SEO optimisation, governance & roadmap.", False),
      ("Assumptions, exclusions & dependencies","Content readiness, translation ownership, licences, approvals, migration volume.", False)]
y=3.0; rh=0.74
txt(s, CL, y-0.4, 4, 0.3, ("COMPONENT", MONO, 9, MUTED, False, False, 2.0))
txt(s, CL+4.5, y-0.4, 4, 0.3, ("STRUCTURE", MONO, 9, MUTED, False, False, 2.0))
line(s, CL, y-0.08, CW, 0, color=LINE, weight=1.0)
for (lbl,desc,acc) in rows:
    txt(s, CL, y, 4.3, rh, (lbl, DISPLAY, 15, (GOLD if acc else INK), True, False, 0),
        anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    txt(s, CL+4.5, y, CW-4.5, rh, (desc, BODY, 11.5, INK2, False, False, 0),
        anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.15)
    line(s, CL, y+rh, CW, 0, color=LINE2, weight=0.75)
    y+=rh

# ================================================================== SLIDE 24 · CLOSE
s = slide(); bg(s, DARK)
watermark(s, "ARADA", color=DARK2, size=300, x=2.4, y=2.6)
frame(s, "24 / 24", "ARADA · GLOBAL WEBSITE", dark=True)
rect(s, CL, 1.55, 0.085, 0.085, fill=GOLD)
txt(s, CL+0.18, 1.46, 9, 0.3, ("THE PARTNERSHIP AHEAD", MONO, 11.5, GOLD, False, False, 3.0),
    anchor=MSO_ANCHOR.MIDDLE)
txt(s, CL, 2.5, CW-1.2, 2.0, [
    ("A future-proof digital foundation", DISPLAY, 38, WHITE, True, False, 0),
    ("for Arada's next decade — beginning with", DISPLAY, 38, WHITE, True, False, 0),
], line_spacing=1.08)
txt(s, CL, 4.0, CW-1.2, 0.8, ("chemistry, and a focused, confident launch.", DISPLAY, 38, GOLD, True, True, 0))
line(s, CL, 4.95, 1.4, 0, color=GOLD, weight=2)
nx=CL
for top,bot in [("Next","Chemistry session"),("Submission","17 July 2026"),("Launch","End Q4 2026")]:
    txt(s, nx, 5.25, 3.4, 0.6, [
        (top.upper(), MONO, 9, RGBColor(0x9A,0x95,0x8B), False, False, 2.0),
        (bot.upper(), MONO, 11, WHITE, True, False, 1.6)], line_spacing=1.25)
    nx+=3.5
txt(s, CL, 6.4, CW, 0.4,
    ("Transforming Arada.com into a scalable digital ecosystem.", DISPLAY, 17, GOLD, False, True, 0))

prs.save("arada-proposal-deck.pptx")
print("Saved arada-proposal-deck.pptx with", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
