"""Build the upgraded 29-slide AutoGarage presentation (.pptx) with modern academic design and OOXML animations."""

from __future__ import annotations

import os
import sys
import tempfile
import zipfile
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent.parent
IMG_DIR = REPO_ROOT / "docs" / "bao-cao" / "img"
ZIP_PATH = Path(r"C:\Users\mrdoanh\Downloads\BaoCao_ChuyenDe_AutoGarage.zip")
OUT_PPTX = Path(r"C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pptx")

sys.path.insert(0, str(SCRIPT_DIR))
from ooxml_anim import (  # noqa: E402
    CONTENT_W,
    FONT_NAME,
    MARGIN_X,
    SLIDE_H,
    SLIDE_W,
    C,
    add_animations,
    add_card_with_accent,
    add_chrome,
    add_circle,
    add_picture_fit,
    add_pill,
    add_rect,
    add_text_box,
    add_transition,
    append_para,
    set_first_para,
    set_notes,
    set_slide_bg,
    spids_of,
)


def extract_logo(tmp_dir: Path) -> Path:
    """Extract TLU logo from report zip without modifying the zip."""
    logo_out = tmp_dir / "tlu_logo.jpg"
    with zipfile.ZipFile(ZIP_PATH) as zf:
        target = next(n for n in zf.namelist() if n.endswith("Hinh-0.00_Logo-Dai-hoc-Thuy-loi.jpg"))
        logo_out.write_bytes(zf.read(target))
    return logo_out


def create_erd_center_crop(tmp_dir: Path) -> tuple[Path, tuple[float, float, float, float]]:
    """Crop the core cluster (LỊCH HẸN / BÁO GIÁ / PHIẾU SỬA CHỮA / HÓA ĐƠN / BẢO HÀNH) from the new ERD."""
    src = IMG_DIR / "erd-chen-tong-quan.png"
    out = tmp_dir / "erd_center_crop.png"
    box_norm = (0.262, 0.440, 0.775, 0.788)
    with Image.open(src) as im:
        w, h = im.size
        crop = im.crop((
            int(w * box_norm[0]),
            int(h * box_norm[1]),
            int(w * box_norm[2]),
            int(h * box_norm[3]),
        ))
        crop.save(out)
    return out, box_norm


def add_arrow_badge(slide, left, top, width, height, *, fill=C.BLUE_SOFT, text="→", color=C.BLUE, font_pt=18.0):
    """Add centered arrow indicator without border."""
    return add_text_box(
        slide,
        left,
        top,
        width,
        height,
        text,
        font_pt=font_pt,
        color=color,
        bold=True,
        align=PP_ALIGN.CENTER,
        valign=MSO_ANCHOR.MIDDLE,
        margin=0.0,
    )


# ---------------------------------------------------------------------------
# Slide 01: Cover (Hero Dark Navy)
# ---------------------------------------------------------------------------
def build_s01(prs: Presentation, logo_path: Path) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C.NAVY)

    # Subtle geometric background accent panels (purely decorative)
    add_rect(slide, Inches(9.55), 0, Inches(3.783), SLIDE_H, fill=C.NAVY_CARD, line=None)
    add_rect(slide, Inches(0.55), Inches(0.55), Inches(0.10), Inches(0.55), fill=C.CYAN, line=None, rounded=True, radius=0.4)

    hdr = add_text_box(
        slide,
        Inches(0.80),
        Inches(0.52),
        Inches(8.4),
        Inches(0.62),
        "TRƯỜNG ĐẠI HỌC THỦY LỢI · KHOA CÔNG NGHỆ THÔNG TIN\nBáo cáo bài tập lớn môn Chuyên đề công nghệ thông tin",
        font_pt=14.0,
        color=C.CYAN,
        bold=True,
        line_spacing=1.25,
        margin=0.0,
    )

    title = add_text_box(
        slide,
        Inches(0.55),
        Inches(1.50),
        Inches(8.5),
        Inches(1.65),
        "Xây dựng hệ thống quản lý\ngara ô tô AutoGarage",
        font_pt=40.0,
        color=C.WHITE,
        bold=True,
        line_spacing=1.12,
        margin=0.0,
    )

    accent_line = add_rect(slide, Inches(0.55), Inches(3.30), Inches(2.2), Inches(0.07), fill=C.CYAN, line=None, rounded=True, radius=0.4)

    info_card = add_rect(
        slide,
        Inches(0.55),
        Inches(3.65),
        Inches(8.45),
        Inches(2.70),
        fill=C.NAVY_CARD,
        line=C.NAVY_LIGHT,
        line_pt=1.2,
        rounded=True,
        radius=0.06,
    )
    tf = info_card.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.28)
    tf.margin_right = Inches(0.28)
    set_first_para(tf, "Giảng viên hướng dẫn: Hoàng Quốc Dũng", font_pt=19.0, color=C.CYAN, bold=True)
    append_para(tf, "Nhóm 13 – Lớp 65CNTT", font_pt=18.0, color=C.WHITE, bold=True, space_before_pt=8.0)
    members = [
        "2351060429   Nguyễn Quốc Doanh (nhóm trưởng)",
        "2351060435   Nguyễn Thái Dương",
        "2351060446   Lê Hữu Hiệu",
        "2351060467   Thân Đức Minh",
    ]
    for m in members:
        append_para(tf, m, font_pt=17.0, color=C.SLATE_LIGHT, space_before_pt=4.0)

    footer = add_text_box(
        slide,
        Inches(0.55),
        Inches(6.65),
        Inches(6.0),
        Inches(0.38),
        "Hà Nội, tháng 12 năm 2026",
        font_pt=15.0,
        color=C.SLATE_LIGHT,
        margin=0.0,
    )

    # Right logo card
    logo_card = add_rect(
        slide,
        Inches(9.75),
        Inches(1.55),
        Inches(3.05),
        Inches(4.35),
        fill=C.WHITE,
        line=C.CYAN,
        line_pt=1.5,
        rounded=True,
        radius=0.08,
        shadow=True,
    )
    pic, _ = add_picture_fit(slide, str(logo_path), Inches(9.95), Inches(1.80), Inches(2.65), Inches(3.85))

    set_notes(
        slide,
        "Mở đầu (≈0:20). Kính chào thầy Hoàng Quốc Dũng và các bạn. Nhóm 13 lớp 65CNTT xin trình bày đề tài "
        "Xây dựng hệ thống quản lý gara ô tô AutoGarage. Bài trình bày đi theo ba phần của báo cáo: "
        "mục tiêu; mô hình kiến trúc, tính năng và công nghệ; và kết quả đạt được, xen giữa là phần demo. 1",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[
            spids_of(hdr, title, accent_line),
            spids_of(info_card, footer),
            spids_of(logo_card, pic),
        ],
    )


