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
        
        # Header on pages > 1
        if self._pageNumber > 1:
            self.drawString(54, 750, "BuildMind AI — Comprehensive 4-Member Project Presentation & Defense Handbook")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 742, letter[0] - 54, 742)

        # Footer on all pages
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 54, 36, page_text)
        self.drawString(54, 36, "Academic Final Project Documentation • BuildMind (AI Requirement-to-Code Platform)")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 48, letter[0] - 54, 48)
        self.restoreState()


def build_comprehensive_pdf(filename="BuildMind_4_Members_Complete_Presentation_Guide.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    styles = getSampleStyleSheet()

    # Color Palette
    c_primary = colors.HexColor("#0F172A")    # Slate 900
    c_accent = colors.HexColor("#4F46E5")     # Indigo 600
    c_emerald = colors.HexColor("#059669")    # Emerald 600
    c_amber = colors.HexColor("#D97706")      # Amber 600
    c_dark = colors.HexColor("#1E293B")       # Slate 800
    c_muted = colors.HexColor("#475569")      # Slate 600
    c_light_bg = colors.HexColor("#F8FAFC")   # Slate 50
    c_card_bg = colors.HexColor("#F1F5F9")    # Slate 100
    c_border = colors.HexColor("#E2E8F0")     # Slate 200

    # Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=c_primary,
        spaceAfter=4,
    )

    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15,
        textColor=c_accent,
        spaceAfter=12,
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=c_primary,
        spaceBefore=12,
        spaceAfter=6,
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14.5,
        textColor=c_accent,
        spaceBefore=8,
        spaceAfter=4,
    )

    h3_style = ParagraphStyle(
        'Header3',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13.5,
        textColor=c_emerald,
        spaceBefore=6,
        spaceAfter=2,
    )

    body_style = ParagraphStyle(
        'BodyCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_dark,
        spaceAfter=5,
    )

    script_style = ParagraphStyle(
        'ScriptText',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor("#1E293B"),
    )

    bullet_style = ParagraphStyle(
        'BulletCustom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=c_dark,
        leftIndent=12,
        spaceAfter=3,
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=colors.white,
    )

    table_cell_text = ParagraphStyle(
        'TableCellText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=c_dark,
    )

    story = []

    # =========================================================================
    # COVER / HEADER
    # =========================================================================
    story.append(Paragraph("BuildMind: AI Requirement-to-Code Platform", title_style))
    story.append(Paragraph("Complete 4-Member Project Division, Spoken Scripts, Live Demos & Technical Defense Handbook", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=c_accent, spaceBefore=0, spaceAfter=10))

    story.append(Paragraph("<b>Executive Summary:</b> BuildMind is an autonomous software engineering platform that accelerates the Software Development Lifecycle (SDLC). It takes raw, natural language business ideas and compiles them through a 6-stage pipeline into IEEE-830 Software Requirements Specifications (SRS), multi-tier C4 architecture diagrams with 3D WebGL scenes, relational database DDL schemas, domain-tailored full-stack source codebases (FastAPI + React 18 + PostgreSQL/SQLite), an inline Monaco Workspace IDE, and an automated Pytest test suite with an AI security auditor.", body_style))
    story.append(Spacer(1, 8))

    # =========================================================================
    # SECTION 1: MASTER RESPONSIBILITY TABLE
    # =========================================================================
    story.append(Paragraph("1. Master Team Responsibility Division Table", h1_style))
    
    master_table_data = [
        [
            Paragraph("Team Member / Role", table_header_style),
            Paragraph("Suggested Responsibility", table_header_style),
            Paragraph("Project Modules & Technical Deliverables", table_header_style)
        ],
        [
            Paragraph("<b>Member 1</b><br/>Project Lead & Requirement Analyst", table_cell_text),
            Paragraph("<b>Introduction, problem statement and objectives; participate in the initial project demonstration.</b>", table_cell_text),
            Paragraph("• Problem Statement & Project Scope<br/>• User Roles & User Stories<br/>• Functional/Non-Functional Reqs (FR/NFR)<br/>• Live Requirement Ingestion Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 2</b><br/>System Architect & SRS Lead", table_cell_text),
            Paragraph("<b>Existing/proposed system, architecture and methodology; demonstrate the relevant project module.</b>", table_cell_text),
            Paragraph("• Existing vs. Proposed System Analysis<br/>• IEEE-830 SRS Specification Document<br/>• C4 & 3D Spatial Architecture Diagrams<br/>• Live Architecture Flow Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 3</b><br/>Full-Stack & Code Engine Developer", table_cell_text),
            Paragraph("<b>Technologies, implementation and major modules; demonstrate the relevant technical functionality.</b>", table_cell_text),
            Paragraph("• Full-Stack Architecture (FastAPI + React 18)<br/>• Domain Analyzer & Multi-Domain Classifier<br/>• Frontend UI Synthesizer (9 Industries)<br/>• Monaco Workspace IDE Live Demo", table_cell_text)
        ],
        [
            Paragraph("<b>Member 4</b><br/>QA, Testing, Security & Deployment Lead", table_cell_text),
            Paragraph("<b>Working project demonstration, results/testing, conclusion and future scope.</b>", table_cell_text),
            Paragraph("• Live Working Project Execution<br/>• Automated Pytest Testing Suite<br/>• Automated AI Security & Code Review<br/>• Zip Export, Docker & Future Scope", table_cell_text)
        ],
    ]

    t_master = Table(master_table_data, colWidths=[1.6 * inch, 3.1 * inch, 2.3 * inch])
    t_master.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_light_bg]),
    ]))
    story.append(t_master)
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECTION 2: MEMBER 1 FULL BREAKDOWN
    # =========================================================================
    story.append(HRFlowable(width="100%", thickness=0.5, color=c_border, spaceBefore=4, spaceAfter=8))
    story.append(Paragraph("2. Member 1: Project Lead & Requirements Analyst", h1_style))
    story.append(Paragraph("<b>Responsibility:</b> Introduction, problem statement and objectives; participate in the initial project demonstration.", ParagraphStyle('c1', parent=body_style, fontName='Helvetica-Bold', textColor=c_emerald)))

    story.append(Paragraph("A. Spoken Presentation Script", h3_style))
    script_box_1 = [
        [Paragraph("<b>Spoken Script:</b><br/>\"Respected examiners and faculty, welcome to our presentation on <b>BuildMind: AI Requirement-to-Code Platform</b>. In modern software engineering, translating a founder's business idea into a production-ready application requires weeks of communication and boilerplate setup. Our platform eliminates this bottleneck by autonomously turning plain-text ideas into formal IEEE-830 specifications, multi-tier system architectures, normalized database schemas, and fully functional full-stack codebases in under 60 seconds.\"", script_style)]
    ]
    t_s1 = Table(script_box_1, colWidths=[7.0 * inch])
    t_s1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_card_bg),
        ('BOX', (0, 0), (-1, -1), 0.5, c_accent),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_s1)
    story.append(Spacer(1, 4))

    story.append(Paragraph("B. Key Presentation Topics & Concepts", h3_style))
    story.append(Paragraph("• <b>Problem Statement:</b> Ambiguous user requirements, lack of standardized documentation, high initial development costs, and template homogeneity across different business domains.", bullet_style))
    story.append(Paragraph("• <b>Project Objectives:</b> (1) Automate functional (FR) & non-functional (NFR) extraction. (2) Standardize specifications into IEEE-830 documents. (3) Generate full-stack runnable software (FastAPI + React 18). (4) Provide an integrated browser IDE with automated test verification.", bullet_style))
    story.append(Paragraph("• <b>Requirement Elicitation Model:</b> Natural language parsing maps business concepts into user roles (Standard User, Administrator) and user stories with testable acceptance criteria.", bullet_style))

    story.append(Paragraph("C. Step-by-Step Live Demonstration Guide", h3_style))
    story.append(Paragraph("1. Open browser at <code>http://localhost:5173</code> to showcase the landing page.", bullet_style))
    story.append(Paragraph("2. Click <b>'Start Project Now'</b> to navigate to the Project Creation screen.", bullet_style))
    story.append(Paragraph("3. Input project parameters: Name: <i>FinPulse AI</i>, Idea: <i>Intelligent personal wealth & SaaS expense tracker</i>, Stack: <i>FastAPI + React</i>.", bullet_style))
    story.append(Paragraph("4. Click <b>'Analyze Requirements'</b> and walk the examiners through the synthesized Functional Requirements (FR-01 to FR-04) and NFRs (sub-150ms P95 latency, bcrypt password hashing, WCAG accessibility).", bullet_style))

    story.append(Paragraph("D. Viva & Examiner Q&A Defense", h3_style))
    story.append(Paragraph("<b>Q: How are requirements extracted and categorized?</b><br/><b>A:</b> The requirement engine extracts domain entities and maps them into formal functional requirements, persona roles, and IEEE-830 attributes using structured JSON schemas.", bullet_style))
    story.append(Paragraph("<b>Q: How do you guarantee non-functional requirement accuracy?</b><br/><b>A:</b> NFRs are mathematically synthesized based on architectural tiers (sub-150ms P95 latency, Argon2/Bcrypt password hashing, and stateless container scaling).", bullet_style))
    story.append(Spacer(1, 8))

    # =========================================================================
    # SECTION 3: MEMBER 2 FULL BREAKDOWN
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("3. Member 2: System Architect & SRS Lead", h1_style))
    story.append(Paragraph("<b>Responsibility:</b> Existing/proposed system, architecture and methodology; demonstrate the relevant project module.", ParagraphStyle('c2', parent=body_style, fontName='Helvetica-Bold', textColor=c_emerald)))

    story.append(Paragraph("A. Spoken Presentation Script", h3_style))
    script_box_2 = [
        [Paragraph("<b>Spoken Script:</b><br/>\"I will present the architectural foundation of BuildMind. Traditional software engineering relies on disjointed tools like Jira, Draw.io, and manual coding, taking weeks to reach an initial prototype. BuildMind introduces an end-to-end decoupled micro-modular architecture. We compile user requirements into formal IEEE-830 SRS documents, generate C4 node-edge topological models via ReactFlow, and provide 3D WebGL spatial visualizers to inspect component data flows in real time.\"", script_style)]
    ]
    t_s2 = Table(script_box_2, colWidths=[7.0 * inch])
    t_s2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_card_bg),
        ('BOX', (0, 0), (-1, -1), 0.5, c_accent),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_s2)
    story.append(Spacer(1, 4))

    story.append(Paragraph("B. Key Presentation Topics & Concepts", h3_style))
    story.append(Paragraph("• <b>Existing vs. Proposed System:</b> Contrast manual, error-prone waterfall/agile scaffolding with BuildMind's deterministic 6-stage pipeline and intermediate JSON validation.", bullet_style))
    story.append(Paragraph("• <b>IEEE-830 SRS Generation:</b> Automated compilation of Product Scope, User Characteristics, Data Storage Policies, Interface Specifications, and Verification Matrix.", bullet_style))
    story.append(Paragraph("• <b>Decoupled Micro-Modular Architecture:</b> Presentation Tier (React 18), API Ingress Gateway (FastAPI), Persistence Tier (SQLAlchemy ORM + SQLite/PostgreSQL), and AI Service Tier.", bullet_style))
    story.append(Paragraph("• <b>Visual C4 & 3D Spatial Engine:</b> Real-time 2D interactive graphs rendered using ReactFlow, node coordinates, and 3D WebGL spatial component models.", bullet_style))

    story.append(Paragraph("C. Step-by-Step Live Demonstration Guide", h3_style))
    story.append(Paragraph("1. Advance from Requirements to the <b>SRS Stage</b> to display the generated IEEE-830 markdown specification.", bullet_style))
    story.append(Paragraph("2. Advance to the <b>Architecture Stage</b> and interact with the live 2D C4 graph (drag nodes, zoom, inspect flows).", bullet_style))
    story.append(Paragraph("3. Click on the <code>API Gateway</code> node to reveal the slide-out inspection drawer showing responsibilities, data-in, data-out, and technology stack.", bullet_style))
    story.append(Paragraph("4. Switch to the <b>3D Spatial View</b> to showcase the WebGL multi-layer spatial architecture model.", bullet_style))

    story.append(Paragraph("D. Viva & Examiner Q&A Defense", h3_style))
    story.append(Paragraph("<b>Q: Why is a decoupled layered architecture preferred over a monolithic design?</b><br/><b>A:</b> Decoupling ensures separation of concerns. The React frontend and FastAPI backend communicate strictly via typed REST JSON contracts, allowing independent scaling, testing, and containerization.", bullet_style))
    story.append(Paragraph("<b>Q: How is the C4 architecture diagram dynamically generated?</b><br/><b>A:</b> The architecture service extracts system tiers, calculates coordinates `(x, y)`, and connects nodes with animated SVG paths representing HTTP/JSON and ORM wire protocols.", bullet_style))
    story.append(Spacer(1, 8))

    # =========================================================================
    # SECTION 4: MEMBER 3 FULL BREAKDOWN
    # =========================================================================
    story.append(HRFlowable(width="100%", thickness=0.5, color=c_border, spaceBefore=4, spaceAfter=8))
    story.append(Paragraph("4. Member 3: Full-Stack & Code Engine Developer", h1_style))
    story.append(Paragraph("<b>Responsibility:</b> Technologies, implementation and major modules; demonstrate the relevant technical functionality.", ParagraphStyle('c3', parent=body_style, fontName='Helvetica-Bold', textColor=c_emerald)))

    story.append(Paragraph("A. Spoken Presentation Script", h3_style))
    script_box_3 = [
        [Paragraph("<b>Spoken Script:</b><br/>\"I will explain the technology implementation and code synthesis engine. BuildMind uses a modern full-stack architecture: React 18, TypeScript, and Vite on the client, with FastAPI, SQLAlchemy 2.0, and Pydantic v2 on the server. Our core innovation is the <b>DomainAnalyzer</b> and <b>FrontendUISynthesizer</b>. Instead of generic placeholder tables, our system synthesizes 9 distinct, rich domain applications—such as dark emerald wealth portals for Fintech, clinical triage EHR portals for Healthcare, and storefronts with cart drawers for E-Commerce.\"", script_style)]
    ]
    t_s3 = Table(script_box_3, colWidths=[7.0 * inch])
    t_s3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_card_bg),
        ('BOX', (0, 0), (-1, -1), 0.5, c_accent),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_s3)
    story.append(Spacer(1, 4))

    story.append(Paragraph("B. Key Presentation Topics & Concepts", h3_style))
    story.append(Paragraph("• <b>Technology Stack:</b> Frontend: React 18, TypeScript 5.5, Vite 5, Tailwind CSS 3.4, Monaco Editor. Backend: Python 3.12, FastAPI 0.115, SQLAlchemy 2.0, Pydantic v2, Uvicorn, Jose JWT.", bullet_style))
    story.append(Paragraph("• <b>Domain Analyzer & Classifier:</b> Scans keywords across 9 industries (Fintech, Healthtech, E-commerce, AI/RAG, DevOps, EdTech, Logistics, Real Estate, CRM) plus dynamic custom fallback.", bullet_style))
    story.append(Paragraph("• <b>Frontend UI Synthesizer:</b> Generates customized visual themes, real-time KPI metric cards, multi-tab audit ledgers/catalogs, and creation modals tailored to each domain.", bullet_style))
    story.append(Paragraph("• <b>Monaco Workspace IDE:</b> In-browser code editor with multi-tab browsing, syntax highlighting, live Cmd+S file mutation saving, and virtual file tree explorer.", bullet_style))

    story.append(Paragraph("C. Step-by-Step Live Demonstration Guide", h3_style))
    story.append(Paragraph("1. Show the <b>Database & API Stage</b> with normalized PostgreSQL DDL and REST API endpoint schemas.", bullet_style))
    story.append(Paragraph("2. Click <b>'Generate Codebase'</b> to trigger synthesis of 35+ production files categorized by backend, frontend, Docker, and config.", bullet_style))
    story.append(Paragraph("3. Launch the <b>Monaco Workspace IDE</b>, open <code>frontend/src/App.tsx</code> to showcase the synthesized domain code.", bullet_style))
    story.append(Paragraph("4. Open <code>backend/app/main.py</code>, edit a line of code, and press <b>Cmd + S</b> to show real-time file persistence.", bullet_style))

    story.append(Paragraph("D. Viva & Examiner Q&A Defense", h3_style))
    story.append(Paragraph("<b>Q: How does the backend code generator guarantee clean, runnable Python code?</b><br/><b>A:</b> It uses Pydantic v2 validation models, declarative SQLAlchemy ORM models with auto-generated UUID primary keys, and FastAPI dependency injection.", bullet_style))
    story.append(Paragraph("<b>Q: How does the Monaco Editor communicate with the backend?</b><br/><b>A:</b> It connects to our workspace REST API using React Query mutations, saving UTF-8 file content and updating database records asynchronously.", bullet_style))
    story.append(Spacer(1, 8))

    # =========================================================================
    # SECTION 5: MEMBER 4 FULL BREAKDOWN
    # =========================================================================
    story.append(PageBreak())
    story.append(Paragraph("5. Member 4: QA, Testing, Security & Deployment Lead", h1_style))
    story.append(Paragraph("<b>Responsibility:</b> Working project demonstration, results/testing, conclusion and future scope.", ParagraphStyle('c4', parent=body_style, fontName='Helvetica-Bold', textColor=c_emerald)))

    story.append(Paragraph("A. Spoken Presentation Script", h3_style))
    script_box_4 = [
        [Paragraph("<b>Spoken Script:</b><br/>\"I will demonstrate the working project output and validation pipeline. Beyond code generation, BuildMind verifies that the synthesized application actually works. We execute an automated Pytest test suite that tests API health, JWT authentication, and database CRUD operations in an isolated test sandbox. Our AI Code Reviewer inspects code for OWASP Top 10 vulnerabilities. Finally, we package the full project into a runnable zip archive with Docker Compose and one-click startup scripts.\"", script_style)]
    ]
    t_s4 = Table(script_box_4, colWidths=[7.0 * inch])
    t_s4.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), c_card_bg),
        ('BOX', (0, 0), (-1, -1), 0.5, c_accent),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(t_s4)
    story.append(Spacer(1, 4))

    story.append(Paragraph("B. Key Presentation Topics & Concepts", h3_style))
    story.append(Paragraph("• <b>Working Application Demo:</b> Demonstrate the running domain application (e.g. Fintech ledger with balance calculations, E-Commerce cart checkout, or Healthcare vitals monitoring).", bullet_style))
    story.append(Paragraph("• <b>Automated Pytest Testing Suite:</b> Complete test runner executing health checks, user registration/login, and CRUD assertions against an isolated SQLite test database fixture.", bullet_style))
    story.append(Paragraph("• <b>AI Security & Code Review Auditor:</b> Evaluates code quality (score out of 100), OWASP compliance, token signature safety, and suggested inline diff patches.", bullet_style))
    story.append(Paragraph("• <b>Project Export & Containerization:</b> Packages standalone source code into a downloadable <code>.zip</code> file with multi-stage <code>Dockerfile</code> and <code>docker-compose.yml</code>.", bullet_style))
    story.append(Paragraph("• <b>Conclusion & Future Scope:</b> Platform compresses development time from weeks to seconds. Future work: Direct AWS/GCP cloud deployment, WebSocket live dev server, and multi-framework support (Next.js, Go, Flutter).", bullet_style))

    story.append(Paragraph("C. Step-by-Step Live Demonstration Guide", h3_style))
    story.append(Paragraph("1. Advance to the <b>AI Review & Testing Stage</b> to display the quality score (e.g., 94/100) and actionable security review findings.", bullet_style))
    story.append(Paragraph("2. Run the automated Pytest runner and showcase all tests passing with green badges.", bullet_style))
    story.append(Paragraph("3. Click <b>'Export Full Project (.zip)'</b> to demonstrate downloading the complete repository archive.", bullet_style))
    story.append(Paragraph("4. Show the exported structure containing <code>backend/</code>, <code>frontend/</code>, <code>run.sh</code>, and <code>docker-compose.yml</code> ready for local or cloud deployment.", bullet_style))

    story.append(Paragraph("D. Viva & Examiner Q&A Defense", h3_style))
    story.append(Paragraph("<b>Q: How do you prevent tests from corrupting the production database?</b><br/><b>A:</b> The Pytest suite uses FastAPI's `dependency_overrides` to inject an in-memory SQLite test database fixture that initializes tables and rolls back all transactions after testing.", bullet_style))
    story.append(Paragraph("<b>Q: How are sensitive keys handled during project export?</b><br/><b>A:</b> `ZipExportService` excludes local `.env` files and packages only `.env.example` templates to prevent secret leakage in exported repositories.", bullet_style))
    story.append(Spacer(1, 10))

    # =========================================================================
    # SECTION 6: PRESENTATION FLOW & TIME MANAGEMENT
    # =========================================================================
    story.append(Paragraph("6. Presentation Sequence & Recommended Time Management", h1_style))
    story.append(HRFlowable(width="100%", thickness=0.5, color=c_border, spaceBefore=2, spaceAfter=8))

    time_table_data = [
        [Paragraph("Speaker", table_header_style), Paragraph("Stage / Topic", table_header_style), Paragraph("Live Demo Action", table_header_style), Paragraph("Time", table_header_style)],
        [Paragraph("<b>Member 1</b>", table_cell_text), Paragraph("Introduction, Problem Statement, Objectives, User Stories", table_cell_text), Paragraph("Landing page ➔ New Project ➔ Requirements Stage", table_cell_text), Paragraph("<b>3.5 mins</b>", table_cell_text)],
        [Paragraph("<b>Member 2</b>", table_cell_text), Paragraph("Existing vs. Proposed, IEEE-830 SRS, Layered C4 Architecture", table_cell_text), Paragraph("SRS Markdown ➔ 2D Graph ➔ 3D WebGL Scene", table_cell_text), Paragraph("<b>3.5 mins</b>", table_cell_text)],
        [Paragraph("<b>Member 3</b>", table_cell_text), Paragraph("Tech Stack, Domain Analyzer, UI Synthesizer, Code Engine", table_cell_text), Paragraph("Database DDL ➔ Code Tree ➔ Monaco IDE editing", table_cell_text), Paragraph("<b>4.0 mins</b>", table_cell_text)],
        [Paragraph("<b>Member 4</b>", table_cell_text), Paragraph("Working Project Demo, Pytest Suite, AI Security, Zip Export", table_cell_text), Paragraph("Review Page ➔ Run Pytest ➔ Download Zip ➔ Q&A", table_cell_text), Paragraph("<b>4.0 mins</b>", table_cell_text)],
        [Paragraph("<b>Entire Team</b>", table_cell_text), Paragraph("Faculty Q&A / External Examiner Viva Defense", table_cell_text), Paragraph("Interactive live answers with software references", table_cell_text), Paragraph("<b>5.0 mins</b>", table_cell_text)],
    ]

    t_time = Table(time_table_data, colWidths=[1.1 * inch, 2.3 * inch, 2.6 * inch, 1.0 * inch])
    t_time.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_light_bg]),
    ]))
    story.append(t_time)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Comprehensive PDF successfully built: {filename}")


if __name__ == "__main__":
    out_pdf = "/Users/apple/Desktop/project/BuildMind_4_Members_Complete_Presentation_Guide.pdf"
    build_comprehensive_pdf(out_pdf)
