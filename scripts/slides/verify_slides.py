"""Automated verification for Slide_BTL_AutoGarage.pptx and exported PDF."""

from __future__ import annotations

import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import pymupdf
from PIL import Image

PPTX_PATH = Path(r"C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pptx")
PDF_PATH = Path(r"C:\Users\mrdoanh\Downloads\Slide_BTL_AutoGarage.pdf")

EXPECTED_ON_CLICK = {3, 8, 10, 16, 26}
FORBIDDEN = [
    r"\bdocker\b",
    r"\bcontainer\b",
    r"\blocalhost\b",
    r"\.md\b",
    r"/auth/login",
    r"password\s+grant",
    r"@PreAuthorize",
]
EXPECTED_IMG_DIMS = {
    6: [(1821, 1636)],
    7: [(1272, 1087)],
    9: [(4389, 2199)],
    10: [(5483, 3443)],  # plus crop
    11: [(2218, 1148)],
    21: [(1272, 1212)],
    22: [(1272, 963)],
    23: [(2694, 2901)],
    24: [(3556, 1639)],
    25: [(3573, 2261)],
    27: [(4389, 3399)],
}

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
}


def export_pdf_via_powerpoint() -> None:
    """Export PPTX to PDF using Microsoft PowerPoint COM to validate XML & produce exact PDF."""
    ps_script = f"""
$ErrorActionPreference = 'Stop'
$pp = New-Object -ComObject PowerPoint.Application
try {{
    $pres = $pp.Presentations.Open('{PPTX_PATH}', $true, $false, $false)
    try {{
        $pres.SaveAs('{PDF_PATH}', 32)
    }} finally {{
        $pres.Close()
    }}
}} finally {{
    $pp.Quit()
    [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pp) | Out-Null
}}
"""
    subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], check=True)


