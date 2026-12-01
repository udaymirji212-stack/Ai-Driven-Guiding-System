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
            self.drawString(54, 750, "BuildMind (Req2Code) — College Presentation & Technical Reference Guide")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, 742, letter[0] - 54, 742)

        # Footer (all pages)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(letter[0] - 54, 36, page_text)
        self.drawString(54, 36, "Confidential & Academic Presentation Document • BuildMind AI Platform")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, 48, letter[0] - 54, 48)
        self.restoreState()


def build_pdf(filename):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()
    
    # Custom Palette
    primary_color = colors.HexColor("#0D2818") # Deep Emerald
    accent_green = colors.HexColor("#16A34A")  # Bright Emerald
    accent_lime = colors.HexColor("#65A30D")   # Lime Green
    slate_dark = colors.HexColor("#1E293B")
    slate_gray = colors.HexColor("#475569")
    bg_light = colors.HexColor("#F8FAFC")
    border_color = colors.HexColor("#E2E8F0")

    # Typography Styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=4,
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=accent_green,
        spaceAfter=14,
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=15,
        leading=19,
        textColor=primary_color,
        spaceBefore=12,
        spaceAfter=8,
        keepWithNext=True,
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=slate_dark,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True,
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=slate_dark,
        spaceAfter=6,
    )

    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=slate_dark,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=3,
    )

    code_style = ParagraphStyle(
        'Code_Custom',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=8,
        leading=10.5,
        textColor=colors.HexColor("#0F172A"),
    )

    table_header_style = ParagraphStyle(
        'TH_Style',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=11,
        textColor=colors.white,
    )

    table_cell_style = ParagraphStyle(
        'TD_Style',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=11.5,
        textColor=slate_dark,
    )

    table_cell_bold = ParagraphStyle(
        'TD_Bold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11.5,
        textColor=primary_color,
    )

    story = []

    # ================= COVER / HEADER BANNER =================
    story.append(Paragraph("BuildMind: AI Requirement-to-Code Platform", title_style))
    story.append(Paragraph("Complete College Presentation, Architecture & Viva Reference Guide", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=2, color=accent_green, spaceBefore=2, spaceAfter=12))

    # Meta Info Card Table
    meta_data = [
        [
            Paragraph("<b>Project:</b> BuildMind (Req2Code)", table_cell_style),
            Paragraph("<b>Framework:</b> React 19 + FastAPI", table_cell_style),
            Paragraph("<b>Domain:</b> Autonomous AI SDLC", table_cell_style),
        ],
        [
            Paragraph("<b>Presentation Type:</b> College Project Review", table_cell_style),
            Paragraph("<b>Status:</b> Fully Operational & Verified", table_cell_style),
            Paragraph("<b>Export Type:</b> IEEE SRS + ZIP Code", table_cell_style),
        ]
    ]
    meta_table = Table(meta_data, colWidths=[165, 170, 169])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), bg_light),
        ('BOX', (0, 0), (-1, -1), 1, border_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 12))

    # ================= SECTION 1: EXECUTIVE SUMMARY =================
    story.append(Paragraph("1. Executive Summary & Problem Statement", h1_style))
    story.append(Paragraph(
        "<b>BuildMind</b> is an end-to-end intelligent software engineering platform designed to eliminate the traditional "
        "communication and development bottlenecks between natural language software requirements and production-grade implementation. "
        "From a single conversational prompt, BuildMind autonomously synthesizes IEEE 830 documentation, 2D/3D architectures, "
        "relational schemas, REST API contracts, multi-file source code, and automated security reviews.",
        body_style
    ))

    # Problem vs Solution Table
    prob_data = [
        [Paragraph("Traditional Engineering Challenge", table_header_style), Paragraph("BuildMind AI Innovation", table_header_style)],
        [
            Paragraph("<b>Requirement Ambiguity:</b> Vague specifications result in costly architectural rework.", table_cell_style),
            Paragraph("<b>Deterministic Entity Extraction:</b> Parses user prompts into structured functional entities, roles, and constraints.", table_cell_style)
        ],
        [
            Paragraph("<b>Slow Documentation:</b> Manual IEEE 830 SRS drafting takes weeks of engineering hours.", table_cell_style),
            Paragraph("<b>Automated SRS Engine:</b> Generates complete 11-section IEEE 830 specifications in seconds.", table_cell_style)
        ],
        [
            Paragraph("<b>Tedious Boilerplate:</b> Repetitive ORM models, routes, and DTO schemas consume dev time.", table_cell_style),
            Paragraph("<b>Multi-File Code Gen + IDE:</b> Instantly generates FastAPI/SQLAlchemy code in an embedded Monaco editor.", table_cell_style)
        ],
        [
            Paragraph("<b>Late Vulnerability Discovery:</b> Code flaws are found only after deployment.", table_cell_style),
            Paragraph("<b>Continuous AI Audit:</b> Built-in static code analysis, security scoring (0-100), and test runner.", table_cell_style)
        ]
    ]
    prob_table = Table(prob_data, colWidths=[250, 254])
    prob_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('BOX', (0, 0), (-1, -1), 1, primary_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(prob_table)
    story.append(Spacer(1, 12))

    # ================= SECTION 2: 7-STAGE PIPELINE =================
    story.append(Paragraph("2. The 7-Stage Autonomous SDLC Pipeline", h1_style))
    story.append(Paragraph(
        "BuildMind models the entire standard Software Development Life Cycle (SDLC) into a 7-stage sequential automated pipeline:",
        body_style
    ))

    # 7 Stages Table
    stages_data = [
        [Paragraph("Stage", table_header_style), Paragraph("Module Name", table_header_style), Paragraph("Core Deliverables & Output", table_header_style)],
        [
            Paragraph("<b>Stage 1</b>", table_cell_bold),
            Paragraph("Auth & Workspace", table_cell_style),
            Paragraph("JWT authentication, 3D interactive mascot, project dashboard, workspace metadata.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 2</b>", table_cell_bold),
            Paragraph("Domain Analysis", table_cell_style),
            Paragraph("Natural language decomposition, business entities, user actors, functional/non-functional constraints.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 3</b>", table_cell_bold),
            Paragraph("IEEE 830 SRS Spec", table_cell_style),
            Paragraph("Formal 11-section Software Requirements Specification document with live markdown editor.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 4</b>", table_cell_bold),
            Paragraph("2D & 3D Architecture", table_cell_style),
            Paragraph("React Flow 2D topology + WebGL Three.js 3D spatial micro-modular crystal visualization.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 5</b>", table_cell_bold),
            Paragraph("Database & API Design", table_cell_style),
            Paragraph("Relational ER diagrams, SQL DDL schema generator, and OpenAPI 3.0 REST endpoint contracts.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 6</b>", table_cell_bold),
            Paragraph("Multi-File Code Gen", table_cell_style),
            Paragraph("Full FastAPI backend (models, schemas, routers, CRUD) with embedded Monaco IDE.", table_cell_style)
        ],
        [
            Paragraph("<b>Stage 7</b>", table_cell_bold),
            Paragraph("Review, Testing & Export", table_cell_style),
            Paragraph("Automated security rating, vulnerability audits, Pytest suites, and 1-click ZIP package download.", table_cell_style)
        ],
    ]
    stages_table = Table(stages_data, colWidths=[55, 120, 329])
    stages_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('BOX', (0, 0), (-1, -1), 1, primary_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(stages_table)
    story.append(Spacer(1, 14))

    # ================= SECTION 3: 3D ENGINE & FUNCTIONS =================
    story.append(PageBreak())
    story.append(Paragraph("3. 3D WebGL Engine, Models & Mathematical Functions", h1_style))
    story.append(Paragraph(
        "The frontend incorporates rich 3D graphics built on <b>Three.js</b>, <b>React Three Fiber (R3F)</b>, and <b>@react-three/drei</b>. "
        "Below are the specific functions, geometries, and mathematical techniques powering the 3D models:",
        body_style
    ))

    three_models_data = [
        [Paragraph("3D Model / File", table_header_style), Paragraph("Geometries Used", table_header_style), Paragraph("Functions, Hooks & Math Used", table_header_style)],
        [
            Paragraph("<b>Interactive Auth Mascot</b><br/><i>InteractiveAuthMascot.tsx</i>", table_cell_style),
            Paragraph("• SphereGeometry (head, hands)<br/>• BoxGeometry (visor screen)<br/>• CapsuleGeometry (cyber eyes)<br/>• TorusGeometry (halo)<br/>• CylinderGeometry (ear pods)", table_cell_style),
            Paragraph("• <code>useFrame((state, delta))</code> for 60 FPS animation loop.<br/>• <code>state.pointer.x/y</code> for mouse tracking.<br/>• <code>THREE.MathUtils.lerp()</code> for smooth easing.<br/>• <code>isPasswordFocused</code> triggers hand-covering eye animation.", table_cell_style)
        ],
        [
            Paragraph("<b>3D Architecture Scene</b><br/><i>Architecture3DScene.tsx</i>", table_cell_style),
            Paragraph("• DodecahedronGeometry (12-sided faceted node crystals)<br/>• TorusGeometry (orbit halo rings)<br/>• Line / BufferGeometry (laser beams)", table_cell_style),
            Paragraph("• <code>useMemo()</code> for caching GPU line vertices.<br/>• <code>OrbitControls</code> for 360° user camera rotation.<br/>• <code>&lt;Html center&gt;</code> projects 2D UI cards into 3D world space coordinates.<br/>• <code>MeshStandardMaterial</code> with PBR emissive glow.", table_cell_style)
        ],
        [
            Paragraph("<b>Orbital Workflow Canvas</b><br/><i>OrbitalWorkflowCanvas.tsx</i>", table_cell_style),
            Paragraph("• SphereGeometry (central AI brain)<br/>• TorusGeometry (orbital tracks)<br/>• DodecahedronGeometry (stage nodes)", table_cell_style),
            Paragraph("• <code>Math.cos(angle) * dist</code> & <code>Math.sin(angle) * dist</code> for circular 3D trigonometry.<br/>• <code>Float</code> component for zero-gravity floating.<br/>• Multi-point lighting: Ambient + Directional + Neon Point Lights.", table_cell_style)
        ],
        [
            Paragraph("<b>Procedural 3D Earth</b><br/><i>RealisticEarthScene.tsx</i>", table_cell_style),
            Paragraph("• SphereGeometry (planetary body, cloud layer, atmosphere)", table_cell_style),
            Paragraph("• <code>document.createElement('canvas')</code> generates 2048x1024 texture in RAM.<br/>• <code>drawContinent()</code> uses trigonometric noise.<br/>• <code>THREE.CanvasTexture</code> uploads texture to GPU without external assets.", table_cell_style)
        ],
    ]
    three_table = Table(three_models_data, colWidths=[130, 160, 214])
    three_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('BOX', (0, 0), (-1, -1), 1, primary_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(three_table)
    story.append(Spacer(1, 12))

    # Key 3D Formula Box
    formula_data = [
        [Paragraph("<b>Core 3D Mathematical Formulas Used:</b>", table_cell_bold)],
        [Paragraph("1. <b>Linear Interpolation (Lerp):</b> <code>val = current + (target - current) * alpha</code> (Smooth cursor following)", code_style)],
        [Paragraph("2. <b>Circular 3D Orbit:</b> <code>x = cos(theta) * radius, z = sin(theta) * radius</code> (SDLC planetary positioning)", code_style)],
        [Paragraph("3. <b>Delta-Time Scaling:</b> <code>rotation += delta * speed</code> (Ensures identical speed across 60Hz and 144Hz screens)", code_style)],
    ]
    formula_table = Table(formula_data, colWidths=[504])
    formula_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#ECFDF5")),
        ('BOX', (0, 0), (-1, -1), 1, accent_green),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(formula_table)
    story.append(Spacer(1, 14))

    # ================= SECTION 4: COMPLETE TECH STACK =================
    story.append(Paragraph("4. Comprehensive Technology Stack", h1_style))

    stack_data = [
        [Paragraph("Layer", table_header_style), Paragraph("Technologies & Frameworks", table_header_style), Paragraph("Role & Key Responsibility", table_header_style)],
        [
            Paragraph("<b>Frontend</b>", table_cell_bold),
            Paragraph("React 19, TypeScript, Vite, Tailwind CSS v4", table_cell_style),
            Paragraph("Strictly typed UI components, fast HMR build tooling, utility-first modern styling tokens.", table_cell_style)
        ],
        [
            Paragraph("<b>3D & Canvas</b>", table_cell_bold),
            Paragraph("Three.js, @react-three/fiber, @react-three/drei", table_cell_style),
            Paragraph("WebGL hardware-accelerated rendering, procedural shaders, and 3D interactive controls.", table_cell_style)
        ],
        [
            Paragraph("<b>Diagrams & Code</b>", table_cell_bold),
            Paragraph("@xyflow/react (React Flow), @monaco-editor/react", table_cell_style),
            Paragraph("Interactive 2D node graphs for architecture/ERD; VS Code engine in browser for code editing.", table_cell_style)
        ],
        [
            Paragraph("<b>Backend API</b>", table_cell_bold),
            Paragraph("Python 3.13, FastAPI, Uvicorn (ASGI)", table_cell_style),
            Paragraph("High-performance asynchronous REST API with automatic OpenAPI documentation.", table_cell_style)
        ],
        [
            Paragraph("<b>Database & ORM</b>", table_cell_bold),
            Paragraph("SQLAlchemy 2.0, SQLite (Dev), PostgreSQL 16 (Prod)", table_cell_style),
            Paragraph("Declarative relational mapping, transaction safety, foreign keys, and DDL migrations.", table_cell_style)
        ],
        [
            Paragraph("<b>Security & Auth</b>", table_cell_bold),
            Paragraph("JWT (HS256), OAuth2 Password Bearer, Bcrypt", table_cell_style),
            Paragraph("Salted password hashing, short-lived access tokens, revocable refresh tokens.", table_cell_style)
        ],
        [
            Paragraph("<b>AI & Dual Engine</b>", table_cell_bold),
            Paragraph("OpenAI GPT-4o-mini + Custom Domain Analyzer", table_cell_style),
            Paragraph("Dual-engine pipeline: LLM cloud generation with offline heuristic fallback for 100% reliability.", table_cell_style)
        ],
        [
            Paragraph("<b>DevOps & Docker</b>", table_cell_bold),
            Paragraph("Docker, Docker Compose, Nginx Alpine", table_cell_style),
            Paragraph("Multi-container orchestration for PostgreSQL, FastAPI backend, and Nginx frontend.", table_cell_style)
        ],
    ]
    stack_table = Table(stack_data, colWidths=[80, 180, 244])
    stack_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('BOX', (0, 0), (-1, -1), 1, primary_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(stack_table)
    story.append(Spacer(1, 14))

    # ================= SECTION 5: BACKEND MODELS & DOCKER =================
    story.append(PageBreak())
    story.append(Paragraph("5. Backend Database Models & Docker Architecture", h1_style))

    # DB Models
    story.append(Paragraph("<b>Database Schema Entities (SQLAlchemy 2.0):</b>", h2_style))
    models_data = [
        [Paragraph("Model", table_header_style), Paragraph("Table Name", table_header_style), Paragraph("Key Fields / Purpose", table_header_style)],
        [Paragraph("<b>User</b>", table_cell_bold), Paragraph("users", table_cell_style), Paragraph("id, email, hashed_password, full_name, is_active, created_at", table_cell_style)],
        [Paragraph("<b>RefreshToken</b>", table_cell_bold), Paragraph("refresh_tokens", table_cell_style), Paragraph("id, user_id, token_hash, expires_at, revoked", table_cell_style)],
        [Paragraph("<b>Project</b>", table_cell_bold), Paragraph("projects", table_cell_style), Paragraph("id, user_id, name, description, domain_type, status", table_cell_style)],
        [Paragraph("<b>RequirementAnalysis</b>", table_cell_bold), Paragraph("requirements", table_cell_style), Paragraph("id, project_id, extracted_entities, functional_reqs, constraints", table_cell_style)],
        [Paragraph("<b>SRSDocument</b>", table_cell_bold), Paragraph("srs_documents", table_cell_style), Paragraph("id, project_id, title, content_markdown, version", table_cell_style)],
        [Paragraph("<b>ArchitectureDesign</b>", table_cell_bold), Paragraph("architectures", table_cell_style), Paragraph("id, project_id, pattern_type, nodes_json, edges_json", table_cell_style)],
        [Paragraph("<b>DatabaseDesign</b>", table_cell_bold), Paragraph("database_designs", table_cell_style), Paragraph("id, project_id, tables_schema_json, sql_ddl_script", table_cell_style)],
        [Paragraph("<b>ApiSpecification</b>", table_cell_bold), Paragraph("api_specifications", table_cell_style), Paragraph("id, project_id, endpoints_json, openapi_spec_json", table_cell_style)],
        [Paragraph("<b>GeneratedFile</b>", table_cell_bold), Paragraph("generated_files", table_cell_style), Paragraph("id, project_id, file_path, content, language", table_cell_style)],
        [Paragraph("<b>CodeReview</b>", table_cell_bold), Paragraph("code_reviews", table_cell_style), Paragraph("id, project_id, quality_score, vulnerabilities_json, suggestions", table_cell_style)],
    ]
    models_table = Table(models_data, colWidths=[120, 110, 274])
    models_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), primary_color),
        ('BOX', (0, 0), (-1, -1), 1, primary_color),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, border_color),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, bg_light]),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    story.append(models_table)
    story.append(Spacer(1, 10))

    # Docker Architecture
    story.append(Paragraph("<b>Docker Containerization (docker-compose.yml):</b>", h2_style))
    story.append(Paragraph(
        "The application is fully containerized into 3 isolated micro-services configured for production deployment:",
        body_style
    ))
    story.append(Paragraph("• <b>PostgreSQL 16 Service (<code>req2code_postgres</code>):</b> Database container with persistent Docker volumes and automated <code>pg_isready</code> health checks on port 5432.", bullet_style))
    story.append(Paragraph("• <b>FastAPI Backend Service (<code>req2code_backend</code>):</b> Python 3.13 ASGI application running Uvicorn on port 8000, connected to PostgreSQL via environment variables.", bullet_style))
    story.append(Paragraph("• <b>React Frontend Service (<code>req2code_frontend</code>):</b> Multi-stage production build running Nginx on port 3000 to serve compiled static assets.", bullet_style))
    story.append(Spacer(1, 12))

    # ================= SECTION 6: VIVA PREP =================
    story.append(Paragraph("6. Anticipated College Viva & Evaluator Questions", h1_style))

    viva_items = [
        ("Q1: Why did you select FastAPI instead of Flask or Django?",
         "FastAPI is natively asynchronous (ASGI), built on Starlette and Pydantic. It provides automatic data validation, automatic Swagger/OpenAPI docs generation, and significantly higher throughput than synchronous WSGI frameworks like Flask."),
        ("Q2: How does the system guarantee outputs if external AI is down?",
         "We engineered a resilient Dual-Engine architecture. If the OpenAI API experiences latency or rate limits, the system seamlessly falls back to our internal heuristic domain analyzer (domain_analyzer.py) to generate all artifacts deterministically."),
        ("Q3: How are 3D elements optimized to prevent browser lag?",
         "We use React Three Fiber which renders directly to WebGL on the GPU. We prevent unnecessary CPU overhead by caching geometries with useMemo, using lightweight low-poly meshes, and updating transformations directly through useRef in the 60 FPS useFrame loop."),
        ("Q4: How does user authentication work securely?",
         "Passwords are encrypted using Bcrypt with salt. The API issues short-lived JWT Access Tokens for authorization and persistent Refresh Tokens stored with expiration validation in the database."),
    ]

    for q, a in viva_items:
        story.append(Paragraph(f"<b>{q}</b>", ParagraphStyle('QStyle', parent=body_style, fontName='Helvetica-Bold', textColor=primary_color, spaceBefore=4, spaceAfter=2)))
        story.append(Paragraph(f"<i>Answer:</i> {a}", ParagraphStyle('AStyle', parent=body_style, textColor=slate_dark, leftIndent=8, spaceAfter=6)))

    # Build Document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully generated at: {filename}")

if __name__ == "__main__":
    output_path = "/Users/apple/Desktop/project/BuildMind_College_Presentation_Guide.pdf"
    build_pdf(output_path)
