from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    KeepTogether,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "Die_Chen_CV.pdf"
TEMP_OUTPUT = OUTPUT.with_suffix(".build.pdf")

FOREST = colors.HexColor("#21483A")
PLUM = colors.HexColor("#7C4D62")
INK = colors.HexColor("#202724")
MUTED = colors.HexColor("#5B625E")
LINE = colors.HexColor("#D8D0C4")


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CVName", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=25, leading=28, textColor=FOREST, alignment=TA_LEFT, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="CVSubtitle", parent=styles["Normal"], fontName="Helvetica",
    fontSize=9.2, leading=13, textColor=MUTED, spaceAfter=0,
))
styles.add(ParagraphStyle(
    name="CVSection", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=10.2, leading=13, textColor=PLUM, spaceBefore=10, spaceAfter=5,
    uppercase=True, tracking=1.1,
))
styles.add(ParagraphStyle(
    name="CVHeading", parent=styles["Heading3"], fontName="Helvetica-Bold",
    fontSize=9.35, leading=12, textColor=INK, spaceAfter=1.5,
))
styles.add(ParagraphStyle(
    name="CVBody", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=8.55, leading=11.4, textColor=INK, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="CVSmall", parent=styles["BodyText"], fontName="Helvetica",
    fontSize=7.8, leading=10.4, textColor=MUTED, spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="CVDate", parent=styles["BodyText"], fontName="Helvetica-Bold",
    fontSize=7.9, leading=10.5, textColor=PLUM, alignment=TA_RIGHT,
))


def link(label: str, url: str) -> str:
    return f'<link href="{url}" color="#21483A"><u>{label}</u></link>'


def section(title: str):
    return [Paragraph(title.upper(), styles["CVSection"]), HRFlowable(width="100%", thickness=0.6, color=LINE, spaceAfter=5)]


def dated_entry(title: str, subtitle: str, date: str, detail: str = ""):
    body = [Paragraph(title, styles["CVHeading"]), Paragraph(subtitle, styles["CVSmall"])]
    if detail:
        body.append(Paragraph(detail, styles["CVBody"]))
    table = Table(
        [[body, Paragraph(date, styles["CVDate"])]],
        colWidths=[145 * mm, 31 * mm],
        hAlign="LEFT",
    )
    table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return KeepTogether([table, Spacer(1, 2)])


def publication(title: str, authors: str, venue: str, role: str, url_label: str, url: str, award: str = ""):
    parts = [
        Paragraph(title, styles["CVHeading"]),
        Paragraph(authors, styles["CVSmall"]),
        Paragraph(f"<b>{venue}</b> | {role} | {link(url_label, url)}", styles["CVBody"]),
    ]
    if award:
        parts.append(Paragraph(f"<font color='#7C4D62'><b>{award}</b></font>", styles["CVBody"]))
    return KeepTogether(parts + [Spacer(1, 3)])