def verify() -> list[str]:
    errors: list[str] = []
    if not PPTX_PATH.exists():
        return [f"Missing {PPTX_PATH}"]

    with zipfile.ZipFile(PPTX_PATH) as z:
        slides = sorted(
            [n for n in z.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)],
            key=lambda s: int(re.search(r"(\d+)", s).group(1)),
        )
        if len(slides) != 29:
            errors.append(f"Expected 29 slides, found {len(slides)}")

        on_click_slides: set[int] = set()
        fonts: set[str] = set()

        for idx, spath in enumerate(slides, start=1):
            root = ET.fromstring(z.read(spath))
            tags = [c.tag.split("}")[-1] for c in root]
            if "transition" not in tags:
                errors.append(f"S{idx:02d}: missing <p:transition>")
            if "timing" not in tags:
                errors.append(f"S{idx:02d}: missing <p:timing>")
            if "transition" in tags and "timing" in tags and tags.index("transition") > tags.index("timing"):
                errors.append(f"S{idx:02d}: <p:transition> after <p:timing>")
            if "timing" in tags and "extLst" in tags and tags.index("timing") > tags.index("extLst"):
                errors.append(f"S{idx:02d}: <p:timing> after <p:extLst>")

            # Check unique cTn ids
            ctn_ids = [c.attrib["id"] for c in root.findall(".//p:cTn", NS) if "id" in c.attrib]
            if len(ctn_ids) != len(set(ctn_ids)):
                errors.append(f"S{idx:02d}: duplicate p:cTn id")

            # Check On-Click steps inside mainSeq
            main_seq = root.find(".//p:cTn[@nodeType='mainSeq']/p:childTnLst", NS)
            click_cnt = 0
            if main_seq is not None:
                for step in main_seq.findall("p:par", NS):
                    cond = step.find("p:cTn/p:stCondLst/p:cond", NS)
                    if cond is not None and cond.attrib.get("delay") == "indefinite":
                        click_cnt += 1
            if click_cnt > 0:
                on_click_slides.add(idx)

            # Check fonts & forbidden terms
            slide_text = " ".join(t.text or "" for t in root.findall(".//a:t", NS))
            for f in root.findall(".//a:latin", NS):
                fonts.add(f.attrib.get("typeface", ""))

            # Speaker notes
            npath = f"ppt/notesSlides/notesSlide{idx}.xml"
            note_text = ""
            if npath not in z.namelist():
                errors.append(f"S{idx:02d}: missing speaker notes")
            else:
                nroot = ET.fromstring(z.read(npath))
                note_text = " ".join(t.text or "" for t in nroot.findall(".//a:t", NS)).strip()
                if len(note_text) < 20:
                    errors.append(f"S{idx:02d}: speaker note too short")

            combined = f"{slide_text}\n{note_text}"
            for pat in FORBIDDEN:
                if re.search(pat, combined, re.I):
                    errors.append(f"S{idx:02d}: forbidden pattern {pat!r} found")

            # Check minimum readable body font size (excluding header pills/footer/caption/S04 ribbon/S28 table)
            for sp in root.findall(".//p:sp", NS):
                txt = "".join(t.text or "" for t in sp.findall(".//a:t", NS)).strip()
                if not txt:
                    continue
                if txt in {"Phần 1", "Phần 2", "Demo", "Phần 3", "AutoGarage · Nhóm 13 – Lớp 65CNTT"}:
                    continue
                if txt.startswith("Hình ") or txt.startswith("Dự phòng") or re.fullmatch(r"\d+\s*/\s*20|P\d+", txt):
                    continue
                szs = [int(r.attrib["sz"]) / 100 for r in sp.findall(".//a:rPr", NS) if "sz" in r.attrib]
                if not szs:
                    continue
                min_sz = min(szs)
                # S01 header/footer/badge and S04 lifecycle ribbon and pill tags are allowed 13-17pt
                if min_sz < 13.0:
                    errors.append(f"S{idx:02d}: very small font {min_sz}pt on '{txt[:40]}'")

            # Check expected high-res diagram dimensions
            if idx in EXPECTED_IMG_DIMS:
                rels = spath.replace("ppt/slides/", "ppt/slides/_rels/") + ".rels"
                dims: list[tuple[int, int]] = []
                if rels in z.namelist():
                    for rel in ET.fromstring(z.read(rels)):
                        tgt = rel.attrib.get("Target", "")
                        if "../media/" in tgt:
                            mp = "ppt/media/" + tgt.split("../media/")[1]
                            with Image.open(io.BytesIO(z.read(mp))) as im:
                                dims.append(im.size)
                for req_dim in EXPECTED_IMG_DIMS[idx]:
                    if req_dim not in dims:
                        errors.append(f"S{idx:02d}: expected image dim {req_dim}, got {dims}")

        if on_click_slides != EXPECTED_ON_CLICK:
            errors.append(f"On-click slides mismatch: expected {sorted(EXPECTED_ON_CLICK)}, got {sorted(on_click_slides)}")
        if fonts - {"Segoe UI"}:
            errors.append(f"Unexpected fonts found: {fonts}")

    if not PDF_PATH.exists():
        errors.append(f"Missing PDF {PDF_PATH}")
    else:
        doc = pymupdf.open(PDF_PATH)
        if len(doc) != 29:
            errors.append(f"PDF page count expected 29, got {len(doc)}")
        doc.close()

    return errors


def render_pages(out_dir: Path) -> None:
    """Render all 29 PDF pages to PNG for visual inspection."""
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF_PATH)
    for i, page in enumerate(doc, start=1):
        pix = page.get_pixmap(dpi=130)
        pix.save(out_dir / f"slide_{i:02d}.png")
    doc.close()
    print(f"Rendered {29} pages -> {out_dir}")


if __name__ == "__main__":
    if "--export" in sys.argv:
        export_pdf_via_powerpoint()
    errs = verify()
    if "--render" in sys.argv:
        idx = sys.argv.index("--render")
        render_dir = Path(sys.argv[idx + 1])
        render_pages(render_dir)
    if errs:
        print("FAILED:")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print("ALL CHECKS PASSED (29 slides, 29 transitions, 29 animations, 5 On-Click slides, Segoe UI, 0 forbidden terms, latest high-res images, 29-page PDF)")
