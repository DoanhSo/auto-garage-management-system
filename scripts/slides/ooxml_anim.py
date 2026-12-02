"""Design system helpers and PowerPoint 16+ OOXML transition/animation utilities."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

from lxml import etree
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# Slide geometry (16:9 widescreen)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)
MARGIN_X = Inches(0.55)
CONTENT_W = SLIDE_W - 2 * MARGIN_X

FONT_NAME = "Segoe UI"


@dataclass(frozen=True)
class Palette:
    """Modern academic hybrid palette (TLU Navy + Ice Slate Light)."""

    NAVY: RGBColor = RGBColor(0x0B, 0x25, 0x45)
    NAVY_CARD: RGBColor = RGBColor(0x13, 0x3C, 0x6D)
    NAVY_LIGHT: RGBColor = RGBColor(0x1E, 0x4E, 0x8C)
    CYAN: RGBColor = RGBColor(0x38, 0xBD, 0xF8)
    CYAN_SOFT: RGBColor = RGBColor(0xE0, 0xF2, 0xFE)

    BG_LIGHT: RGBColor = RGBColor(0xF8, 0xFA, 0xFC)
    CARD_BG: RGBColor = RGBColor(0xFF, 0xFF, 0xFF)
    BORDER: RGBColor = RGBColor(0xE2, 0xE8, 0xF0)
    BORDER_DARK: RGBColor = RGBColor(0xCB, 0xD5, 0xE1)

    BLUE: RGBColor = RGBColor(0x0F, 0x4C, 0x81)
    BLUE_MID: RGBColor = RGBColor(0x1D, 0x6F, 0xA5)
    BLUE_SOFT: RGBColor = RGBColor(0xEB, 0xF4, 0xFF)

    GREEN: RGBColor = RGBColor(0x15, 0x80, 0x3D)
    GREEN_SOFT: RGBColor = RGBColor(0xDC, 0xFC, 0xE7)
    RED: RGBColor = RGBColor(0xB9, 0x1C, 0x1C)
    RED_SOFT: RGBColor = RGBColor(0xFE, 0xE2, 0xE2)
    AMBER: RGBColor = RGBColor(0xB4, 0x53, 0x09)
    AMBER_SOFT: RGBColor = RGBColor(0xFE, 0xF3, 0xC7)
    PURPLE: RGBColor = RGBColor(0x6D, 0x28, 0xD9)
    PURPLE_SOFT: RGBColor = RGBColor(0xED, 0xE9, 0xFE)

    WHITE: RGBColor = RGBColor(0xFF, 0xFF, 0xFF)
    SLATE_LIGHT: RGBColor = RGBColor(0xCB, 0xD5, 0xE1)
    TEXT: RGBColor = RGBColor(0x0F, 0x17, 0x2A)
    MUTED: RGBColor = RGBColor(0x47, 0x55, 0x69)
    LIGHT_MUTED: RGBColor = RGBColor(0x94, 0xA3, 0xB8)


C = Palette()

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"


def set_slide_bg(slide, color: RGBColor) -> None:
    """Set solid background color on a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_soft_shadow(shape, alpha_pct: int = 9, blur_pt: float = 8.0, dist_pt: float = 2.0) -> None:
    """Attach subtle outer shadow to a shape without breaking OOXML spPr element order."""
    spPr = shape._element.spPr
    for existing in spPr.findall(qn("a:effectLst")):
        spPr.remove(existing)

    effect_lst = etree.Element(qn("a:effectLst"))
    outer = etree.SubElement(
        effect_lst,
        qn("a:outerShdw"),
        blurRad=str(int(blur_pt * 12700)),
        dist=str(int(dist_pt * 12700)),
        dir="5400000",
        algn="tl",
        rotWithShape="0",
    )
    srgb = etree.SubElement(outer, qn("a:srgbClr"), val="0F172A")
    etree.SubElement(srgb, qn("a:alpha"), val=str(alpha_pct * 1000))

    # Insert after a:ln / fill / geom, before a:scene3d / a:sp3d / a:extLst
    insert_before_tags = {qn("a:scene3d"), qn("a:sp3d"), qn("a:extLst")}
    idx = len(spPr)
    for i, child in enumerate(spPr):
        if child.tag in insert_before_tags:
            idx = i
            break
    spPr.insert(idx, effect_lst)