# ---------------------------------------------------------------------------
# Slide 02: Gara đang gặp vấn đề gì?
# ---------------------------------------------------------------------------
def build_s02(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Gara đang gặp vấn đề gì?", active_part="Phần 1", slide_num_label="2 / 20")

    problems = [
        ("01", "Xếp lịch bằng tay", "Trùng khoang, trùng thợ, khách chờ lâu"),
        ("02", "Báo giá miệng, không duyệt từng dòng", "Dễ phát sinh tranh cãi khi thanh toán"),
        ("03", "Xuất phụ tùng không có chứng từ", "Tồn kho lệch số liệu, thất thoát vật tư"),
        ("04", "Thu tiền ghi tay, thuế không thống nhất", "Khó đối soát công nợ và tiền thu"),
        ("05", "Không lưu QC và ảnh hiện trạng", "Thiếu căn cứ đối chiếu khi bảo hành"),
    ]

    groups = []
    start_y = Inches(1.16)
    row_h = Inches(1.00)
    gap_y = Inches(0.14)
    for idx, (num, title_txt, consequence) in enumerate(problems):
        y = start_y + idx * (row_h + gap_y)
        card, card_shps = add_card_with_accent(
            slide,
            MARGIN_X,
            y,
            CONTENT_W,
            row_h,
            fill=C.CARD_BG,
            border=C.BORDER,
            accent=C.RED,
            accent_side="left",
        )
        badge = add_circle(
            slide,
            MARGIN_X + Inches(0.24),
            y + Inches(0.22),
            Inches(0.56),
            fill=C.RED_SOFT,
            line=C.RED,
            line_pt=1.2,
            text=num,
            text_color=C.RED,
            font_pt=18.0,
        )
        t_left = add_text_box(
            slide,
            MARGIN_X + Inches(1.00),
            y + Inches(0.14),
            Inches(5.30),
            Inches(0.72),
            title_txt,
            font_pt=20.0,
            color=C.TEXT,
            bold=True,
            valign=MSO_ANCHOR.MIDDLE,
            margin=0.0,
        )
        arr = add_arrow_badge(
            slide,
            MARGIN_X + Inches(6.40),
            y + Inches(0.18),
            Inches(0.55),
            Inches(0.64),
            text="→",
            color=C.RED,
            font_pt=24.0,
        )
        t_right = add_text_box(
            slide,
            MARGIN_X + Inches(7.05),
            y + Inches(0.14),
            Inches(4.95),
            Inches(0.72),
            consequence,
            font_pt=19.0,
            color=C.MUTED,
            valign=MSO_ANCHOR.MIDDLE,
            margin=0.0,
        )
        groups.append(spids_of(card_shps, badge, t_left, arr, t_right))

    set_notes(
        slide,
        "Phần 1 – bối cảnh (≈0:45). Gara trong đề tài có một chi nhánh, nhiều khoang và nhiều nhân viên, "
        "nhưng đang quản lý bằng giấy, bảng tính và tin nhắn. Hậu quả là năm vấn đề trên slide: trùng lịch, "
        "tranh cãi báo giá, lệch kho, khó đối soát công nợ và thiếu căn cứ khi bảo hành. Đây chính là lý do nhóm chọn đề tài. 2",
    )
    add_transition(slide, "push_left")
    add_animations(slide, auto_groups=groups, group_step_ms=100)


# ---------------------------------------------------------------------------
# Slide 03: Giải pháp AutoGarage (ON CLICK 3 nhịp)
# ---------------------------------------------------------------------------
def build_s03(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Giải pháp AutoGarage", active_part="Phần 1", slide_num_label="3 / 20")

    # Column headers
    hdr_l = add_pill(slide, MARGIN_X, Inches(1.08), Inches(3.35), Inches(0.36), "Vấn đề thực tế", fill=C.RED_SOFT, text_color=C.RED, font_pt=14.0)
    hdr_r = add_pill(slide, MARGIN_X + Inches(4.15), Inches(1.08), Inches(8.08), Inches(0.36), "Giải pháp trong AutoGarage", fill=C.BLUE_SOFT, text_color=C.BLUE, font_pt=14.0)

    pairs = [
        ("Trùng lịch", "Khóa khoang khi đặt lịch, không xếp trùng kể cả đồng thời"),
        ("Báo giá", "Khách duyệt từng dòng, chỉ dòng được duyệt mới thi công"),
        ("Kho phụ tùng", "Mọi biến động có chứng từ, kiểm soát tồn kho không âm"),
        ("Công nợ & thuế", "Thu nhiều lần, VAT 8% tự tính, mã VietQR đúng số tiền"),
        ("Bảo hành", "Ảnh hiện trạng lưu kèm, sổ bảo hành tự tạo khi bàn giao"),
    ]

    row_groups = []
    start_y = Inches(1.60)
    row_h = Inches(0.92)
    gap_y = Inches(0.14)
    for idx, (prob, sol) in enumerate(pairs):
        y = start_y + idx * (row_h + gap_y)
        left_card = add_rect(
            slide,
            MARGIN_X,
            y,
            Inches(3.35),
            row_h,
            fill=C.RED_SOFT,
            line=C.RED,
            line_pt=1.0,
            rounded=True,
            radius=0.10,
        )
        tf_l = left_card.text_frame
        tf_l.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_first_para(tf_l, prob, font_pt=20.0, color=C.RED, bold=True, align=PP_ALIGN.CENTER)

        arr = add_arrow_badge(slide, MARGIN_X + Inches(3.45), y, Inches(0.60), row_h, text="→", color=C.BLUE, font_pt=24.0)

        right_card, right_shps = add_card_with_accent(
            slide,
            MARGIN_X + Inches(4.15),
            y,
            Inches(8.08),
            row_h,
            fill=C.CARD_BG,
            border=C.BORDER,
            accent=C.GREEN if idx in (3, 4) else C.BLUE,
            accent_side="left",
        )
        tf_r = right_card.text_frame
        tf_r.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_r.margin_left = Inches(0.24)
        tf_r.margin_right = Inches(0.18)
        set_first_para(tf_r, sol, font_pt=19.5, color=C.TEXT, bold=False)

        row_groups.append(spids_of(left_card, arr, right_shps))

    set_notes(
        slide,
        "Giải pháp (≈0:45). Mỗi vấn đề được AutoGarage giải quyết bằng một tính năng cụ thể. "
        "Lịch hẹn khóa khoang nên không thể xếp trùng. Khách duyệt báo giá theo từng dòng. "
        "Kho có chứng từ cho mọi biến động. Tài chính thu được nhiều lần, thuế VAT 8% tự tính và có mã VietQR. "
        "Ảnh hiện trạng và sổ bảo hành làm căn cứ khi khách yêu cầu bảo hành. 3",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[spids_of(hdr_l, hdr_r)],
        click_groups=[
            row_groups[0] + row_groups[1],
            row_groups[2] + row_groups[3],
            row_groups[4],
        ],
    )


# ---------------------------------------------------------------------------
# Slide 04: Mục tiêu của đề tài
# ---------------------------------------------------------------------------
def build_s04(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Mục tiêu của đề tài", active_part="Phần 1", slide_num_label="4 / 20")

    banner, banner_shps = add_card_with_accent(
        slide,
        MARGIN_X,
        Inches(1.10),
        CONTENT_W,
        Inches(0.86),
        fill=C.BLUE_SOFT,
        border=C.BLUE_MID,
        accent=C.BLUE,
        accent_side="left",
        shadow=False,
    )
    tf_b = banner.text_frame
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_b.margin_left = Inches(0.24)
    set_first_para(
        tf_b,
        "Số hóa toàn bộ vòng đời chiếc xe tại gara, một nguồn dữ liệu thống nhất cho 5 vai trò",
        font_pt=21.0,
        color=C.BLUE,
        bold=True,
    )

    # 8-step vehicle lifecycle ribbon
    steps = ["Đặt lịch", "Tiếp nhận", "Báo giá", "Thi công", "QC", "Hóa đơn", "Bàn giao", "Bảo hành"]
    step_w = Inches(1.36)
    gap_s = Inches(0.19)
    ribbon_shapes = []
    for i, st in enumerate(steps):
        x = MARGIN_X + i * (step_w + gap_s)
        pill = add_rect(
            slide,
            x,
            Inches(2.16),
            step_w,
            Inches(0.56),
            fill=C.BLUE if i in (0, 7) else C.CARD_BG,
            line=C.BLUE,
            line_pt=1.2,
            rounded=True,
            radius=0.25,
            shadow=False,
        )
        tf_p = pill.text_frame
        tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_p.margin_left = tf_p.margin_right = 0
        set_first_para(
            tf_p,
            st,
            font_pt=14.5,
            color=C.WHITE if i in (0, 7) else C.BLUE,
            bold=True,
            align=PP_ALIGN.CENTER,
        )
        ribbon_shapes.append(pill)
        if i < len(steps) - 1:
            arr = add_arrow_badge(slide, x + step_w, Inches(2.16), gap_s, Inches(0.56), text="›", color=C.BLUE_MID, font_pt=18.0)
            ribbon_shapes.append(arr)

    # 2x2 grid for 4 objective groups
    groups_data = [
        ("Vận hành xưởng", "MT2–MT5", "Khách, xe, lịch hẹn, báo giá, thi công và kiểm tra QC", C.BLUE),
        ("Kho – tài chính", "MT6–MT7", "Chứng từ kho, hóa đơn, thuế VAT 8% và thu tiền", C.GREEN),
        ("Người dùng – bảo mật", "MT1, MT8", "Đăng nhập tập trung, phân quyền, bảo hành và thông báo", C.BLUE_MID),
        ("Quản trị – chất lượng", "MT9–MT11", "Ca làm, lương hoa hồng, báo cáo và kiểm thử tự động", C.AMBER),
    ]
    card_w = Inches(5.96)
    card_h = Inches(1.86)
    gap_x = Inches(0.31)
    gap_y = Inches(0.24)
    grid_groups = []
    for i, (g_title, g_code, g_desc, acc) in enumerate(groups_data):
        col = i % 2
        row = i // 2
        x = MARGIN_X + col * (card_w + gap_x)
        y = Inches(2.96) + row * (card_h + gap_y)
        card, shps = add_card_with_accent(slide, x, y, card_w, card_h, accent=acc, accent_side="top")
        badge = add_pill(
            slide,
            x + Inches(0.24),
            y + Inches(0.24),
            Inches(1.45),
            Inches(0.34),
            g_code,
            fill=C.BLUE_SOFT,
            text_color=acc,
            font_pt=13.0,
        )
        t_box = add_text_box(
            slide,
            x + Inches(0.24),
            y + Inches(0.68),
            card_w - Inches(0.48),
            Inches(1.05),
            f"{g_title}\n{g_desc}",
            font_pt=20.0,
            color=C.TEXT,
            bold=True,
            margin=0.0,
        )
        # style second paragraph lighter
        p2 = t_box.text_frame.paragraphs[1]
        p2.space_before = Pt(6)
        for r in p2.runs:
            r.font.size = Pt(18.5)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        grid_groups.append(spids_of(shps, badge, t_box))

    set_notes(
        slide,
        "Mục tiêu (≈0:50). Mục tiêu tổng quan là số hóa toàn bộ vòng đời chiếc xe, từ đặt lịch đến bảo hành, "
        "dùng một nguồn dữ liệu chung cho cả năm vai trò. Từ đó nhóm đặt 11 mục tiêu cụ thể có tiêu chí đo được, "
        "gom thành bốn nhóm trên slide: vận hành xưởng, kho – tài chính, người dùng – bảo mật, quản trị – chất lượng. "
        "Danh sách đủ 11 mục tiêu có trong báo cáo, Bảng 1.2. 4",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[
            spids_of(banner_shps),
            spids_of(ribbon_shapes),
            grid_groups[0] + grid_groups[1],
            grid_groups[2] + grid_groups[3],
        ],
    )


# ---------------------------------------------------------------------------
# Slide 05: Phạm vi và người dùng
# ---------------------------------------------------------------------------
def build_s05(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Phạm vi và người dùng", active_part="Phần 1", slide_num_label="5 / 20")

    # Left: In scope & Out of scope
    c_in, shps_in = add_card_with_accent(slide, MARGIN_X, Inches(1.16), Inches(4.75), Inches(2.65), accent=C.GREEN, accent_side="left")
    tf_in = c_in.text_frame
    tf_in.margin_left = Inches(0.24)
    tf_in.margin_top = Inches(0.20)
    set_first_para(tf_in, "Trong phạm vi", font_pt=21.0, color=C.GREEN, bold=True)
    append_para(tf_in, "• Một chi nhánh gara, một kho phụ tùng tổng", font_pt=18.5, color=C.TEXT, space_before_pt=12.0)
    append_para(tf_in, "• Ứng dụng web hỗ trợ máy tính và điện thoại", font_pt=18.5, color=C.TEXT, space_before_pt=10.0)

    c_out, shps_out = add_card_with_accent(slide, MARGIN_X, Inches(4.05), Inches(4.75), Inches(2.75), accent=C.RED, accent_side="left")
    tf_out = c_out.text_frame
    tf_out.margin_left = Inches(0.24)
    tf_out.margin_top = Inches(0.20)
    set_first_para(tf_out, "Ngoài phạm vi", font_pt=21.0, color=C.RED, bold=True)
    append_para(tf_out, "• Mô hình chuỗi nhiều chi nhánh", font_pt=18.5, color=C.TEXT, space_before_pt=12.0)
    append_para(tf_out, "• Kết nối phát hành hóa đơn điện tử", font_pt=18.5, color=C.TEXT, space_before_pt=10.0)
    append_para(tf_out, "• Tự động đối soát biến động số dư ngân hàng", font_pt=18.5, color=C.TEXT, space_before_pt=10.0)

    # Right: 5 user roles
    roles = [
        ("QT", "Quản trị viên", "Quản lý tài khoản, báo cáo và quyết định bảo hành", False),
        ("LT", "Lễ tân (Trung tâm)", "Tiếp nhận xe, lập báo giá, hóa đơn và thu tiền", True),
        ("KHO", "Nhân viên kho", "Nhập, xuất, trả phụ tùng và đối soát tồn kho", False),
        ("KTV", "Kỹ thuật viên", "Chẩn đoán, bấm giờ thi công và kiểm tra QC", False),
        ("KH", "Khách hàng", "Đặt lịch hẹn, duyệt từng dòng báo giá, gửi bảo hành", False),
    ]
    r_groups = []
    start_y = Inches(1.16)
    row_h = Inches(1.01)
    gap_y = Inches(0.14)
    rx = MARGIN_X + Inches(5.10)
    rw = Inches(7.13)
    for i, (code, name, desc, is_core) in enumerate(roles):
        y = start_y + i * (row_h + gap_y)
        card, shps = add_card_with_accent(
            slide,
            rx,
            y,
            rw,
            row_h,
            fill=C.BLUE_SOFT if is_core else C.CARD_BG,
            border=C.BLUE if is_core else C.BORDER,
            accent=C.BLUE if is_core else C.BLUE_MID,
            accent_side="left",
        )
        badge = add_pill(
            slide,
            rx + Inches(0.22),
            y + Inches(0.26),
            Inches(0.86),
            Inches(0.48),
            code,
            fill=C.BLUE if is_core else C.BLUE_SOFT,
            text_color=C.WHITE if is_core else C.BLUE,
            font_pt=15.0,
        )
        txt = add_text_box(
            slide,
            rx + Inches(1.22),
            y + Inches(0.12),
            rw - Inches(1.40),
            Inches(0.78),
            f"{name}\n{desc}",
            font_pt=19.0,
            color=C.BLUE if is_core else C.TEXT,
            bold=True,
            margin=0.0,
        )
        p2 = txt.text_frame.paragraphs[1]
        p2.space_before = Pt(3)
        for r in p2.runs:
            r.font.size = Pt(17.5) if len(desc) > 52 else Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        r_groups.append(spids_of(shps, badge, txt))

    set_notes(
        slide,
        "Phạm vi và người dùng (≈0:30). Đề tài giới hạn ở một gara một chi nhánh với một kho tổng, chạy trên web. "
        "Nhiều chi nhánh, hóa đơn điện tử và tự đối soát ngân hàng nằm ngoài phạm vi. Hệ thống phục vụ năm vai trò; "
        "lễ tân là người dùng trung tâm của quy trình. 5",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[
            spids_of(shps_in, shps_out),
            r_groups[0] + r_groups[1] + r_groups[2],
            r_groups[3] + r_groups[4],
        ],
    )


# ---------------------------------------------------------------------------
# Slide 06: Quy trình nghiệp vụ chính
# ---------------------------------------------------------------------------
def build_s06(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "Quy trình nghiệp vụ chính",
        active_part="Phần 2",
        slide_num_label="6 / 20",
        fig_caption="Hình 2.1 – Báo cáo",
    )

    img_card = add_rect(slide, MARGIN_X, Inches(1.12), Inches(7.72), Inches(5.74), fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic, _ = add_picture_fit(slide, str(IMG_DIR / "hd-a2.png"), MARGIN_X + Inches(0.12), Inches(1.20), Inches(7.48), Inches(5.58))

    points = [
        ("Chuỗi 6 giai đoạn", "Tiếp nhận → báo giá → thi công → QC → hóa đơn → bàn giao", C.BLUE),
        ("Khóa phạm vi thi công", "Chỉ dòng được khách duyệt mới sinh công việc thi công", C.GREEN),
        ("Kiểm soát chất lượng", "QC không đạt sẽ quay lại làm lại trước khi xuất hóa đơn", C.AMBER),
        ("Hậu mãi tự động", "Hoàn tất bàn giao tự động khởi tạo sổ bảo hành", C.BLUE_MID),
    ]
    pt_groups = []
    px = MARGIN_X + Inches(7.96)
    pw = CONTENT_W - Inches(7.96)
    ph = Inches(1.33)
    gap = Inches(0.14)
    for i, (t, d, acc) in enumerate(points):
        y = Inches(1.12) + i * (ph + gap)
        card, shps = add_card_with_accent(slide, px, y, pw, ph, accent=acc, accent_side="left")
        tb = add_text_box(slide, px + Inches(0.20), y + Inches(0.08), pw - Inches(0.32), ph - Inches(0.14), f"{t}\n{d}", font_pt=19.0, color=C.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(3)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        pt_groups.append(spids_of(shps, tb))

    set_notes(
        slide,
        "Quy trình (≈0:40). Đây là sơ đồ hoạt động trung tâm, Hình 2.1 trong báo cáo, chia theo làn lễ tân, "
        "hệ thống và kỹ thuật viên. Xe được tiếp nhận, chẩn đoán, báo giá, khách duyệt, sau đó mới thi công. "
        "Khi kiểm tra chất lượng đạt thì lập hóa đơn, thu tiền và bàn giao; hệ thống tự tạo sổ bảo hành cho linh kiện đã thay. 6",
    )
    add_transition(slide, "push_left")
    add_animations(slide, auto_groups=[spids_of(img_card, pic), pt_groups[0] + pt_groups[1], pt_groups[2] + pt_groups[3]])


# ---------------------------------------------------------------------------
# Slide 07: Mô hình Use Case tổng quát
# ---------------------------------------------------------------------------
def build_s07(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "Mô hình Use Case tổng quát",
        active_part="Phần 2",
        slide_num_label="7 / 20",
        fig_caption="Hình 2.2 – Báo cáo",
    )

    img_card = add_rect(slide, MARGIN_X, Inches(1.12), Inches(7.80), Inches(5.74), fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic, _ = add_picture_fit(slide, str(IMG_DIR / "uc-00-tong-quat.png"), MARGIN_X + Inches(0.12), Inches(1.22), Inches(7.56), Inches(5.54))

    px = MARGIN_X + Inches(8.04)
    pw = CONTENT_W - Inches(8.04)
    kpis = [
        ("5", "tác nhân chính + tác vụ nền", C.BLUE),
        ("7", "gói chức năng nghiệp vụ", C.BLUE_MID),
        ("38", "use case đặc tả đầy đủ", C.GREEN),
    ]
    kpi_groups = []
    for i, (num, lbl, acc) in enumerate(kpis):
        y = Inches(1.12) + i * Inches(1.32)
        card, shps = add_card_with_accent(slide, px, y, pw, Inches(1.18), accent=acc, accent_side="left")
        n_box = add_text_box(slide, px + Inches(0.22), y + Inches(0.15), Inches(1.10), Inches(0.88), num, font_pt=38.0, color=acc, bold=True, valign=MSO_ANCHOR.MIDDLE, margin=0.0)
        l_box = add_text_box(slide, px + Inches(1.34), y + Inches(0.15), pw - Inches(1.50), Inches(0.88), lbl, font_pt=19.0, color=C.TEXT, bold=True, valign=MSO_ANCHOR.MIDDLE, margin=0.0)
        kpi_groups.append(spids_of(shps, n_box, l_box))

    note_card, note_shps = add_card_with_accent(slide, px, Inches(5.10), pw, Inches(1.76), fill=C.BLUE_SOFT, border=C.BLUE, accent=C.BLUE, accent_side="left")
    tf_n = note_card.text_frame
    tf_n.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_n.margin_left = Inches(0.24)
    tf_n.margin_right = Inches(0.18)
    set_first_para(tf_n, "Lễ tân là tác nhân trung tâm", font_pt=19.5, color=C.BLUE, bold=True)
    append_para(tf_n, "Điều phối xuyên suốt từ tiếp nhận, báo giá đến hóa đơn, bàn giao.", font_pt=18.0, color=C.TEXT, space_before_pt=6.0)

    set_notes(
        slide,
        "Use Case (≈0:50). Sơ đồ tổng quát gồm năm tác nhân và bảy gói chức năng, tổng cộng 38 use case. "
        "Quản trị viên có quyền trên hầu hết các gói, lễ tân là tác nhân trung tâm, khách hàng tham gia đặt lịch, "
        "duyệt báo giá, thanh toán và bảo hành. Sáu sơ đồ phân hệ chi tiết có trong báo cáo, Hình 2.3 đến 2.8. 7",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[
            spids_of(img_card, pic),
            kpi_groups[0] + kpi_groups[1] + kpi_groups[2],
            spids_of(note_shps),
        ],
    )


# ---------------------------------------------------------------------------
# Slide 08: Use case tiêu biểu: thu tiền VietQR (ON CLICK 3 nhịp)
# ---------------------------------------------------------------------------
def build_s08(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Use case tiêu biểu: thu tiền VietQR", active_part="Phần 2", slide_num_label="8 / 20")

    steps = [
        ("1", "Mở form thu tiền", "Số tiền còn nợ được điền sẵn"),
        ("2", "Chọn VietQR", "Tạo mã QR chuẩn đúng số tiền, MB Bank"),
        ("3", "Khách quét mã", "Nội dung chuyển khoản điền sẵn"),
        ("4", "Xác nhận tiền về", "Lễ tân kiểm tra và bấm ghi nhận"),
        ("5", "Cập nhật công nợ", "Sinh mã giao dịch không trùng"),
    ]
    step_w = Inches(2.22)
    gap_x = Inches(0.28)
    step_groups = []
    for i, (num, st, sd) in enumerate(steps):
        x = MARGIN_X + i * (step_w + gap_x)
        card, shps = add_card_with_accent(slide, x, Inches(1.24), step_w, Inches(2.90), accent=C.BLUE if i != 4 else C.GREEN, accent_side="top")
        circ = add_circle(slide, x + Inches(0.81), Inches(1.52), Inches(0.60), fill=C.BLUE if i != 4 else C.GREEN, text=num, font_pt=20.0)
        tb = add_text_box(slide, x + Inches(0.14), Inches(2.28), step_w - Inches(0.28), Inches(1.70), f"{st}\n{sd}", font_pt=19.0, color=C.TEXT, bold=True, align=PP_ALIGN.CENTER, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(8)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        grp = spids_of(shps, circ, tb)
        if i < len(steps) - 1:
            arr = add_arrow_badge(slide, x + step_w, Inches(2.35), gap_x, Inches(0.55), text="→", color=C.BLUE_MID, font_pt=22.0)
            grp.extend(spids_of(arr))
        step_groups.append(grp)

    # Bottom: Conditions & Limitation
    c_cond, shps_cond = add_card_with_accent(slide, MARGIN_X, Inches(4.52), Inches(5.96), Inches(2.18), accent=C.GREEN, accent_side="left")
    tf_c = c_cond.text_frame
    tf_c.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_c.margin_left = Inches(0.26)
    tf_c.margin_right = Inches(0.20)
    set_first_para(tf_c, "Điều kiện nghiệp vụ", font_pt=21.0, color=C.GREEN, bold=True)
    append_para(tf_c, "Hóa đơn chưa hủy và còn số dư nợ; số tiền thu là đồng nguyên và không vượt quá số còn nợ.", font_pt=19.0, color=C.TEXT, space_before_pt=10.0)

    c_lim, shps_lim = add_card_with_accent(slide, MARGIN_X + Inches(6.27), Inches(4.52), Inches(5.96), Inches(2.18), fill=C.RED_SOFT, border=C.RED, accent=C.RED, accent_side="left")
    tf_l = c_lim.text_frame
    tf_l.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_l.margin_left = Inches(0.26)
    tf_l.margin_right = Inches(0.20)
    set_first_para(tf_l, "Hạn chế hiện tại (cần lưu ý)", font_pt=21.0, color=C.RED, bold=True)
    append_para(tf_l, "Lễ tân vẫn tự xác nhận tiền về tài khoản; hệ thống chưa tự động đối soát với ngân hàng.", font_pt=19.0, color=C.TEXT, space_before_pt=10.0)

    set_notes(
        slide,
        "Đặc tả UC29 (≈0:45). Đây là use case nhóm bổ sung cuối cùng. Lễ tân mở form thu tiền, chọn VietQR thì "
        "hệ thống sinh mã QR chuẩn Napas đúng số tiền, đúng tài khoản MB Bank, nội dung gồm mã hóa đơn, biển số và tên chủ xe. "
        "Khách quét bằng bất kỳ ứng dụng ngân hàng nào. Hạn chế cần nói rõ: lễ tân vẫn phải xác nhận tiền về, hệ thống chưa tự đối soát. 8",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        click_groups=[
            step_groups[0] + step_groups[1],
            step_groups[2] + step_groups[3] + step_groups[4],
            spids_of(shps_cond, shps_lim),
        ],
    )


# ---------------------------------------------------------------------------
# Slide 09: Kiến trúc hệ thống và bảo mật (HÌNH MỚI kien-truc.png)
# ---------------------------------------------------------------------------
def build_s09(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "Kiến trúc hệ thống và bảo mật",
        active_part="Phần 2",
        slide_num_label="9 / 20",
        fig_caption="Hình 2.9 – Báo cáo (bản mới)",
    )

    # Top wide white card for the 2:1 architecture diagram (4389x2199)
    img_card = add_rect(slide, MARGIN_X, Inches(1.06), CONTENT_W, Inches(3.84), fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic, _ = add_picture_fit(slide, str(IMG_DIR / "kien-truc.png"), MARGIN_X + Inches(0.16), Inches(1.12), CONTENT_W - Inches(0.32), Inches(3.72))

    # Bottom 3 horizontal security cards
    sec_cards = [
        ("Tin cậy một chiều OIDC", "Trình duyệt xác thực trực tiếp Keycloak, mật khẩu không qua máy chủ", C.PURPLE),
        ("Xác minh JWKS & thu hồi", "Tải khóa công khai 1 chiều; khóa tài khoản là phiên cũ hết hiệu lực ngay", C.GREEN),
        ("Phân quyền hai lớp", "Kiểm tra theo vai trò người dùng và theo từng đối tượng dữ liệu", C.BLUE),
    ]
    cw = Inches(3.92)
    gap = Inches(0.235)
    sec_groups = []
    for i, (t, d, acc) in enumerate(sec_cards):
        x = MARGIN_X + i * (cw + gap)
        card, shps = add_card_with_accent(slide, x, Inches(5.04), cw, Inches(1.86), accent=acc, accent_side="top")
        tb = add_text_box(slide, x + Inches(0.20), Inches(5.20), cw - Inches(0.40), Inches(1.58), f"{t}\n{d}", font_pt=19.0, color=C.TEXT, bold=True, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(6)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        sec_groups.append(spids_of(shps, tb))

    set_notes(
        slide,
        "Kiến trúc (≈0:50). Hệ thống theo mô hình khách – chủ ba lớp: giao diện React, máy chủ ứng dụng Spring Boot và CSDL MySQL, "
        "cộng thêm máy chủ định danh Keycloak dùng PostgreSQL riêng. Theo nguyên tắc tin cậy một chiều, trình duyệt đăng nhập trực tiếp với Keycloak "
        "nên mật khẩu không đi qua máy chủ ứng dụng; Keycloak hoàn toàn không biết máy chủ ứng dụng và không chạm dữ liệu nghiệp vụ. "
        "Máy chủ chỉ tải khóa công khai một chiều để xác minh chữ ký RS256, đối chiếu phiên bản quyền để thu hồi phiên tức thì và phân quyền theo vai trò lẫn đối tượng dữ liệu. 9",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[spids_of(img_card, pic), sec_groups[0] + sec_groups[1] + sec_groups[2]])


# ---------------------------------------------------------------------------
# Slide 10: ERD Chen tổng quan (HÌNH MỚI + ON CLICK 2 nhịp)
# ---------------------------------------------------------------------------
def build_s10(prs: Presentation, erd_crop_path: Path, crop_norm: tuple[float, float, float, float]) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "Thiết kế CSDL: ERD Chen tổng quan",
        active_part="Phần 2",
        slide_num_label="10 / 20",
        fig_caption="Hình 2.12 – Báo cáo (bản mới)",
    )

    # Left: Full new ERD Chen diagram (5483x3443)
    left_w = Inches(7.52)
    left_h = Inches(5.72)
    erd_card = add_rect(slide, MARGIN_X, Inches(1.12), left_w, left_h, fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic_full, (dl, dt, dw, dh) = add_picture_fit(
        slide,
        str(IMG_DIR / "erd-chen-tong-quan.png"),
        MARGIN_X + Inches(0.10),
        Inches(1.20),
        left_w - Inches(0.20),
        left_h - Inches(0.16),
    )

    # Dashed highlight box accurately mapped onto the full ERD image
    x1, y1, x2, y2 = crop_norm
    hl_box = add_rect(
        slide,
        int(dl + dw * x1),
        int(dt + dh * y1),
        int(dw * (x2 - x1)),
        int(dh * (y2 - y1)),
        fill=None,
        line=C.RED,
        line_pt=2.2,
        rounded=True,
        radius=0.03,
        dashed=True,
    )

    # Right top: Zoomed core cluster
    rx = MARGIN_X + left_w + Inches(0.24)
    rw = CONTENT_W - left_w - Inches(0.24)
    zoom_card, zoom_shps = add_card_with_accent(slide, rx, Inches(1.12), rw, Inches(2.98), accent=C.RED, accent_side="top")
    zoom_lbl = add_text_box(
        slide,
        rx + Inches(0.18),
        Inches(1.20),
        rw - Inches(0.36),
        Inches(0.36),
        "Phóng to cụm trung tâm",
        font_pt=18.5,
        color=C.RED,
        bold=True,
        margin=0.0,
    )
    pic_zoom, _ = add_picture_fit(
        slide,
        str(erd_crop_path),
        rx + Inches(0.14),
        Inches(1.58),
        rw - Inches(0.28),
        Inches(2.42),
    )

    # Right bottom: 3 concise key points
    key_card, key_shps = add_card_with_accent(slide, rx, Inches(4.24), rw, Inches(2.60), accent=C.BLUE, accent_side="left")
    tf_k = key_card.text_frame
    tf_k.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_k.margin_left = Inches(0.24)
    tf_k.margin_right = Inches(0.16)
    set_first_para(tf_k, "• Phiếu sửa chữa là thực thể trung tâm", font_pt=18.5, color=C.TEXT, bold=True)
    append_para(tf_k, "• Mỗi dòng báo giá được duyệt sinh một công việc", font_pt=18.5, color=C.TEXT, space_before_pt=8.0)
    append_para(tf_k, "• 35 bảng dữ liệu; 17 thực thể chính trên sơ đồ", font_pt=18.5, color=C.BLUE, bold=True, space_before_pt=8.0)

    set_notes(
        slide,
        "ERD (≈1:00). Sơ đồ thực thể – liên kết vẽ theo ký hiệu Chen đã được bố trí lại thành bốn cụm thoáng rõ: "
        "hình chữ nhật là thực thể, hình thoi là quan hệ, bản số 1, N, M ghi trên cạnh. "
        "Bên phải phóng to cụm trung tâm: một phiếu sửa chữa có nhiều báo giá, lập hóa đơn, và hóa đơn phát sinh các sổ bảo hành. "
        "CSDL có 35 bảng; bảy ERD chi tiết theo nhóm dữ liệu có trong báo cáo và ở slide dự phòng. 10",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[spids_of(erd_card, pic_full)],
        click_groups=[
            spids_of(hl_box, zoom_shps, zoom_lbl, pic_zoom),
            spids_of(key_shps),
        ],
    )


# ---------------------------------------------------------------------------
# Slide 11: Vòng đời phiếu sửa chữa (bản gốc 2218x1148)
# ---------------------------------------------------------------------------
def build_s11(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(
        slide,
        "Vòng đời phiếu sửa chữa",
        active_part="Phần 2",
        slide_num_label="11 / 20",
        fig_caption="Hình 2.23 – Báo cáo",
    )

    img_card = add_rect(slide, MARGIN_X, Inches(1.08), CONTENT_W, Inches(3.86), fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic, _ = add_picture_fit(slide, str(IMG_DIR / "h4-vong-doi-phieu.png"), MARGIN_X + Inches(0.14), Inches(1.14), CONTENT_W - Inches(0.28), Inches(3.74))

    summary_bar = add_pill(
        slide,
        MARGIN_X,
        Inches(5.06),
        CONTENT_W,
        Inches(0.42),
        "12 trạng thái · Chốt dữ liệu theo giai đoạn (dữ liệu bước trước chỉ đọc, muốn đổi phải tạo bản ghi mới)",
        fill=C.BLUE_SOFT,
        text_color=C.BLUE,
        line=C.BLUE_MID,
        font_pt=16.5,
    )

    gates = [
        ("Chưa xuất đủ phụ tùng", "→ Không cho hoàn thành công việc"),
        ("Còn đồng hồ đang chạy", "→ Chưa thể chuyển sang chờ QC"),
        ("Chưa thu đủ mức tối thiểu", "→ Không cho phép bàn giao xe"),
    ]
    cw = Inches(3.92)
    gap = Inches(0.235)
    g_groups = []
    for i, (t, d) in enumerate(gates):
        x = MARGIN_X + i * (cw + gap)
        card, shps = add_card_with_accent(slide, x, Inches(5.60), cw, Inches(1.28), fill=C.RED_SOFT, border=C.RED, accent=C.RED, accent_side="left")
        tb = add_text_box(slide, x + Inches(0.20), Inches(5.68), cw - Inches(0.32), Inches(1.12), f"{t}\n{d}", font_pt=18.5, color=C.RED, bold=True, valign=MSO_ANCHOR.MIDDLE, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(4)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.TEXT
        g_groups.append(spids_of(shps, tb))

    set_notes(
        slide,
        "Vòng đời phiếu (≈0:45). Phiếu sửa chữa đi qua 12 trạng thái từ mới tiếp nhận đến đã bàn giao. "
        "Nguyên tắc chốt dữ liệu theo giai đoạn: khi phiếu sang bước sau thì dữ liệu bước trước chỉ đọc, "
        "muốn thay đổi phải tạo báo giá phát sinh hay hóa đơn mới. Ba điểm chặn tiêu biểu ở bên dưới được kiểm tra tại máy chủ. 11",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[spids_of(img_card, pic), spids_of(summary_bar), g_groups[0] + g_groups[1] + g_groups[2]])


# ---------------------------------------------------------------------------
# Slide 12: Tính năng chính
# ---------------------------------------------------------------------------
def build_s12(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Tính năng chính", active_part="Phần 2", slide_num_label="12 / 20")

    features = [
        ("Tài khoản", "Đăng nhập tập trung; tạo và nối tài khoản khách hàng", False, C.BLUE),
        ("Tiếp nhận xe", "Đặt, dời lịch hẹn; chụp ảnh hiện trạng trực tiếp bằng camera", True, C.GREEN),
        ("Sửa chữa", "Phân công thợ, bấm giờ theo phiên, kiểm tra QC và làm lại", False, C.BLUE_MID),
        ("Kho phụ tùng", "Nhập, xuất, trả phụ tùng theo chứng từ; đối soát tồn kho", False, C.BLUE),
        ("Tài chính", "Lập hóa đơn, tự tính VAT 8%, sinh mã VietQR đúng số tiền", True, C.GREEN),
        ("Quản trị", "Báo cáo doanh thu – công nợ, nhật ký kiểm toán, ca làm, lương", False, C.AMBER),
    ]
    cw = Inches(3.92)
    ch = Inches(2.64)
    gx = Inches(0.235)
    gy = Inches(0.28)
    f_groups = []
    for i, (t, d, is_new, acc) in enumerate(features):
        col = i % 3
        row = i // 3
        x = MARGIN_X + col * (cw + gx)
        y = Inches(1.16) + row * (ch + gy)
        card, shps = add_card_with_accent(slide, x, y, cw, ch, accent=acc, accent_side="top")
        badge = None
        if is_new:
            badge = add_pill(slide, x + cw - Inches(1.00), y + Inches(0.24), Inches(0.78), Inches(0.34), "Mới", fill=C.GREEN_SOFT, text_color=C.GREEN, line=C.GREEN, font_pt=13.0)
        tb = add_text_box(
            slide,
            x + Inches(0.24),
            y + Inches(0.24),
            cw - Inches(0.48),
            ch - Inches(0.42),
            f"{t}\n{d}",
            font_pt=22.0,
            color=acc,
            bold=True,
            margin=0.0,
        )
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(14)
        for r in p2.runs:
            r.font.size = Pt(19.0)
            r.font.bold = False
            r.font.color.rgb = C.TEXT
        f_groups.append(spids_of(shps, badge, tb))

    set_notes(
        slide,
        "Tính năng (≈0:40). Sáu nhóm tính năng phục vụ năm vai trò. Ba tính năng gắn nhãn Mới được bổ sung ở giai đoạn cuối: "
        "chụp ảnh hiện trạng trực tiếp bằng camera, thuế VAT 8% tự tính và mã VietQR khi thu tiền. "
        "Danh sách đầy đủ theo vai trò ở Bảng 2.12 của báo cáo. 12",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[f_groups[0] + f_groups[1] + f_groups[2], f_groups[3] + f_groups[4] + f_groups[5]])


# ---------------------------------------------------------------------------
# Slide 13: Công nghệ sử dụng
# ---------------------------------------------------------------------------
def build_s13(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Công nghệ sử dụng", active_part="Phần 2", slide_num_label="13 / 20")

    cols = [
        ("Giao diện", C.BLUE_MID, ["React 19", "TypeScript", "Vite", "TanStack Query"]),
        ("Máy chủ", C.GREEN, ["Java 21", "Spring Boot 4", "Spring Security", "JPA, Flyway"]),
        ("Dữ liệu – định danh", C.PURPLE, ["MySQL 8.4", "Keycloak 26", "PostgreSQL 16"]),
        ("Kiểm thử – công cụ", C.AMBER, ["JUnit 5", "Vitest", "Git, GitHub", "Postman"]),
    ]
    cw = Inches(2.88)
    gap = Inches(0.235)
    c_groups = []
    for i, (hdr, acc, items) in enumerate(cols):
        x = MARGIN_X + i * (cw + gap)
        card, shps = add_card_with_accent(slide, x, Inches(1.22), cw, Inches(5.48), accent=acc, accent_side="top")
        hdr_pill = add_pill(slide, x + Inches(0.20), Inches(1.48), cw - Inches(0.40), Inches(0.54), hdr, fill=acc, text_color=C.WHITE, font_pt=18.5)
        grp = spids_of(shps, hdr_pill)
        for j, it in enumerate(items):
            iy = Inches(2.28) + j * Inches(1.02)
            chip = add_rect(slide, x + Inches(0.22), iy, cw - Inches(0.44), Inches(0.80), fill=C.BG_LIGHT, line=C.BORDER, rounded=True, radius=0.14)
            tf = chip.text_frame
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            set_first_para(tf, it, font_pt=20.0, color=C.TEXT, bold=True, align=PP_ALIGN.CENTER)
            grp.extend(spids_of(chip))
        c_groups.append(grp)

    set_notes(
        slide,
        "Công nghệ (≈0:30). Giao diện dùng React và TypeScript; máy chủ dùng Java 21 với Spring Boot 4; "
        "dữ liệu nghiệp vụ trên MySQL, định danh bằng Keycloak với PostgreSQL. Kiểm thử bằng JUnit và Vitest, "
        "quản lý mã nguồn bằng Git và GitHub. Nhóm chọn các công nghệ phổ biến, tài liệu đầy đủ và phù hợp kiến thức của nhóm. 13",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=c_groups, group_step_ms=110)


# ---------------------------------------------------------------------------
# Slide 14: Demo hệ thống (Hero Dark Navy — clean 5-step timeline, NO prep/USB box)
# ---------------------------------------------------------------------------
def build_s14(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C.NAVY)

    # Top accent stripe & progress pills
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.06), fill=C.CYAN, line=None)
    parts = ["Phần 1", "Phần 2", "Demo", "Phần 3"]
    pill_w = Inches(0.84)
    gap = Inches(0.08)
    start_x = SLIDE_W - MARGIN_X - (len(parts) * pill_w + (len(parts) - 1) * gap)
    for idx, label in enumerate(parts):
        is_cur = label == "Demo"
        add_pill(
            slide,
            start_x + idx * (pill_w + gap),
            Inches(0.32),
            pill_w,
            Inches(0.30),
            label,
            fill=C.CYAN if is_cur else C.NAVY_CARD,
            text_color=C.NAVY if is_cur else C.SLATE_LIGHT,
            line=C.CYAN if is_cur else C.NAVY_LIGHT,
            font_pt=11.0,
            bold=is_cur,
        )

    title = add_text_box(
        slide,
        MARGIN_X,
        Inches(0.30),
        Inches(8.0),
        Inches(0.60),
        "Demo trực tiếp hệ thống AutoGarage",
        font_pt=32.0,
        color=C.WHITE,
        bold=True,
        margin=0.0,
    )
    sub = add_text_box(
        slide,
        MARGIN_X,
        Inches(0.95),
        Inches(10.0),
        Inches(0.45),
        "Kịch bản vận hành khép kín 5 bước trên trình duyệt · Thời lượng 3–5 phút",
        font_pt=19.0,
        color=C.CYAN,
        bold=False,
        margin=0.0,
    )

    demo_steps = [
        ("01", "Lễ tân", "Tiếp nhận xe", "Tạo phiếu và chụp ảnh hiện trạng trực tiếp", "Camera"),
        ("02", "Lễ tân", "Lập báo giá", "Thêm hạng mục, hệ thống tự tính VAT 8%", "VAT 8%"),
        ("03", "Khách hàng", "Duyệt báo giá", "Chọn đồng ý hoặc từ chối từng dòng hạng mục", "Duyệt dòng"),
        ("04", "Lễ tân", "Lập hóa đơn", "Chốt các dòng được duyệt thành hóa đơn", "Hóa đơn"),
        ("05", "Lễ tân + KH", "Thu tiền VietQR", "Sinh mã QR đúng số tiền để quét thanh toán", "VietQR"),
    ]
    cw = Inches(2.22)
    gx = Inches(0.28)
    s_groups = []
    for i, (num, role, st, sd, tag) in enumerate(demo_steps):
        x = MARGIN_X + i * (cw + gx)
        card = add_rect(
            slide,
            x,
            Inches(1.82),
            cw,
            Inches(4.45),
            fill=C.NAVY_CARD,
            line=C.CYAN if i in (0, 4) else C.NAVY_LIGHT,
            line_pt=1.5 if i in (0, 4) else 1.0,
            rounded=True,
            radius=0.06,
        )
        circ = add_circle(
            slide,
            x + Inches(0.76),
            Inches(2.08),
            Inches(0.70),
            fill=C.CYAN if i in (0, 4) else C.BLUE_MID,
            text=num,
            text_color=C.NAVY if i in (0, 4) else C.WHITE,
            font_pt=22.0,
        )
        r_pill = add_pill(
            slide,
            x + Inches(0.32),
            Inches(2.96),
            cw - Inches(0.64),
            Inches(0.36),
            role,
            fill=C.NAVY,
            text_color=C.CYAN,
            line=C.CYAN,
            font_pt=13.5,
        )
        tb = add_text_box(
            slide,
            x + Inches(0.14),
            Inches(3.48),
            cw - Inches(0.28),
            Inches(1.90),
            f"{st}\n{sd}",
            font_pt=20.0,
            color=C.WHITE,
            bold=True,
            align=PP_ALIGN.CENTER,
            margin=0.0,
        )
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(10)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.SLATE_LIGHT
        t_pill = add_pill(
            slide,
            x + Inches(0.41),
            Inches(5.65),
            cw - Inches(0.82),
            Inches(0.38),
            tag,
            fill=C.GREEN_SOFT if i in (0, 1, 4) else C.BLUE_SOFT,
            text_color=C.GREEN if i in (0, 1, 4) else C.BLUE,
            font_pt=14.0,
        )
        grp = spids_of(card, circ, r_pill, tb, t_pill)
        if i < len(demo_steps) - 1:
            arr = add_arrow_badge(slide, x + cw, Inches(3.60), gx, Inches(0.60), text="→", color=C.CYAN, font_pt=22.0)
            grp.extend(spids_of(arr))
        s_groups.append(grp)

    add_text_box(slide, MARGIN_X, Inches(7.05), Inches(5.0), Inches(0.30), "AutoGarage · Nhóm 13 – Lớp 65CNTT", font_pt=11.0, color=C.SLATE_LIGHT, margin=0.0)
    add_text_box(slide, SLIDE_W - MARGIN_X - Inches(1.2), Inches(7.05), Inches(1.2), Inches(0.30), "14 / 20", font_pt=11.0, color=C.CYAN, bold=True, align=PP_ALIGN.RIGHT, margin=0.0)

    set_notes(
        slide,
        "Demo (3–5 phút). Chuyển sang trình duyệt và đi đúng năm bước: (1) tiếp nhận xe và chụp ảnh hiện trạng; "
        "(2) lập báo giá, chỉ ra dòng VAT 8%; (3) đăng nhập vai khách để duyệt từng dòng; (4) lập hóa đơn; "
        "(5) mở form thu tiền và cho thầy quét mã VietQR (không cần chuyển tiền). "
        "Chuẩn bị trước buổi demo: tài khoản lễ tân và khách hàng, một hóa đơn còn nợ, điện thoại có ứng dụng ngân hàng. "
        "Phương án dự phòng nếu demo lỗi: chuyển ngay sang bộ ảnh chụp màn hình 5 bước, đoạn quay màn hình 2–3 phút hoặc bản PDF của bộ slide. 14",
    )
    add_transition(slide, "push_left")
    add_animations(slide, auto_groups=[spids_of(title, sub)] + s_groups, group_step_ms=95)


# ---------------------------------------------------------------------------
# Slide 15: Đối chiếu với 11 mục tiêu
# ---------------------------------------------------------------------------
def build_s15(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Đối chiếu với 11 mục tiêu", active_part="Phần 3", slide_num_label="15 / 20")

    # Left KPI summary cards
    c1, shps1 = add_card_with_accent(slide, MARGIN_X, Inches(1.18), Inches(3.50), Inches(2.65), fill=C.GREEN_SOFT, border=C.GREEN, accent=C.GREEN, accent_side="left")
    tf1 = c1.text_frame
    tf1.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf1.margin_left = Inches(0.28)
    set_first_para(tf1, "8 / 11", font_pt=52.0, color=C.GREEN, bold=True)
    append_para(tf1, "mục tiêu đạt đầy đủ", font_pt=21.0, color=C.TEXT, bold=True, space_before_pt=6.0)

    c2, shps2 = add_card_with_accent(slide, MARGIN_X, Inches(4.08), Inches(3.50), Inches(2.65), fill=C.AMBER_SOFT, border=C.AMBER, accent=C.AMBER, accent_side="left")
    tf2 = c2.text_frame
    tf2.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf2.margin_left = Inches(0.28)
    set_first_para(tf2, "3 / 11", font_pt=52.0, color=C.AMBER, bold=True)
    append_para(tf2, "mục tiêu đạt một phần", font_pt=21.0, color=C.TEXT, bold=True, space_before_pt=6.0)

    # Right 11 objective tiles (3x4 grid)
    mts = [
        ("MT1", "Bảo mật", True),
        ("MT2", "Khách, xe", True),
        ("MT3", "Lịch hẹn", True),
        ("MT4", "Báo giá", True),
        ("MT5", "Thi công, QC", True),
        ("MT6", "Kho phụ tùng", True),
        ("MT7", "Hóa đơn, thuế", True),
        ("MT8", "Bảo hành, TB", False),
        ("MT9", "Ca làm, lương", True),
        ("MT10", "Báo cáo, nhật ký", False),
        ("MT11", "Chất lượng PM", False),
    ]
    gx_start = MARGIN_X + Inches(3.82)
    tw = Inches(2.64)
    th = Inches(1.22)
    gx = Inches(0.24)
    gy = Inches(0.22)
    tile_groups = []
    for i, (code, name, full) in enumerate(mts):
        col = i % 3
        row = i // 3
        x = gx_start + col * (tw + gx)
        y = Inches(1.18) + row * (th + gy)
        bg = C.GREEN_SOFT if full else C.AMBER_SOFT
        fg = C.GREEN if full else C.AMBER
        card, shps = add_card_with_accent(slide, x, y, tw, th, fill=bg, border=fg, accent=fg, accent_side="top", shadow=False)
        tf = card.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.18)
        set_first_para(tf, f"{code} · {'Đạt' if full else 'Một phần'}", font_pt=16.5, color=fg, bold=True)
        append_para(tf, name, font_pt=19.0, color=C.TEXT, bold=True, space_before_pt=4.0)
        tile_groups.append(spids_of(shps))

    set_notes(
        slide,
        "Đối chiếu mục tiêu (≈0:45). Tám trên mười một mục tiêu đạt đầy đủ. Ba mục tiêu đạt một phần là bảo hành – thông báo "
        "(chưa gửi email, SMS thật), báo cáo – nhật ký (một số thao tác chưa ghi nhật ký) và chất lượng phần mềm "
        "(chưa có kiểm thử tự động khi đẩy mã). Phần thiếu chủ yếu là tích hợp bên ngoài, không thuộc nghiệp vụ cốt lõi. 15",
    )
    add_transition(slide, "push_left")
    add_animations(
        slide,
        auto_groups=[
            spids_of(shps1, shps2),
            sum(tile_groups[:6], []),
            sum(tile_groups[6:], []),
        ],
    )


# ---------------------------------------------------------------------------
# Slide 16: Những gì đã làm được (ON CLICK 2 nhịp)
# ---------------------------------------------------------------------------
def build_s16(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Những gì đã làm được", active_part="Phần 3", slide_num_label="16 / 20")

    kpis = [
        ("17", "phân hệ nghiệp vụ"),
        ("196", "dịch vụ REST"),
        ("35", "bảng dữ liệu"),
        ("~30", "màn hình giao diện"),
    ]
    kw = Inches(2.88)
    kgap = Inches(0.235)
    kpi_spids = []
    for i, (num, lbl) in enumerate(kpis):
        x = MARGIN_X + i * (kw + kgap)
        card, shps = add_card_with_accent(slide, x, Inches(1.14), kw, Inches(1.30), fill=C.BLUE_SOFT, border=C.BLUE_MID, accent=C.BLUE, accent_side="top")
        tf = card.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        set_first_para(tf, num, font_pt=38.0, color=C.BLUE, bold=True, align=PP_ALIGN.CENTER)
        append_para(tf, lbl, font_pt=18.0, color=C.TEXT, bold=True, align=PP_ALIGN.CENTER, space_before_pt=2.0)
        kpi_spids.extend(spids_of(shps))

    # Headers for Before -> After
    hdr_b = add_pill(slide, MARGIN_X, Inches(2.66), Inches(5.78), Inches(0.36), "Trước khi khắc phục", fill=C.RED_SOFT, text_color=C.RED, font_pt=14.0)
    hdr_a = add_pill(slide, MARGIN_X + Inches(6.45), Inches(2.66), Inches(5.78), Inches(0.36), "Sau khi hoàn thiện", fill=C.GREEN_SOFT, text_color=C.GREEN, font_pt=14.0)

    comparisons = [
        ("Thu tiền đồng thời sinh trùng mã", "Khóa ở đầu giao dịch, 6 luồng không trùng"),
        ("Thuế nhập tay, ứng dụng tính 0%", "VAT 8% tự tính trên tiền sau chiết khấu"),
        ("Thu tiền chuyển khoản thủ công", "Mã VietQR đúng số tiền, đúng nội dung"),
        ("Chỉ chọn ảnh có sẵn từ máy", "Chụp ảnh hiện trạng trực tiếp bằng camera"),
    ]
    row_groups = []
    ry0 = Inches(3.16)
    rh = Inches(0.82)
    rgap = Inches(0.13)
    for i, (bef, aft) in enumerate(comparisons):
        y = ry0 + i * (rh + rgap)
        c_b = add_rect(slide, MARGIN_X, y, Inches(5.78), rh, fill=C.RED_SOFT, line=C.RED, line_pt=1.0, rounded=True, radius=0.08)
        tf_b = c_b.text_frame
        tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_b.margin_left = Inches(0.20)
        set_first_para(tf_b, bef, font_pt=19.0, color=C.RED, bold=True)

        arr = add_arrow_badge(slide, MARGIN_X + Inches(5.84), y, Inches(0.55), rh, text="→", color=C.GREEN, font_pt=22.0)

        c_a = add_rect(slide, MARGIN_X + Inches(6.45), y, Inches(5.78), rh, fill=C.GREEN_SOFT, line=C.GREEN, line_pt=1.0, rounded=True, radius=0.08)
        tf_a = c_a.text_frame
        tf_a.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_a.margin_left = Inches(0.20)
        set_first_para(tf_a, aft, font_pt=19.0, color=C.GREEN, bold=True)

        row_groups.append(spids_of(c_b, arr, c_a))

    set_notes(
        slide,
        "Đã làm được (≈1:00). Sản phẩm có 17 phân hệ, 196 dịch vụ REST, 35 bảng dữ liệu và khoảng 30 màn hình. "
        "Bốn giải pháp tiêu biểu theo kiểu trước – sau: lỗi trùng mã khi thu tiền đồng thời được tái hiện bằng kiểm thử "
        "và sửa bằng cách khóa ở đầu giao dịch; thuế chuyển từ nhập tay sang VAT 8% tự tính; thu tiền có mã VietQR; ảnh hiện trạng chụp trực tiếp bằng camera. 16",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[kpi_spids + spids_of(hdr_b, hdr_a)],
        click_groups=[
            row_groups[0] + row_groups[1],
            row_groups[2] + row_groups[3],
        ],
    )


# ---------------------------------------------------------------------------
# Slide 17: Kết quả kiểm thử
# ---------------------------------------------------------------------------
def build_s17(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kết quả kiểm thử", active_part="Phần 3", slide_num_label="17 / 20")

    cards = [
        ("644 / 644", "Ca kiểm thử phía máy chủ đạt", "100% pass (đơn vị, tích hợp, đồng thời)", C.GREEN),
        ("206 / 206", "Ca kiểm thử giao diện đạt", "100% pass các luồng giao diện chính", C.GREEN),
        ("38", "Kịch bản nghiệm thu theo use case", "Kiểm chứng end-to-end 5 vai trò", C.BLUE),
    ]
    cw = Inches(3.92)
    gap = Inches(0.235)
    t_groups = []
    for i, (num, title_txt, sub_txt, acc) in enumerate(cards):
        x = MARGIN_X + i * (cw + gap)
        card, shps = add_card_with_accent(slide, x, Inches(1.42), cw, Inches(3.45), accent=acc, accent_side="top")
        n_box = add_text_box(slide, x + Inches(0.20), Inches(1.75), cw - Inches(0.40), Inches(0.95), num, font_pt=44.0, color=acc, bold=True, align=PP_ALIGN.CENTER, margin=0.0)
        bar_bg = add_rect(slide, x + Inches(0.40), Inches(2.85), cw - Inches(0.80), Inches(0.14), fill=C.GREEN_SOFT if acc == C.GREEN else C.BLUE_SOFT, line=None, rounded=True, radius=0.4)
        bar_fg = add_rect(slide, x + Inches(0.40), Inches(2.85), cw - Inches(0.80), Inches(0.14), fill=acc, line=None, rounded=True, radius=0.4)
        t_box = add_text_box(slide, x + Inches(0.22), Inches(3.22), cw - Inches(0.44), Inches(1.45), f"{title_txt}\n{sub_txt}", font_pt=20.5, color=C.TEXT, bold=True, align=PP_ALIGN.CENTER, margin=0.0)
        p2 = t_box.text_frame.paragraphs[1]
        p2.space_before = Pt(8)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        t_groups.append(spids_of(shps, n_box, bar_bg, bar_fg, t_box))

    banner, b_shps = add_card_with_accent(slide, MARGIN_X, Inches(5.26), CONTENT_W, Inches(1.30), fill=C.BLUE_SOFT, border=C.BLUE_MID, accent=C.BLUE, accent_side="left")
    tf_b = banner.text_frame
    tf_b.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_b.margin_left = Inches(0.28)
    set_first_para(tf_b, "Kiểm thử tích hợp chạy trên cơ sở dữ liệu MySQL thật (không dùng dữ liệu giả lập)", font_pt=20.0, color=C.BLUE, bold=True)
    append_para(tf_b, "Giúp phát hiện và xác minh triệt để các lỗi khóa bản ghi khi nhiều luồng thao tác đồng thời.", font_pt=18.5, color=C.TEXT, space_before_pt=6.0)

    set_notes(
        slide,
        "Kiểm thử (≈0:30). Toàn bộ 644 ca kiểm thử phía máy chủ và 206 ca phía giao diện đều đạt. "
        "Kiểm thử tích hợp chạy trên MySQL thật chứ không dùng CSDL giả lập, vì nhiều lỗi khóa dữ liệu chỉ lộ ra trên CSDL thật. "
        "Ngoài ra có 38 kịch bản nghiệm thu thủ công ứng với 38 use case. 17",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=t_groups + [spids_of(b_shps)], group_step_ms=110)


# ---------------------------------------------------------------------------
# Slide 18: Hạn chế và hướng phát triển
# ---------------------------------------------------------------------------
def build_s18(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Hạn chế và hướng phát triển", active_part="Phần 3", slide_num_label="18 / 20")

    # Left: Limitations
    l_hdr = add_pill(slide, MARGIN_X, Inches(1.12), Inches(5.92), Inches(0.42), "Hạn chế chưa làm được", fill=C.RED_SOFT, text_color=C.RED, line=C.RED, font_pt=16.0)
    lims = [
        "Chưa gửi email, SMS; chưa xác thực email khi đăng ký",
        "Chưa tự động đối soát tiền chuyển khoản ngân hàng",
        "Chỉ áp dụng một mức thuế; chưa có hóa đơn điện tử",
        "Chưa tự động chạy kiểm thử khi đẩy mã, sao lưu, giám sát",
    ]
    l_spids = spids_of(l_hdr)
    for i, txt in enumerate(lims):
        y = Inches(1.70) + i * Inches(1.26)
        card, shps = add_card_with_accent(slide, MARGIN_X, y, Inches(5.92), Inches(1.08), fill=C.RED_SOFT, border=C.RED, accent=C.RED, accent_side="left")
        tf = card.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.24)
        tf.margin_right = Inches(0.16)
        set_first_para(tf, txt, font_pt=19.0, color=C.TEXT, bold=True)
        l_spids.extend(spids_of(shps))

    # Right: Roadmap
    rx = MARGIN_X + Inches(6.31)
    r_hdr = add_pill(slide, rx, Inches(1.12), Inches(5.92), Inches(0.42), "Hướng phát triển 3 chặng", fill=C.BLUE_SOFT, text_color=C.BLUE, line=C.BLUE, font_pt=16.0)
    roadmap = [
        ("01", "Ngắn hạn · 1–2 tuần", "Kiểm tra trực tiếp trên thiết bị thật; chuẩn hóa dữ liệu mẫu sạch", C.GREEN),
        ("02", "Trung hạn · 1–2 tháng", "Gửi email, xác thực tài khoản; kiểm thử tự động và sao lưu định kỳ", C.BLUE),
        ("03", "Dài hạn · 3–6 tháng", "Tự đối soát VietQR; phát triển ứng dụng di động; mở rộng nhiều chi nhánh", C.BLUE_MID),
    ]
    r_spids = spids_of(r_hdr)
    for i, (num, term, desc, acc) in enumerate(roadmap):
        y = Inches(1.70) + i * Inches(1.70)
        card, shps = add_card_with_accent(slide, rx, y, Inches(5.92), Inches(1.50), accent=acc, accent_side="left")
        circ = add_circle(slide, rx + Inches(0.24), y + Inches(0.45), Inches(0.58), fill=acc, text=num, font_pt=18.0)
        tb = add_text_box(slide, rx + Inches(0.98), y + Inches(0.18), Inches(4.76), Inches(1.16), f"{term}\n{desc}", font_pt=19.5, color=acc, bold=True, valign=MSO_ANCHOR.MIDDLE, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(6)
        for r in p2.runs:
            r.font.size = Pt(18.5)
            r.font.bold = False
            r.font.color.rgb = C.TEXT
        r_spids.extend(spids_of(shps, circ, tb))

    set_notes(
        slide,
        "Hạn chế và hướng phát triển (≈1:00). Nhóm trình bày thẳng các hạn chế: chưa gửi email, SMS; "
        "chưa tự đối soát tiền chuyển khoản; chỉ một mức thuế, chưa có hóa đơn điện tử; chưa có hạ tầng vận hành như "
        "kiểm thử tự động, sao lưu, giám sát. Lộ trình: ngắn hạn kiểm tra trên thiết bị thật; trung hạn bổ sung email "
        "và kiểm thử tự động; dài hạn tự đối soát VietQR, ứng dụng di động và nhiều chi nhánh. 18",
    )
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[l_spids, r_spids], group_step_ms=160)


# ---------------------------------------------------------------------------
# Slide 19: Kết luận
# ---------------------------------------------------------------------------
def build_s19(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Kết luận", active_part=None, slide_num_label="19 / 20")

    pillars = [
        ("01", "Số hóa trọn vòng đời xe", "Từ đặt lịch hẹn, tiếp nhận, báo giá, thi công đến bàn giao và bảo hành cho 5 vai trò trên một nguồn dữ liệu.", C.BLUE),
        ("02", "Quy tắc nghiệp vụ chặt chẽ", "Duyệt từng dòng báo giá, chốt dữ liệu chỉ đọc theo giai đoạn và bảo đảm không trùng mã giao dịch ở máy chủ.", C.GREEN),
        ("03", "Bài học kỹ thuật cốt lõi", "Đặt khóa dữ liệu đúng chỗ khi đồng thời, tách riêng định danh khỏi nghiệp vụ và kiểm thử trên CSDL thật.", C.BLUE_MID),
    ]
    cw = Inches(3.92)
    gap = Inches(0.235)
    p_groups = []
    for i, (num, t, d, acc) in enumerate(pillars):
        x = MARGIN_X + i * (cw + gap)
        card, shps = add_card_with_accent(slide, x, Inches(1.40), cw, Inches(5.12), accent=acc, accent_side="top")
        n_box = add_text_box(slide, x + Inches(0.28), Inches(1.75), Inches(1.40), Inches(0.85), num, font_pt=46.0, color=acc, bold=True, margin=0.0)
        tb = add_text_box(slide, x + Inches(0.28), Inches(2.78), cw - Inches(0.56), Inches(3.40), f"{t}\n{d}", font_pt=23.0, color=C.TEXT, bold=True, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(14)
        for r in p2.runs:
            r.font.size = Pt(19.5)
            r.font.bold = False
            r.font.color.rgb = C.MUTED
        p_groups.append(spids_of(shps, n_box, tb))

    set_notes(
        slide,
        "Kết luận (≈0:40). Nhóm đã xây dựng được hệ thống số hóa trọn vòng đời chiếc xe tại gara. "
        "Các quy tắc nghiệp vụ quan trọng đều được bảo đảm ở máy chủ. Qua đề tài, nhóm học được cách đặt khóa dữ liệu "
        "đúng chỗ khi nhiều người thao tác cùng lúc, lợi ích của việc tách phần định danh và giá trị của kiểm thử trên CSDL thật. 19",
    )
    add_transition(slide, "push_left")
    add_animations(slide, auto_groups=p_groups, group_step_ms=130)


# ---------------------------------------------------------------------------
# Slide 20: Cảm ơn và hỏi đáp (Hero Dark Navy)
# ---------------------------------------------------------------------------
def build_s20(prs: Presentation, logo_path: Path) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C.NAVY)
    add_rect(slide, Inches(9.55), 0, Inches(3.783), SLIDE_H, fill=C.NAVY_CARD, line=None)

    t1 = add_text_box(
        slide,
        Inches(0.75),
        Inches(1.85),
        Inches(8.3),
        Inches(1.45),
        "Cảm ơn thầy và các bạn\nđã lắng nghe!",
        font_pt=42.0,
        color=C.WHITE,
        bold=True,
        line_spacing=1.15,
        margin=0.0,
    )
    line = add_rect(slide, Inches(0.75), Inches(3.55), Inches(2.0), Inches(0.07), fill=C.CYAN, line=None, rounded=True, radius=0.4)
    t2 = add_text_box(
        slide,
        Inches(0.75),
        Inches(3.88),
        Inches(8.2),
        Inches(0.65),
        "Xin mời thầy và các bạn đặt câu hỏi",
        font_pt=24.0,
        color=C.CYAN,
        bold=True,
        margin=0.0,
    )
    t3 = add_text_box(
        slide,
        Inches(0.75),
        Inches(5.45),
        Inches(8.2),
        Inches(0.80),
        "Nhóm 13 – Lớp 65CNTT · Trường Đại học Thủy lợi\nAutoGarage · Chuyên đề công nghệ thông tin",
        font_pt=18.0,
        color=C.SLATE_LIGHT,
        line_spacing=1.35,
        margin=0.0,
    )

    logo_card = add_rect(
        slide,
        Inches(9.75),
        Inches(1.55),
        Inches(3.05),
        Inches(4.35),
        fill=C.WHITE,
        line=C.CYAN,
        line_pt=1.5,
        rounded=True,
        radius=0.08,
        shadow=True,
    )
    pic, _ = add_picture_fit(slide, str(logo_path), Inches(9.95), Inches(1.80), Inches(2.65), Inches(3.85))

    set_notes(
        slide,
        "Cảm ơn (≈0:10). Nhóm xin cảm ơn thầy và các bạn đã lắng nghe, xin mời đặt câu hỏi. "
        "Các slide dự phòng phía sau dùng khi được hỏi về Use Case phân hệ, ERD chi tiết, xử lý đồng thời, "
        "phân quyền và các câu hỏi thường gặp. 20",
    )
    add_transition(slide, "push_left")
    add_animations(slide, auto_groups=[spids_of(t1, line, t2, t3), spids_of(logo_card, pic)])


# ---------------------------------------------------------------------------
# Slides 21–25 & 27: Diagram backup slides
# ---------------------------------------------------------------------------
def build_diagram_backup(
    prs: Presentation,
    *,
    title: str,
    backup_tag: str,
    slide_num_label: str,
    fig_caption: str,
    img_path: Path,
    note: str,
) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, title, active_part=None, slide_num_label=slide_num_label, fig_caption=fig_caption, backup_tag=backup_tag)

    img_card = add_rect(slide, MARGIN_X, Inches(1.08), CONTENT_W, Inches(5.80), fill=C.WHITE, line=C.BORDER, rounded=True, radius=0.04, shadow=True)
    pic, _ = add_picture_fit(slide, str(img_path), MARGIN_X + Inches(0.16), Inches(1.16), CONTENT_W - Inches(0.32), Inches(5.64))

    set_notes(slide, note)
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[spids_of(img_card, pic)])


# ---------------------------------------------------------------------------
# Slide 26: Dự phòng P3 — Xử lý thao tác đồng thời (ON CLICK 2 nhịp)
# ---------------------------------------------------------------------------
def build_s26(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Xử lý thao tác đồng thời", active_part=None, slide_num_label="P3", backup_tag="Dự phòng · P3")

    # Row 1: Concurrent actors
    a_card, a_shps = add_card_with_accent(slide, MARGIN_X, Inches(1.18), Inches(3.25), Inches(1.15), accent=C.BLUE, accent_side="left")
    set_first_para(a_card.text_frame, "Lễ tân A thu tiền", font_pt=20.0, color=C.BLUE, bold=True, align=PP_ALIGN.CENTER)
    a_card.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    b_card, b_shps = add_card_with_accent(slide, MARGIN_X, Inches(2.55), Inches(3.25), Inches(1.15), accent=C.BLUE_MID, accent_side="left")
    set_first_para(b_card.text_frame, "Lễ tân B thu tiền cùng lúc", font_pt=20.0, color=C.BLUE_MID, bold=True, align=PP_ALIGN.CENTER)
    b_card.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE

    arr1 = add_arrow_badge(slide, MARGIN_X + Inches(3.32), Inches(1.90), Inches(0.60), Inches(1.05), text="→", color=C.BLUE, font_pt=26.0)

    # Row 1 Center: Lock mechanism
    lock_card, lock_shps = add_card_with_accent(slide, MARGIN_X + Inches(3.96), Inches(1.24), Inches(4.06), Inches(2.40), fill=C.BLUE_SOFT, border=C.BLUE, accent=C.BLUE, accent_side="top")
    tf_lk = lock_card.text_frame
    tf_lk.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_lk.margin_left = Inches(0.20)
    tf_lk.margin_right = Inches(0.20)
    set_first_para(tf_lk, "Khóa dòng sinh mã ngay câu đầu giao dịch", font_pt=20.0, color=C.BLUE, bold=True, align=PP_ALIGN.CENTER)
    append_para(tf_lk, "Tránh đọc ảnh chụp dữ liệu cũ ở mức cô lập mặc định của MySQL", font_pt=18.0, color=C.TEXT, align=PP_ALIGN.CENTER, space_before_pt=10.0)

    arr2 = add_arrow_badge(slide, MARGIN_X + Inches(8.08), Inches(1.90), Inches(0.56), Inches(1.05), text="→", color=C.GREEN, font_pt=26.0)

    # Row 1 Right: Outcome
    res_card, res_shps = add_card_with_accent(slide, MARGIN_X + Inches(8.70), Inches(1.24), Inches(3.53), Inches(2.40), fill=C.GREEN_SOFT, border=C.GREEN, accent=C.GREEN, accent_side="top")
    tf_rs = res_card.text_frame
    tf_rs.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_rs.margin_left = Inches(0.16)
    tf_rs.margin_right = Inches(0.16)
    set_first_para(tf_rs, "Không trùng mã", font_pt=22.0, color=C.GREEN, bold=True, align=PP_ALIGN.CENTER)
    append_para(tf_rs, "A nhận …-0001\nB chờ, rồi nhận …-0002", font_pt=18.5, color=C.TEXT, bold=True, align=PP_ALIGN.CENTER, space_before_pt=10.0)

    # Row 2: 4 protection layers
    layers = [
        ("Khóa bi quan", "Khóa bản ghi tại điểm tranh chấp"),
        ("Khóa lạc quan", "Kiểm tra cột phiên bản bản ghi"),
        ("Ràng buộc duy nhất", "Khóa cứng trùng lặp ở tầng CSDL"),
        ("Khóa yêu cầu", "Bấm hai lần liên tiếp không tạo trùng"),
    ]
    lw = Inches(2.88)
    lgap = Inches(0.235)
    l_spids = []
    for i, (lt, ld) in enumerate(layers):
        x = MARGIN_X + i * (lw + lgap)
        card, shps = add_card_with_accent(slide, x, Inches(4.25), lw, Inches(2.38), accent=C.BLUE_MID, accent_side="top")
        tb = add_text_box(slide, x + Inches(0.18), Inches(4.52), lw - Inches(0.36), Inches(1.90), f"{lt}\n{ld}", font_pt=20.0, color=C.BLUE, bold=True, align=PP_ALIGN.CENTER, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(10)
        for r in p2.runs:
            r.font.size = Pt(18.5)
            r.font.bold = False
            r.font.color.rgb = C.TEXT
        l_spids.extend(spids_of(shps, tb))

    set_notes(
        slide,
        "Dự phòng P3. MySQL mặc định REPEATABLE READ: nếu giao dịch đọc dữ liệu trước rồi mới lấy khóa, "
        "sau khi chờ khóa nó vẫn thấy ảnh chụp cũ nên có thể sinh trùng mã. Vì vậy khóa phải là câu lệnh đầu tiên. "
        "Kết hợp thêm khóa lạc quan cho dữ liệu ít tranh chấp, ràng buộc duy nhất ở CSDL và khóa yêu cầu chống bấm hai lần. 26",
    )
    add_transition(slide, "fade")
    add_animations(
        slide,
        auto_groups=[spids_of(a_shps, b_shps)],
        click_groups=[
            spids_of(arr1, lock_shps, arr2, res_shps),
            l_spids,
        ],
    )


# ---------------------------------------------------------------------------
# Slide 28: Dự phòng P5 — 11 mục tiêu cụ thể (table)
# ---------------------------------------------------------------------------
def build_s28(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "11 mục tiêu cụ thể", active_part=None, slide_num_label="P5", backup_tag="Dự phòng · P5")

    rows_data = [
        ("MT1", "Xác thực, phân quyền", "Phiên cũ hết hiệu lực ngay khi khóa tài khoản / đổi vai trò"),
        ("MT2", "Khách, xe, lịch sử", "Biển số không trùng, tra cứu toàn bộ lịch sử sửa chữa xe"),
        ("MT3", "Lịch hẹn, tiếp nhận", "Không xếp trùng khoang kể cả đặt lịch đồng thời"),
        ("MT4", "Báo giá", "Khách duyệt từng dòng; chỉ dòng được duyệt mới thi công"),
        ("MT5", "Thi công, QC", "Bấm giờ theo phiên làm việc; QC không đạt thì làm lại"),
        ("MT6", "Kho phụ tùng", "Đủ chứng từ nhập/xuất/trả, tồn kho không âm"),
        ("MT7", "Hóa đơn, thuế, thanh toán", "VAT 8% tự tính, mã giao dịch không trùng, mã VietQR"),
        ("MT8", "Bảo hành, thông báo", "Sổ bảo hành tự tạo khi bàn giao xe"),
        ("MT9", "Ca làm, lương", "Quản lý ca làm, kỳ lương và hoa hồng theo phiếu"),
        ("MT10", "Báo cáo, kiểm toán", "Báo cáo doanh thu – công nợ theo kỳ, nhật ký thao tác"),
        ("MT11", "Chất lượng phần mềm", "Kiểm thử tự động trên cơ sở dữ liệu thật"),
    ]

    tbl_shape = slide.shapes.add_table(len(rows_data) + 1, 3, MARGIN_X, Inches(1.12), CONTENT_W, Inches(5.76))
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.35)
    tbl.columns[1].width = Inches(3.75)
    tbl.columns[2].width = CONTENT_W - Inches(5.10)

    headers = ["Mã", "Mục tiêu", "Tiêu chí nghiệm thu chính"]
    for c_idx, h_txt in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C.BLUE
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame
        tf.margin_left = Inches(0.12)
        tf.margin_right = Inches(0.12)
        tf.margin_top = tf.margin_bottom = Inches(0.04)
        set_first_para(tf, h_txt, font_pt=15.0, color=C.WHITE, bold=True, align=PP_ALIGN.CENTER if c_idx == 0 else PP_ALIGN.LEFT)

    for r_idx, (code, name, crit) in enumerate(rows_data, start=1):
        bg = C.WHITE if r_idx % 2 == 1 else C.BG_LIGHT
        for c_idx, val in enumerate((code, name, crit)):
            cell = tbl.cell(r_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.margin_left = Inches(0.12)
            tf.margin_right = Inches(0.12)
            tf.margin_top = tf.margin_bottom = Inches(0.02)
            set_first_para(
                tf,
                val,
                font_pt=14.5,
                color=C.BLUE if c_idx == 0 else C.TEXT,
                bold=(c_idx < 2),
                align=PP_ALIGN.CENTER if c_idx == 0 else PP_ALIGN.LEFT,
            )

    set_notes(slide, "Dự phòng P5. Danh sách đủ 11 mục tiêu cụ thể và tiêu chí, như Bảng 1.2 trong báo cáo. 28")
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[spids_of(tbl_shape)])


# ---------------------------------------------------------------------------
# Slide 29: Dự phòng P6 — Câu hỏi thường gặp
# ---------------------------------------------------------------------------
def build_s29(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_chrome(slide, "Câu hỏi thường gặp", active_part=None, slide_num_label="P6", backup_tag="Dự phòng · P6")

    faqs = [
        ("Vì sao dùng Keycloak?", "Không tự lưu mật khẩu; có sẵn chính sách mật khẩu, khóa tài khoản và cấp JWT RS256."),
        ("Vì sao MySQL, không phải PostgreSQL?", "Nhóm quen MySQL; đáp ứng tốt ràng buộc duy nhất, khóa dòng và xử lý giao dịch."),
        ("Thu tiền đồng thời xử lý ra sao?", "Khóa dòng sinh mã ngay đầu giao dịch; đã kiểm thử đồng thời 6 luồng không trùng."),
        ("Mã QR có tự đối soát không?", "Chưa. Lễ tân xác nhận tiền về; tự đối soát ngân hàng nằm trong kế hoạch dài hạn."),
        ("Chứng từ cũ thuế 10% thì sao?", "Mức thuế lưu kèm từng chứng từ; chứng từ cũ giữ nguyên số liệu không bị ảnh hưởng."),
        ("Khách tự đăng ký có trùng hồ sơ?", "Lễ tân nối tài khoản vào hồ sơ xe cũ; xác thực email sẽ bổ sung ở giai đoạn sau."),
    ]
    cw = Inches(3.92)
    ch = Inches(2.64)
    gx = Inches(0.235)
    gy = Inches(0.28)
    q_groups = []
    for i, (q, a) in enumerate(faqs):
        col = i % 3
        row = i // 3
        x = MARGIN_X + col * (cw + gx)
        y = Inches(1.16) + row * (ch + gy)
        card, shps = add_card_with_accent(slide, x, y, cw, ch, accent=C.BLUE if i != 3 else C.RED, accent_side="top")
        tb = add_text_box(slide, x + Inches(0.22), y + Inches(0.26), cw - Inches(0.44), ch - Inches(0.44), f"{q}\n{a}", font_pt=19.5, color=C.BLUE if i != 3 else C.RED, bold=True, margin=0.0)
        p2 = tb.text_frame.paragraphs[1]
        p2.space_before = Pt(12)
        for r in p2.runs:
            r.font.size = Pt(18.0)
            r.font.bold = False
            r.font.color.rgb = C.TEXT
        q_groups.append(spids_of(shps, tb))

    set_notes(slide, "Dự phòng P6. Câu trả lời ngắn cho các câu hỏi thầy hay hỏi; trả lời nhất quán với báo cáo, nói thẳng các điểm chưa làm. 29")
    add_transition(slide, "fade")
    add_animations(slide, auto_groups=[q_groups[0] + q_groups[1] + q_groups[2], q_groups[3] + q_groups[4] + q_groups[5]])


def main() -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        logo_path = extract_logo(tmp)
        erd_crop_path, crop_norm = create_erd_center_crop(tmp)

        build_s01(prs, logo_path)
        build_s02(prs)
        build_s03(prs)
        build_s04(prs)
        build_s05(prs)
        build_s06(prs)
        build_s07(prs)
        build_s08(prs)
        build_s09(prs)
        build_s10(prs, erd_crop_path, crop_norm)
        build_s11(prs)
        build_s12(prs)
        build_s13(prs)
        build_s14(prs)
        build_s15(prs)
        build_s16(prs)
        build_s17(prs)
        build_s18(prs)
        build_s19(prs)
        build_s20(prs, logo_path)

        # Backup slides P1-P6 (Slides 21-29)
        build_diagram_backup(
            prs,
            title="Use Case: báo giá và thi công",
            backup_tag="Dự phòng · P1",
            slide_num_label="P1",
            fig_caption="Hình 2.5 – Báo cáo",
            img_path=IMG_DIR / "uc-03-bao-gia.png",
            note="Dự phòng P1. Use Case phân hệ báo giá và thi công; use case 'Tính VAT theo mức cấu hình' được include vào lập báo giá. 21",
        )
        build_diagram_backup(
            prs,
            title="Use Case: QC, hóa đơn, bàn giao",
            backup_tag="Dự phòng · P1",
            slide_num_label="P1",
            fig_caption="Hình 2.7 – Báo cáo",
            img_path=IMG_DIR / "uc-05-tai-chinh.png",
            note="Dự phòng P1. Use Case phân hệ tài chính; 'Tạo mã VietQR' mở rộng (extend) use case ghi nhận thanh toán. 22",
        )
        build_diagram_backup(
            prs,
            title="ERD chi tiết: báo giá, công việc",
            backup_tag="Dự phòng · P2",
            slide_num_label="P2",
            fig_caption="Hình 2.16 – Báo cáo",
            img_path=IMG_DIR / "erd-chen-4.png",
            note="Dự phòng P2. Báo giá gồm nhiều hạng mục; mỗi hạng mục được duyệt sinh tối đa một công việc; công việc được phân công và bấm giờ theo phiên. 23",
        )
        build_diagram_backup(
            prs,
            title="ERD chi tiết: kho phụ tùng",
            backup_tag="Dự phòng · P2",
            slide_num_label="P2",
            fig_caption="Hình 2.17 – Báo cáo",
            img_path=IMG_DIR / "erd-chen-5.png",
            note="Dự phòng P2. Mỗi dòng chứng từ kho khi ghi sổ sinh đúng một dòng sổ kho; tồn kho không âm. 24",
        )
        build_diagram_backup(
            prs,
            title="ERD chi tiết: hóa đơn, bảo hành",
            backup_tag="Dự phòng · P2",
            slide_num_label="P2",
            fig_caption="Hình 2.18 – Báo cáo",
            img_path=IMG_DIR / "erd-chen-6.png",
            note="Dự phòng P2. Hóa đơn có nhiều phiếu thu; sổ bảo hành sinh từ từng dòng hóa đơn khi bàn giao. 25",
        )
        build_s26(prs)
        build_diagram_backup(
            prs,
            title="Đăng nhập và kiểm tra quyền",
            backup_tag="Dự phòng · P4",
            slide_num_label="P4",
            fig_caption="Hình 2.11 – Báo cáo (bản mới)",
            img_path=IMG_DIR / "h3-dang-nhap.png",
            note=(
                "Dự phòng P4. Pha 1: trình duyệt xác thực trực tiếp với Keycloak (mật khẩu không đi qua máy chủ ứng dụng) "
                "và nhận JWT ký RS256; phiên làm việc được bảo vệ qua cookie HttpOnly, SameSite=Strict. "
                "Pha 2: khi trình duyệt gọi API kèm Bearer JWT, máy chủ tự tải khóa công khai JWKS một chiều từ Keycloak, "
                "kiểm tra chữ ký, hạn dùng và đối chiếu tài khoản đang hoạt động, đúng phiên bản quyền trên MySQL. 27"
            ),
        )
        build_s28(prs)
        build_s29(prs)

        prs.save(str(OUT_PPTX))
    print(f"Generated {len(prs.slides)} slides -> {OUT_PPTX}")


if __name__ == "__main__":
    main()