def draw_page(canvas, doc):
    canvas.saveState()
    canvas.setTitle("Die Chen - Curriculum Vitae")
    canvas.setAuthor("Die Chen")
    canvas.setCreator("")
    canvas.setSubject("")
    canvas.setFillColor(MUTED)
    canvas.setFont("Helvetica", 7.2)
    canvas.drawString(18 * mm, 10 * mm, "Die Chen - Curriculum Vitae")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def build():
    doc = BaseDocTemplate(
        str(TEMP_OUTPUT), pagesize=A4,
        leftMargin=18 * mm, rightMargin=18 * mm,
        topMargin=16 * mm, bottomMargin=17 * mm,
        title="Die Chen - Curriculum Vitae", author="Die Chen",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="content")
    doc.addPageTemplates([PageTemplate(id="cv", frames=[frame], onPage=draw_page)])

    story = [
        Paragraph("Die Chen", styles["CVName"]),
        Paragraph(
            "PhD Student in Computer Science | National University of Singapore<br/>"
            f"{link('daphnechen@u.nus.edu', 'mailto:daphnechen@u.nus.edu')}  ·  "
            f"{link('cd22104.github.io', 'https://cd22104.github.io/')}  ·  "
            f"{link('Scholar', 'https://scholar.google.com/citations?hl=zh-CN&user=9qu72-cAAAAJ')}  ·  "
            f"{link('github.com/CD22104', 'https://github.com/CD22104')}",
            styles["CVSubtitle"],
        ),
        Spacer(1, 5),
    ]

    story += section("Research Interests")
    story.append(Paragraph(
        "Agent Safety; trustworthy AI; safe and controllable generative AI; text-to-image diffusion models.",
        styles["CVBody"],
    ))

    story += section("Education")
    story.extend([
        dated_entry(
            "National University of Singapore", "PhD Student in Computer Science", "Aug 2026 - Present",
            f"School of Computing, Department of Computer Science | Advisor: {link('Prof. Bingsheng He', 'https://www.comp.nus.edu.sg/~hebs/index.html')}",
        ),
        dated_entry(
            "East China Normal University", "Master of Engineering in Big Data Technology and Engineering", "Sep 2023 - Jun 2026",
            "Advisor: Prof. Cen Chen<br/><b>Selected awards:</b> National Scholarship; Outstanding Graduate of Shanghai; Best Student Paper Award, The Web Conference",
        ),
    ])

    story += section("Selected Publications")
    story.extend([
        publication(
            "Growth Inhibitors for Suppressing Inappropriate Image Concepts in Diffusion Models",
            "<b>Die Chen</b>, Zhiwen Li, Mingyuan Fan, Cen Chen, Wenmeng Zhou, Yanhao Wang, Yaliang Li",
            "ICLR 2025 Poster", "First Author", "Paper", "https://proceedings.iclr.cc/paper_files/paper/2025/hash/c48dcd605cfb17d5b4f94ce106a915f7-Abstract-Conference.html",
        ),
        publication(
            "Comprehensive Assessment and Analysis for NSFW Content Erasure in Text-to-Image Diffusion Models",
            "<b>Die Chen</b>, Zhiwen Li, Cen Chen, Yuexiang Xie, Xiaodan Li, Jinyan Ye, Yingda Chen, Yaliang Li",
            "NeurIPS 2025 Datasets and Benchmarks Track Poster", "First Author", "Paper", "https://neurips.cc/virtual/2025/loc/san-diego/poster/121540",
        ),
        publication(
            "AttriCtrl: A Generalizable Framework for Controlling Semantic Attribute Intensity in Diffusion Models",
            "<b>Die Chen</b>, Zhongjie Duan, Zhiwen Li, Cen Chen, Daoyuan Chen, Yaliang Li, Yingda Chen",
            "ICLR 2026 Poster", "First Author", "Paper", "https://proceedings.iclr.cc/paper_files/paper/2026/hash/065d979b1f599f66e8293cc33ee29708-Abstract-Conference.html",
        ),
        publication(
            "Responsible Diffusion Models via Constraining Text Embeddings within Safe Regions",
            "Zhiwen Li, <b>Die Chen</b>, Mingyuan Fan, Cen Chen, Yaliang Li, Yanhao Wang, Wenmeng Zhou",
            "The Web Conference 2025, Oral", "Second Author", "Paper", "https://dl.acm.org/doi/abs/10.1145/3696410.3714912",
            "Best Student Paper Award",
        ),
    ])

    story += section("Professional Experience")
    story.append(dated_entry(
        "Alibaba Group - Tongyi Lab", "Research Intern | Controllable Text-to-Image Generation", "Mar 2025 - Sep 2025",
        "Worked on AttriCtrl for continuous semantic attribute intensity control in diffusion models and contributed to its integration into DiffSynth.",
    ))

    doc.build(story)

    reader = PdfReader(str(TEMP_OUTPUT))
    writer = PdfWriter()
    writer.append_pages_from_reader(reader)
    writer.metadata = None
    writer.add_metadata({"/Title": "Die Chen – Curriculum Vitae", "/Author": "Die Chen"})
    with OUTPUT.open("wb") as handle:
        writer.write(handle)
    TEMP_OUTPUT.unlink()


if __name__ == "__main__":
    build()