def add_rect(
    slide,
    left,
    top,
    width,
    height,
    *,
    fill: RGBColor | None = C.CARD_BG,
    line: RGBColor | None = C.BORDER,
    line_pt: float = 1.0,
    rounded: bool = False,
    radius: float = 0.08,
    shadow: bool = False,
    dashed: bool = False,
):
    """Create a rectangle or rounded rectangle shape."""
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, left, top, width, height)
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = radius

    if fill is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill
    else:
        shp.fill.background()

    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
        if dashed:
            prst_dash = shp.line._get_or_add_ln().find(qn("a:prstDash"))
            if prst_dash is None:
                prst_dash = etree.SubElement(shp.line._get_or_add_ln(), qn("a:prstDash"))
            prst_dash.set("val", "dash")
    else:
        shp.line.fill.background()

    shp.text_frame.word_wrap = True
    shp.text_frame.margin_left = Inches(0.06)
    shp.text_frame.margin_right = Inches(0.06)
    shp.text_frame.margin_top = Inches(0.04)
    shp.text_frame.margin_bottom = Inches(0.04)

    if shadow:
        add_soft_shadow(shp)
    return shp


def add_circle(
    slide,
    left,
    top,
    diameter,
    *,
    fill: RGBColor = C.BLUE,
    line: RGBColor | None = None,
    line_pt: float = 1.0,
    text: str = "",
    text_color: RGBColor = C.WHITE,
    font_pt: float = 16.0,
    bold: bool = True,
):
    """Add a centered circular badge."""
    shp = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, diameter, diameter)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is not None:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()

    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    if text:
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = text
        r.font.name = FONT_NAME
        r.font.size = Pt(font_pt)
        r.font.bold = bold
        r.font.color.rgb = text_color
    return shp


