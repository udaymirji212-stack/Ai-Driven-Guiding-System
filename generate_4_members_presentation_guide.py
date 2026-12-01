import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    KeepTogether,
    HRFlowable,
)
from reportlab.pdfgen import canvas


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_header_footer(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_header_footer(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header (pages > 1)
        if self._pageNumber > 1:
            self.drawString(54, 750, "BuildMind AI — 4-Member Project Responsibility & Presentation Guide")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 742, letter[0] - 54, 742)

        # Footer (all pages)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 54, 36, page_text)
        self.drawString(54, 36, "Academic Project Presentation Document • BuildMind (Req2Code Platform)")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 48, letter[0] - 54, 48)
        self.restoreState()


def generate_pdf(filename="BuildMind_4_Members_Project_Guide.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    styles = getSampleStyleSheet()

    # Custom Palette
    c_primary = colors.HexColor("#0F172A")    # Slate 900
    c_accent = colors.HexColor("#4F46E5")     # Indigo 600
    c_emerald = colors.HexColor("#059669")    # Emerald 600
    c_dark = colors.HexColor("#1E293B")       # Slate 800
    c_muted = colors.HexColor("#475569")      # Slate 600
    c_light_bg = colors.HexColor("#F8FAFC")   # Slate 50
    c_border = colors.HexColor("#E2E8F0")     # Slate 200

    # Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=c_primary,
        alignment=0,
        spaceAfter=6,
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_accent,
        spaceAfter=14,
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=c_primary,
        spaceBefore=12,
        spaceAfter=6,
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=15,
        textColor=c_accent,
        spaceBefore=8,
        spaceAfter=4,
    )

    body_style = ParagraphStyle(
        'BodyTextCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=c_dark,
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_dark,
        leftIndent=14,
        spaceAfter=3,
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=colors.white,
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=c_primary,
    )

    table_cell_text = ParagraphStyle(
        'TableCellText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=c_dark,
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=c_dark,
    )

    story = []

    # Title Banner
    story.append(Paragraph("BuildMind: AI Requirement-to-Code Platform", title_style))
    story.append(Paragraph("4-Member Project Division, Responsibility Matrix & Presentation Guide", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceBefore=0, spaceAfter=12))

    # Executive Overview
    story.append(Paragraph("<b>Project Overview:</b> BuildMind is an end-to-end intelligent software engineering platform that automatically converts natural-language business requirements into IEEE-830 compliant Software Requirements Specifications (SRS), multi-tier system architecture diagrams, normalized database DDL schemas, fully compilable FastAPI + React 18 full-stack codebases, and runnable automated Pytest test suites.", body_style))
    story.append(Spacer(1, 8))

    # Master Table (User Format)
    story.append(Paragraph("1. Master Team Responsibility Matrix", h1_style))
    
    table_data = [
        [
            Paragraph("Member / Role", table_header_style),
            Paragraph("Suggested Responsibility", table_header_style),
            Paragraph("Primary Modules & Deliverables", table_header_style)
        ],
        [
            Paragraph("<b>Member 1</b><br/>Project Lead & Requirement Analyst", table_cell_text),
            Paragraph("<b>Introduction, problem statement and objectives; participate in the initial project demonstration.</b>", table_cell_text),
            Paragraph("• Problem Statement & Project Scope<br/>• User Roles & User Stories<br/>• Functional/Non-Functional Reqs<br/>• Live Requirement Ingestion Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 2</b><br/>System Architect & SRS Lead", table_cell_text),
            Paragraph("<b>Existing/proposed system, architecture and methodology; demonstrate the relevant project module.</b>", table_cell_text),
            Paragraph("• Existing vs. Proposed System<br/>• IEEE-830 SRS Document Engine<br/>• C4 & 3D Spatial Architecture<br/>• Live Architecture Flow Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 3</b><br/>Full-Stack & Engine Developer", table_cell_text),
            Paragraph("<b>Technologies, implementation and major modules; demonstrate the relevant technical functionality.</b>", table_cell_text),
            Paragraph("• Full-Stack Technology Stack<br/>• Domain Analyzer & Synthesizer<br/>• Code Generation Engine<br/>• Monaco Workspace IDE Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 4</b><br/>QA, Testing & Validation Lead", table_cell_text),
            Paragraph("<b>Working project demonstration, results/testing, conclusion and future scope.</b>", table_cell_text),
            Paragraph("• End-to-End System Demo<br/>• Automated Pytest Suite & Review<br/>• Project Zip / Docker Export<br/>• Conclusion & Future Enhancements", table_cell_text)
        ],
    ]

    t = Table(table_data, colWidths=[1.6 * inch, 3.1 * inch, 2.3 * inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_light_bg]),
    ]))
    story.append(t)
    story.append(Spacer(1, 14))

    # MEMBER 1 BREAKDOWN
    story.append(Paragraph("2. Detailed Member Presentations & Demo Scripts", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.5, color=c_border, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph("👤 Member 1: Project Lead & Requirements Analyst", h2_style))
    story.append(Paragraph("<b>Responsibility:</b> Introduction, problem statement and objectives; participate in the initial project demonstration.", call_style := ParagraphStyle('call', parent=body_style, textColor=c_emerald, fontName='Helvetica-Bold')))
    story.append(Paragraph("<b>Presentation Topics & Key Talking Points:</b>", body_style))
    story.append(Paragraph("• <b>Introduction:</b> Software development currently faces severe communication latency between non-technical business founders and engineering teams. Scaffolding standard multi-tier apps takes weeks of manual work.", bullet_style))
    story.append(Paragraph("• <b>Problem Statement:</b> Lack of formal specifications leads to scope creep, unvalidated architectural designs, schema mismatches, and fragmented development environments.", bullet_style))
    story.append(Paragraph("• <b>Objectives:</b> (1) Automate requirement extraction into structured functional & non-functional requirements. (2) Standardize specifications into IEEE-830 SRS docs. (3) Generate full-stack runnable software in under 60 seconds.", bullet_style))
    story.append(Paragraph("<b>Live Demo Steps:</b> Open the Landing Page at <code>http://localhost:5173</code>, create a new project with a business idea (e.g. <i>FinPulse AI</i> or <i>MediCare AI</i>), click 'Analyze Requirements', and show the generated Functional Requirements (FR-01..04), User Roles, and User Stories.", bullet_style))
    story.append(Spacer(1, 10))

    # MEMBER 2 BREAKDOWN
    story.append(Paragraph("👤 Member 2: System Architect & SRS Lead", h2_style))
    story.append(Paragraph("<b>Responsibility:</b> Existing/proposed system, architecture and methodology; demonstrate the relevant project module.", call_style))
    story.append(Paragraph("<b>Presentation Topics & Key Talking Points:</b>", body_style))
    story.append(Paragraph("• <b>Existing vs. Proposed:</b> Existing tools (Jira, Draw.io, manual scaffolding) are disconnected. BuildMind unifies the entire SDLC pipeline with state-machine progression and intermediate JSON validation.", bullet_style))
    story.append(Paragraph("• <b>System Architecture:</b> Decoupled Layered Micro-modular Architecture comprising a Presentation Client (React 18 + TS), Ingress API Gateway (FastAPI), Persistence Store (SQLAlchemy ORM), and AI Engine.", bullet_style))
    story.append(Paragraph("• <b>Visual Architecture Engine:</b> Interactive 2D ReactFlow node-edge topology mapping data flows + 3D WebGL spatial model for deep architectural visualization.", bullet_style))
    story.append(Paragraph("<b>Live Demo Steps:</b> Advance to the <b>SRS Stage</b> to display the synthesized IEEE-830 markdown document. Then advance to the <b>Architecture Stage</b> to show the interactive C4 diagrams, component inspection drawers, and 3D scene.", bullet_style))
    story.append(Spacer(1, 10))

    # Page Break for clean formatting
    story.append(PageBreak())

    # MEMBER 3 BREAKDOWN
    story.append(Paragraph("👤 Member 3: Full-Stack & Engine Developer", h2_style))
    story.append(Paragraph("<b>Responsibility:</b> Technologies, implementation and major modules; demonstrate the relevant technical functionality.", call_style))
    story.append(Paragraph("<b>Presentation Topics & Key Talking Points:</b>", body_style))
    story.append(Paragraph("• <b>Technology Stack:</b> Frontend: React 18, TypeScript, Vite, Tailwind CSS, Monaco Editor. Backend: Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2.0, Uvicorn, Docker Compose.", bullet_style))
    story.append(Paragraph("• <b>Domain Analyzer & Classifier:</b> Multi-domain classifier identifying 9 specialized industries (Fintech, Healthtech, E-commerce, AI/RAG, DevOps, EdTech, Logistics, Real Estate, CRM) + Dynamic Custom Synthesis.", bullet_style))
    story.append(Paragraph("• <b>Frontend UI Synthesizer:</b> Generates rich, distinct, domain-tailored interactive web applications with custom KPI widgets, multi-tab ledgers/catalogs, and creation modals instead of generic placeholder tables.", bullet_style))
    story.append(Paragraph("• <b>Backend Code Engine:</b> Generates production-ready FastAPI REST endpoints, Pydantic validation schemas, database models, Dockerfile, and one-click startup scripts (<code>run.sh</code> / <code>run.bat</code>).", bullet_style))
    story.append(Paragraph("<b>Live Demo Steps:</b> Show the <b>Code Generation Suite</b> containing 35+ synthesized production files. Open the <b>Monaco Workspace IDE</b>, show multi-tab file switching, live code editing with Cmd+S saving, and custom file creation.", bullet_style))
    story.append(Spacer(1, 10))

    # MEMBER 4 BREAKDOWN
    story.append(Paragraph("👤 Member 4: QA, Testing & Validation Lead", h2_style))
    story.append(Paragraph("<b>Responsibility:</b> Working project demonstration, results/testing, conclusion and future scope.", call_style))
    story.append(Paragraph("<b>Presentation Topics & Key Talking Points:</b>", body_style))
    story.append(Paragraph("• <b>Working Project Execution:</b> Show the live generated domain web application running in browser with full interactivity (e.g. Fintech ledger, E-Commerce cart, or Clinical vitals portal).", bullet_style))
    story.append(Paragraph("• <b>Automated Testing Suite:</b> Complete Pytest test suite validating API health endpoints, JWT authentication flows, and full CRUD lifecycle with transactional database rollbacks.", bullet_style))
    story.append(Paragraph("• <b>AI Security & Code Review:</b> Automated security auditor analyzing code quality, OWASP Top 10 vulnerabilities, token hashing, and error handling with actionable recommendations.", bullet_style))
    story.append(Paragraph("• <b>Conclusion & Future Scope:</b> BuildMind accelerates software synthesis from days to seconds. Future work includes WebSocket live execution, cloud auto-deploy (AWS/GCP), and multi-framework support (Next.js, Go, Flutter).", bullet_style))
    story.append(Paragraph("<b>Live Demo Steps:</b> Advance to the <b>AI Review & Testing Stage</b>, trigger live test runner, show test scorecard, and demonstrate the <b>One-Click Zip Export</b> downloading the complete project archive.", bullet_style))
    story.append(Spacer(1, 14))

    # VIVA / Q&A PREPARATION SECTION
    story.append(Paragraph("3. Academic Viva & Examiner Q&A Cheat Sheet", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.5, color=c_border, spaceBefore=2, spaceAfter=8))

    qna_data = [
        ("Member 1 Question", "How do you ensure non-functional requirements (security, latency) are realistic?", "NFRs are mathematically synthesized based on architectural tiers (sub-150ms P95 API response times, Argon2/Bcrypt password hashing, and stateless horizontal container scaling)."),
        ("Member 2 Question", "Why use a layered decoupled architecture instead of monolithic templates?", "Decoupled architecture ensures separation of concerns. Frontend and Backend communicate strictly through strongly-typed REST JSON contracts, allowing independent scaling and containerization."),
        ("Member 3 Question", "How does the platform ensure generated code is unique per requirement?", "The Domain Analyzer extracts business keywords and primary entities, passing them to the Frontend UI Synthesizer, which builds distinct UI themes, custom KPIs, and domain-specific workflows for each requirement."),
        ("Member 4 Question", "How do you validate that the generated backend code actually works without syntax errors?", "The platform includes an automated Pytest test runner with TestClient and in-memory SQLite fixtures that execute real HTTP calls against the generated endpoints to verify 200/201 status codes.")
    ]

    for label, q, a in qna_data:
        story.append(Paragraph(f"<b>Q [{label}]:</b> {q}", ParagraphStyle('q', parent=body_style, fontName='Helvetica-Bold', textColor=c_primary)))
        story.append(Paragraph(f"<b>A:</b> {a}", ParagraphStyle('a', parent=body_style, textColor=c_muted, leftIndent=10)))
        story.append(Spacer(1, 4))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully built: {filename}")


if __name__ == "__main__":
    out_pdf = "/Users/apple/Desktop/project/BuildMind_4_Members_Project_Guide.pdf"
    generate_pdf(out_pdf)