def add_text_box(
    slide,
    left,
    top,
    width,
    height,
    text: str = "",
    *,
    font_pt: float = 20.0,
    color: RGBColor = C.TEXT,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.15,
    margin: float = 0.04,
):
    """Create a textbox with Segoe UI typography."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin)
    tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin * 0.6)
    tf.margin_bottom = Inches(margin * 0.6)

    if text:
        lines = text.split("\n")
        for idx, line in enumerate(lines):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = align
            p.line_spacing = line_spacing
            r = p.add_run()
            r.text = line
            r.font.name = FONT_NAME
            r.font.size = Pt(font_pt)
            r.font.bold = bold
            r.font.italic = italic
            r.font.color.rgb = color
    return tb


def append_para(
    tf,
    text: str,
    *,
    font_pt: float = 18.0,
    color: RGBColor = C.TEXT,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    space_before_pt: float = 4.0,
    space_after_pt: float = 0.0,
    line_spacing: float = 1.15,
):
    """Append a formatted paragraph to an existing TextFrame."""
    p = tf.add_paragraph()
    p.alignment = align
    p.space_before = Pt(space_before_pt)
    p.space_after = Pt(space_after_pt)
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = FONT_NAME
    r.font.size = Pt(font_pt)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return p


def set_first_para(
    tf,
    text: str,
    *,
    font_pt: float = 20.0,
    color: RGBColor = C.TEXT,
    bold: bool = False,
    italic: bool = False,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    line_spacing: float = 1.15,
):
    """Format the first paragraph of an existing TextFrame."""
    p = tf.paragraphs[0]
    p.text = ""
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = FONT_NAME
    r.font.size = Pt(font_pt)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return p


def add_pill(
    slide,
    left,
    top,
    width,
    height,
    text: str,
    *,
    fill: RGBColor = C.BLUE_SOFT,
    text_color: RGBColor = C.BLUE,
    line: RGBColor | None = None,
    font_pt: float = 12.0,
    bold: bool = True,
):
    """Add a rounded pill badge with centered label."""
    shp = add_rect(
        slide,
        left,
        top,
        width,
        height,
        fill=fill,
        line=line,
        line_pt=0.75,
        rounded=True,
        radius=0.45,
    )
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = 0
    set_first_para(tf, text, font_pt=font_pt, color=text_color, bold=bold, align=PP_ALIGN.CENTER)
    return shp


def add_card_with_accent(
    slide,
    left,
    top,
    width,
    height,
    *,
    fill: RGBColor = C.CARD_BG,
    border: RGBColor = C.BORDER,
    accent: RGBColor | None = C.BLUE,
    accent_side: str = "left",  # "left" | "top"
    accent_thickness=Inches(0.07),
    shadow: bool = True,
    radius: float = 0.06,
):
    """Add a modern card with optional top or left accent bar; returns (card_shape, [shapes])."""
    card = add_rect(
        slide,
        left,
        top,
        width,
        height,
        fill=fill,
        line=border,
        line_pt=1.0,
        rounded=True,
        radius=radius,
        shadow=shadow,
    )
    shapes = [card]
    if accent is not None:
        if accent_side == "left":
            bar = add_rect(
                slide,
                left + Inches(0.02),
                top + Inches(0.10),
                accent_thickness,
                height - Inches(0.20),
                fill=accent,
                line=None,
                rounded=True,
                radius=0.4,
            )
        else:
            bar = add_rect(
                slide,
                left + Inches(0.10),
                top + Inches(0.02),
                width - Inches(0.20),
                accent_thickness,
                fill=accent,
                line=None,
                rounded=True,
                radius=0.4,
            )
        shapes.append(bar)
    return card, shapes


def add_picture_fit(slide, img_path: str, box_left, box_top, box_w, box_h):
    """Place an image centered inside (box_left, box_top, box_w, box_h) preserving aspect ratio."""
    with Image.open(img_path) as im:
        iw, ih = im.size
    box_ratio = box_w / box_h
    img_ratio = iw / ih
    if img_ratio >= box_ratio:
        draw_w = box_w
        draw_h = int(box_w / img_ratio)
    else:
        draw_h = box_h
        draw_w = int(box_h * img_ratio)
    draw_left = box_left + (box_w - draw_w) // 2
    draw_top = box_top + (box_h - draw_h) // 2
    pic = slide.shapes.add_picture(str(img_path), draw_left, draw_top, width=draw_w, height=draw_h)
    return pic, (draw_left, draw_top, draw_w, draw_h)


def add_chrome(
    slide,
    title: str,
    *,
    active_part: str | None = None,  # "Phần 1" | "Phần 2" | "Demo" | "Phần 3" | None
    slide_num_label: str = "",
    fig_caption: str = "",
    backup_tag: str = "",
) -> None:
    """Apply consistent header bar, title, progress pills, and footer to light content slides."""
    set_slide_bg(slide, C.BG_LIGHT)

    # Top thin TLU accent stripe
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), fill=C.BLUE, line=None)

    # Optional backup badge above or next to title
    title_top = Inches(0.24)
    title_w = Inches(8.1)
    if backup_tag:
        add_pill(
            slide,
            MARGIN_X,
            Inches(0.20),
            Inches(1.55),
            Inches(0.28),
            backup_tag,
            fill=C.AMBER_SOFT,
            text_color=C.AMBER,
            line=RGBColor(0xF5, 0x9E, 0x0B),
            font_pt=11.0,
        )
        add_text_box(
            slide,
            MARGIN_X + Inches(1.68),
            Inches(0.14),
            Inches(10.5),
            Inches(0.55),
            title,
            font_pt=28.0,
            color=C.TEXT,
            bold=True,
            valign=MSO_ANCHOR.MIDDLE,
            margin=0.0,
        )
    else:
        add_text_box(
            slide,
            MARGIN_X,
            title_top,
            title_w,
            Inches(0.56),
            title,
            font_pt=29.0,
            color=C.TEXT,
            bold=True,
            valign=MSO_ANCHOR.MIDDLE,
            margin=0.0,
        )

    # Progress pills in top-right (only when active_part is provided or on main sections)
    if active_part is not None:
        parts = ["Phần 1", "Phần 2", "Demo", "Phần 3"]
        pill_w = Inches(0.84)
        gap = Inches(0.08)
        total_w = len(parts) * pill_w + (len(parts) - 1) * gap
        start_x = SLIDE_W - MARGIN_X - total_w
        y = Inches(0.32)
        for idx, label in enumerate(parts):
            is_cur = label == active_part
            add_pill(
                slide,
                start_x + idx * (pill_w + gap),
                y,
                pill_w,
                Inches(0.30),
                label,
                fill=C.BLUE if is_cur else C.WHITE,
                text_color=C.WHITE if is_cur else C.MUTED,
                line=C.BLUE if is_cur else C.BORDER_DARK,
                font_pt=11.0,
                bold=is_cur,
            )

    # Thin divider below header
    add_rect(slide, MARGIN_X, Inches(0.92), CONTENT_W, Inches(0.015), fill=C.BORDER, line=None)

    # Footer separator and labels
    add_rect(slide, MARGIN_X, Inches(7.04), CONTENT_W, Inches(0.012), fill=C.BORDER, line=None)
    add_text_box(
        slide,
        MARGIN_X,
        Inches(7.09),
        Inches(4.8),
        Inches(0.30),
        "AutoGarage · Nhóm 13 – Lớp 65CNTT",
        font_pt=11.0,
        color=C.MUTED,
        margin=0.0,
    )
    if fig_caption:
        add_text_box(
            slide,
            Inches(5.3),
            Inches(7.09),
            Inches(5.9),
            Inches(0.30),
            fig_caption,
            font_pt=11.0,
            color=C.MUTED,
            italic=True,
            align=PP_ALIGN.RIGHT,
            margin=0.0,
        )
    if slide_num_label:
        add_text_box(
            slide,
            SLIDE_W - MARGIN_X - Inches(1.2),
            Inches(7.09),
            Inches(1.2),
            Inches(0.30),
            slide_num_label,
            font_pt=11.0,
            color=C.BLUE,
            bold=True,
            align=PP_ALIGN.RIGHT,
            margin=0.0,
        )


def set_notes(slide, text: str) -> None:
    """Write speaker notes for a slide."""
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = text


def add_transition(slide, kind: str = "fade", spd: str = "med") -> None:
    """Attach a PowerPoint-compatible transition (<p:transition>) in valid schema order."""
    sld = slide._element
    for old in sld.findall(qn("p:transition")):
        sld.remove(old)

    trans = etree.Element(qn("p:transition"), spd=spd)
    if kind == "push_left":
        etree.SubElement(trans, qn("p:push"), dir="l")
    else:
        etree.SubElement(trans, qn("p:fade"), thruBlk="0")

    # Insert after clrMapOvr, before timing or extLst
    before_tags = {qn("p:timing"), qn("p:extLst")}
    idx = len(sld)
    for i, child in enumerate(sld):
        if child.tag in before_tags:
            idx = i
            break
    sld.insert(idx, trans)


def _make_fade_effect_par(next_id, spid: int, node_type: str, delay_ms: int, dur_ms: int):
    """Build canonical PowerPoint entrance fade par for one shape."""
    outer_par = etree.Element(qn("p:par"))
    outer_ctn = etree.SubElement(
        outer_par,
        qn("p:cTn"),
        id=str(next_id()),
        presetID="10",
        presetClass="entr",
        presetSubtype="0",
        fill="hold",
        grpId="0",
        nodeType=node_type,
    )
    st = etree.SubElement(outer_ctn, qn("p:stCondLst"))
    etree.SubElement(st, qn("p:cond"), delay=str(delay_ms))

    child_lst = etree.SubElement(outer_ctn, qn("p:childTnLst"))

    # <p:set> visibility = visible
    p_set = etree.SubElement(child_lst, qn("p:set"))
    cbhvr_set = etree.SubElement(p_set, qn("p:cBhvr"))
    ctn_set = etree.SubElement(cbhvr_set, qn("p:cTn"), id=str(next_id()), dur="1", fill="hold")
    st_set = etree.SubElement(ctn_set, qn("p:stCondLst"))
    etree.SubElement(st_set, qn("p:cond"), delay="0")
    tgt_set = etree.SubElement(cbhvr_set, qn("p:tgtEl"))
    etree.SubElement(tgt_set, qn("p:spTgt"), spid=str(spid))
    attr_lst = etree.SubElement(cbhvr_set, qn("p:attrNameLst"))
    attr_name = etree.SubElement(attr_lst, qn("p:attrName"))
    attr_name.text = "style.visibility"
    p_to = etree.SubElement(p_set, qn("p:to"))
    etree.SubElement(p_to, qn("p:strVal"), val="visible")

    # <p:animEffect> fade in
    anim_eff = etree.SubElement(child_lst, qn("p:animEffect"), transition="in", filter="fade")
    cbhvr_eff = etree.SubElement(anim_eff, qn("p:cBhvr"))
    etree.SubElement(cbhvr_eff, qn("p:cTn"), id=str(next_id()), dur=str(dur_ms))
    tgt_eff = etree.SubElement(cbhvr_eff, qn("p:tgtEl"))
    etree.SubElement(tgt_eff, qn("p:spTgt"), spid=str(spid))

    return outer_par


def _append_step_par(
    main_child_lst,
    next_id,
    spids: Sequence[int],
    *,
    on_click: bool,
    base_delay_ms: int,
    intra_stagger_ms: int,
    dur_ms: int,
) -> None:
    """Append one animation step (either auto-start or on-click) to mainSeq childTnLst."""
    step_par = etree.SubElement(main_child_lst, qn("p:par"))
    step_ctn = etree.SubElement(step_par, qn("p:cTn"), id=str(next_id()), fill="hold")
    step_st = etree.SubElement(step_ctn, qn("p:stCondLst"))
    etree.SubElement(step_st, qn("p:cond"), delay="indefinite" if on_click else "0")
    step_children = etree.SubElement(step_ctn, qn("p:childTnLst"))

    wave_par = etree.SubElement(step_children, qn("p:par"))
    wave_ctn = etree.SubElement(wave_par, qn("p:cTn"), id=str(next_id()), fill="hold")
    wave_st = etree.SubElement(wave_ctn, qn("p:stCondLst"))
    etree.SubElement(wave_st, qn("p:cond"), delay="0")
    wave_children = etree.SubElement(wave_ctn, qn("p:childTnLst"))

    for i, spid in enumerate(spids):
        if i == 0:
            node_type = "clickEffect" if on_click else "afterEffect"
            d = 0 if on_click else base_delay_ms
        else:
            node_type = "withEffect"
            d = (0 if on_click else base_delay_ms) + i * intra_stagger_ms
        wave_children.append(_make_fade_effect_par(next_id, spid, node_type, d, dur_ms))


def add_animations(
    slide,
    *,
    auto_groups: Sequence[Sequence[int]] | None = None,
    click_groups: Sequence[Sequence[int]] | None = None,
    dur_ms: int = 380,
    group_step_ms: int = 110,
    intra_stagger_ms: int = 40,
) -> None:
    """Attach PowerPoint-compatible <p:timing> with auto-stagger and/or On-Click groups."""
    auto_groups = [list(g) for g in (auto_groups or []) if g]
    click_groups = [list(g) for g in (click_groups or []) if g]
    if not auto_groups and not click_groups:
        return

    sld = slide._element
    for old in sld.findall(qn("p:timing")):
        sld.remove(old)

    counter = [0]

    def next_id() -> int:
        counter[0] += 1
        return counter[0]

    timing = etree.Element(qn("p:timing"))
    tn_lst = etree.SubElement(timing, qn("p:tnLst"))
    root_par = etree.SubElement(tn_lst, qn("p:par"))
    root_ctn = etree.SubElement(
        root_par,
        qn("p:cTn"),
        id=str(next_id()),
        dur="indefinite",
        restart="never",
        nodeType="tmRoot",
    )
    root_children = etree.SubElement(root_ctn, qn("p:childTnLst"))

    seq = etree.SubElement(root_children, qn("p:seq"), concurrent="1", nextAc="seek")
    seq_ctn = etree.SubElement(seq, qn("p:cTn"), id=str(next_id()), dur="indefinite", nodeType="mainSeq")
    main_children = etree.SubElement(seq_ctn, qn("p:childTnLst"))

    all_spids: list[int] = []
    seen_spids: set[int] = set()

    # Auto-stagger groups run automatically when entering the slide
    for g_idx, grp in enumerate(auto_groups):
        clean_grp = [s for s in grp if s not in seen_spids]
        if not clean_grp:
            continue
        for s in clean_grp:
            seen_spids.add(s)
            all_spids.append(s)
        delay = min(60 + g_idx * group_step_ms, 700)
        _append_step_par(
            main_children,
            next_id,
            clean_grp,
            on_click=False,
            base_delay_ms=delay,
            intra_stagger_ms=0,
            dur_ms=dur_ms,
        )

    # On-click groups wait for presenter click
    for grp in click_groups:
        clean_grp = [s for s in grp if s not in seen_spids]
        if not clean_grp:
            continue
        for s in clean_grp:
            seen_spids.add(s)
            all_spids.append(s)
        _append_step_par(
            main_children,
            next_id,
            clean_grp,
            on_click=True,
            base_delay_ms=0,
            intra_stagger_ms=intra_stagger_ms,
            dur_ms=dur_ms,
        )

    prev_lst = etree.SubElement(seq, qn("p:prevCondLst"))
    cond_prev = etree.SubElement(prev_lst, qn("p:cond"), evt="onPrev", delay="0")
    tgt_prev = etree.SubElement(cond_prev, qn("p:tgtEl"))
    etree.SubElement(tgt_prev, qn("p:sldTgt"))

    next_lst = etree.SubElement(seq, qn("p:nextCondLst"))
    cond_next = etree.SubElement(next_lst, qn("p:cond"), evt="onNext", delay="0")
    tgt_next = etree.SubElement(cond_next, qn("p:tgtEl"))
    etree.SubElement(tgt_next, qn("p:sldTgt"))

    bld_lst = etree.SubElement(timing, qn("p:bldLst"))
    for spid in all_spids:
        etree.SubElement(bld_lst, qn("p:bldP"), spid=str(spid), grpId="0")

    # Insert before extLst (right after transition)
    ext_idx = len(sld)
    for i, child in enumerate(sld):
        if child.tag == qn("p:extLst"):
            ext_idx = i
            break
    sld.insert(ext_idx, timing)


def spids_of(*items) -> list[int]:
    """Flatten shapes or lists of shapes into unique shape_ids."""
    res: list[int] = []
    seen: set[int] = set()
    for it in items:
        if it is None:
            continue
        if isinstance(it, (list, tuple)):
            for sub in it:
                for sid in spids_of(sub):
                    if sid not in seen:
                        seen.add(sid)
                        res.append(sid)
        else:
            sid = it.shape_id
            if sid not in seen:
                seen.add(sid)
                res.append(sid)
    return res
