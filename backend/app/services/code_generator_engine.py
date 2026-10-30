import os
import re
from typing import List, Dict, Any
from app.services.domain_analyzer import DomainAnalyzer
from app.services.frontend_ui_synthesizer import FrontendUISynthesizer


class CodeGeneratorEngine:
    @classmethod
    def generate_full_project(
        cls,
        project_name: str,
        idea: str,
        target_users: str = "",
        problem: str = "",
        features: str = "",
        tech_stack: str = "",
        requirements: Dict[str, Any] = None,
        theme: str = "obsidian-dark",
    ) -> List[Dict[str, Any]]:
        clean_name = re.sub(r'[^a-zA-Z0-9_]', '_', project_name.lower().strip())
        profile = DomainAnalyzer.analyze_project(
            project_name=project_name,
            idea=idea,
            target_users=target_users,
            problem=problem,
            features=features,
            stack=tech_stack,
        )

        domain = profile.get("domain", "enterprise")
        primary_entity = profile.get("primary_entity", "Record")
        secondary_entity = profile.get("secondary_entity", "Item")
        table_name = primary_entity.lower() + "s"
        entity_snake = primary_entity.lower()

        files: List[Dict[str, Any]] = []

        # ---------------------------------------------------------
        # 1. Backend: main.py
        # ---------------------------------------------------------
        main_py = f'''"""
{project_name} — High-Performance Production API Gateway
Domain: {domain.upper()}
Generated via AI Requirement-to-Code Platform
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.database import engine, Base
from app.api.router import api_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("{clean_name}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing relational database tables...")
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized successfully.")
    yield
    logger.info("Shutting down service...")


app = FastAPI(
    title="{project_name} API",
    description="Production-ready REST API for {idea}",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan,
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled error on {{request.method}} {{request.url.path}}: {{exc}}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={{"detail": "An internal server error occurred."}},
    )


@app.get("/health", tags=["Health"])
async def health_check():
    return {{
        "status": "healthy",
        "service": "{project_name}",
        "domain": "{domain}",
        "version": "1.0.0",
    }}


# Attach API Routes
app.include_router(api_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
'''
        files.append({
            "path": "backend/app/main.py",
            "filename": "main.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": main_py,
        })

        # ---------------------------------------------------------
        # 2. Backend: config.py
        # ---------------------------------------------------------
        config_py = f'''from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    PROJECT_NAME: str = "{project_name}"
    DATABASE_URL: str = "sqlite:///./{clean_name}.db"
    SECRET_KEY: str = "super_secure_jwt_secret_key_32_characters_long_for_dev"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 1 day
    CORS_ORIGINS: str = "http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"

    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=True, extra="allow")


settings = Settings()
'''
        files.append({
            "path": "backend/app/core/config.py",
            "filename": "config.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": config_py,
        })

        # ---------------------------------------------------------
        # 3. Backend: database.py
        # ---------------------------------------------------------
        database_py = '''from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

is_sqlite = settings.DATABASE_URL.startswith("sqlite")
connect_args = {"check_same_thread": False} if is_sqlite else {}

engine = create_engine(
    settings.DATABASE_URL,
    connect_args=connect_args,
    echo=False,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
'''
        files.append({
            "path": "backend/app/core/database.py",
            "filename": "database.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": database_py,
        })

        # ---------------------------------------------------------
        # 4. Backend: security.py
        # ---------------------------------------------------------
        security_py = '''import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional
from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login", auto_error=False)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def get_current_user_optional(token: Optional[str] = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    if not token:
        return None
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            return None
        from app.models.user import User
        return db.query(User).filter(User.id == user_id).first()
    except JWTError:
        return None
'''
        files.append({
            "path": "backend/app/core/security.py",
            "filename": "security.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": security_py,
        })

        # ---------------------------------------------------------
        # 5. Backend: models/user.py
        # ---------------------------------------------------------
        models_user_py = f'''import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    {table_name} = relationship("{primary_entity}", back_populates="owner", cascade="all, delete-orphan")
'''
        files.append({
            "path": "backend/app/models/user.py",
            "filename": "user.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": models_user_py,
        })

        # ---------------------------------------------------------
        # 6. Backend: models/domain_models.py (Tailored to Domain)
        # ---------------------------------------------------------
        if domain == "fintech":
            models_domain_py = '''import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Float, Integer, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class Account(Base):
    __tablename__ = "accounts"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    account_name = Column(String(100), nullable=False)
    account_type = Column(String(50), default="checking")
    currency = Column(String(10), default="USD")
    balance = Column(Float, default=0.0)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    owner = relationship("User", foreign_keys=[user_id])
    transactions = relationship("Transaction", back_populates="account", cascade="all, delete-orphan")


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    account_id = Column(String(36), ForeignKey("accounts.id", ondelete="CASCADE"), nullable=True, index=True)
    title = Column(String(255), nullable=False)
    merchant = Column(String(150), nullable=False)
    amount = Column(Float, nullable=False)
    transaction_type = Column(String(20), default="debit")
    category = Column(String(50), default="General", index=True)
    status = Column(String(30), default="completed", index=True)
    transaction_date = Column(DateTime(timezone=True), default=utcnow)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    owner = relationship("User", back_populates="transactions")
    account = relationship("Account", back_populates="transactions")
'''
        elif domain == "healthtech":
            models_domain_py = '''import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class Patient(Base):
    __tablename__ = "patients"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    medical_record_number = Column(String(50), unique=True, nullable=False, index=True)
    date_of_birth = Column(String(20), nullable=False)
    blood_group = Column(String(10), default="O+")
    emergency_contact = Column(String(100), nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    owner = relationship("User", foreign_keys=[user_id])
    appointments = relationship("Appointment", back_populates="patient", cascade="all, delete-orphan")


class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    patient_id = Column(String(36), ForeignKey("patients.id", ondelete="CASCADE"), nullable=True, index=True)
    title = Column(String(255), nullable=False)
    doctor_name = Column(String(100), nullable=False)
    scheduled_time = Column(DateTime(timezone=True), default=utcnow)
    status = Column(String(30), default="scheduled", index=True)
    triage_severity = Column(String(20), default="Routine")
    chief_complaint = Column(Text, nullable=False)
    consultation_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    owner = relationship("User", back_populates="appointments")
    patient = relationship("Patient", back_populates="appointments")
'''
        elif domain == "ai_knowledge":
            models_domain_py = '''import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class KnowledgeDocument(Base):
    __tablename__ = "knowledge_documents"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    file_type = Column(String(30), default="pdf")
    total_chunks = Column(Integer, default=0)
    status = Column(String(30), default="indexed", index=True)
    content_summary = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    owner = relationship("User", back_populates="knowledge_documents")
    chunks = relationship("DocumentChunk", back_populates="document", cascade="all, delete-orphan")


class DocumentChunk(Base):
    __tablename__ = "document_chunks"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    document_id = Column(String(36), ForeignKey("knowledge_documents.id", ondelete="CASCADE"), nullable=False, index=True)
    chunk_index = Column(Integer, default=0)
    chunk_text = Column(Text, nullable=False)
    token_count = Column(Integer, default=128)
    embedding_dim = Column(Integer, default=1536)
    created_at = Column(DateTime(timezone=True), default=utcnow)

    document = relationship("KnowledgeDocument", back_populates="chunks")
'''
        else:
            models_domain_py = f'''import uuid
from datetime import datetime, timezone
from sqlalchemy import Column, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from app.core.database import Base


def utcnow():
    return datetime.now(timezone.utc)


class {primary_entity}(Base):
    __tablename__ = "{table_name}"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    category = Column(String(50), default="General", index=True)
    status = Column(String(50), default="active", index=True)
    priority = Column(String(20), default="medium")
    data_payload = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    owner = relationship("User", back_populates="{table_name}")
'''
        files.append({
            "path": f"backend/app/models/{entity_snake}.py",
            "filename": f"{entity_snake}.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": models_domain_py,
        })

        # ---------------------------------------------------------
        # 7. Backend: schemas/auth.py & schemas/domain.py
        # ---------------------------------------------------------
        schemas_auth_py = '''from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserRegister(BaseModel):
    email: EmailStr
    full_name: str = Field(..., min_length=2, max_length=255)
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    email: str
    full_name: str


class UserResponse(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
'''
        files.append({
            "path": "backend/app/schemas/auth.py",
            "filename": "auth.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": schemas_auth_py,
        })

        schemas_domain_py = f'''from datetime import datetime
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field, ConfigDict


class {primary_entity}Base(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    category: Optional[str] = "General"
    status: Optional[str] = "active"
    priority: Optional[str] = "medium"
    data_payload: Optional[Dict[str, Any]] = None


class {primary_entity}Create({primary_entity}Base):
    pass


class {primary_entity}Update(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    data_payload: Optional[Dict[str, Any]] = None


class {primary_entity}Response({primary_entity}Base):
    id: str
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


class DomainStatsResponse(BaseModel):
    total_count: int
    active_count: int
    completed_count: int
    recent_activity: List[{primary_entity}Response]
'''
        files.append({
            "path": f"backend/app/schemas/{entity_snake}.py",
            "filename": f"{entity_snake}.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": schemas_domain_py,
        })

        # ---------------------------------------------------------
        # 8. Backend: api/auth.py
        # ---------------------------------------------------------
        api_auth_py = '''from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_password, get_password_hash, create_access_token, get_current_user_optional
from app.models.user import User
from app.schemas.auth import UserRegister, UserLogin, TokenResponse, UserResponse

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def register(payload: UserRegister, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == payload.email.lower()).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered."
        )

    user = User(
        email=payload.email.lower(),
        full_name=payload.full_name,
        hashed_password=get_password_hash(payload.password),
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token({"sub": user.id, "email": user.email})
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        email=user.email,
        full_name=user.full_name,
    )


@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email.lower()).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password."
        )

    token = create_access_token({"sub": user.id, "email": user.email})
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        email=user.email,
        full_name=user.full_name,
    )


@router.get("/me", response_model=UserResponse)
def get_me(user: User = Depends(get_current_user_optional)):
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required")
    return user
'''
        files.append({
            "path": "backend/app/api/auth.py",
            "filename": "auth.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": api_auth_py,
        })

        # ---------------------------------------------------------
        # 9. Backend: api/domain.py (Real Database CRUD Router)
        # ---------------------------------------------------------
        api_domain_py = f'''import uuid
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.core.database import get_db
from app.core.security import get_current_user_optional
from app.models.user import User
from app.models.{entity_snake} import {primary_entity}
from app.schemas.{entity_snake} import (
    {primary_entity}Create,
    {primary_entity}Update,
    {primary_entity}Response,
    DomainStatsResponse,
)

router = APIRouter(prefix="/{table_name}", tags=["{primary_entity} Management"])


def get_or_create_default_user(db: Session, current_user: Optional[User]) -> User:
    if current_user:
        return current_user
    user = db.query(User).first()
    if not user:
        from app.core.security import get_password_hash
        user = User(
            email="demo@{clean_name}.com",
            full_name="Demo Operator",
            hashed_password=get_password_hash("password123"),
            is_active=True,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    return user


@router.get("", response_model=List[{primary_entity}Response])
def list_{table_name}(
    search: Optional[str] = Query(None, description="Search by title or category"),
    status_filter: Optional[str] = Query(None, alias="status"),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    user: Optional[User] = Depends(get_current_user_optional),
):
    query = db.query({primary_entity})
    if search:
        query = query.filter(
            or_(
                {primary_entity}.title.ilike(f"%{{search}}%"),
                {primary_entity}.category.ilike(f"%{{search}}%"),
            )
        )
    if status_filter:
        query = query.filter({primary_entity}.status == status_filter)

    records = query.order_by({primary_entity}.created_at.desc()).offset(offset).limit(limit).all()
    return records


@router.post("", response_model={primary_entity}Response, status_code=status.HTTP_201_CREATED)
def create_{entity_snake}(
    payload: {primary_entity}Create,
    db: Session = Depends(get_db),
    user: Optional[User] = Depends(get_current_user_optional),
):
    owner = get_or_create_default_user(db, user)
    record = {primary_entity}(
        id=str(uuid.uuid4()),
        user_id=owner.id,
        title=payload.title,
        category=payload.category or "General",
        status=payload.status or "active",
        priority=payload.priority or "medium",
        data_payload=payload.data_payload or {{}},
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


@router.get("/stats", response_model=DomainStatsResponse)
def get_{entity_snake}_stats(
    db: Session = Depends(get_db),
):
    total = db.query({primary_entity}).count()
    active = db.query({primary_entity}).filter({primary_entity}.status == "active").count()
    completed = db.query({primary_entity}).filter({primary_entity}.status.in_(["completed", "resolved", "indexed"])).count()
    recent = db.query({primary_entity}).order_by({primary_entity}.created_at.desc()).limit(5).all()

    return DomainStatsResponse(
        total_count=total,
        active_count=active,
        completed_count=completed,
        recent_activity=recent,
    )


@router.get("/{{id}}", response_model={primary_entity}Response)
def get_{entity_snake}_by_id(
    id: str,
    db: Session = Depends(get_db),
):
    record = db.query({primary_entity}).filter({primary_entity}.id == id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{primary_entity} record not found"
        )
    return record


@router.put("/{{id}}", response_model={primary_entity}Response)
def update_{entity_snake}(
    id: str,
    payload: {primary_entity}Update,
    db: Session = Depends(get_db),
):
    record = db.query({primary_entity}).filter({primary_entity}.id == id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{primary_entity} record not found"
        )

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(record, field, value)

    db.commit()
    db.refresh(record)
    return record


@router.delete("/{{id}}", status_code=status.HTTP_204_NO_CONTENT)
def delete_{entity_snake}(
    id: str,
    db: Session = Depends(get_db),
):
    record = db.query({primary_entity}).filter({primary_entity}.id == id).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{primary_entity} record not found"
        )
    db.delete(record)
    db.commit()
    return None
'''
        files.append({
            "path": f"backend/app/api/{table_name}.py",
            "filename": f"{table_name}.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": api_domain_py,
        })

        # ---------------------------------------------------------
        # 10. Backend: api/router.py
        # ---------------------------------------------------------
        api_router_py = f'''from fastapi import APIRouter
from app.api.auth import router as auth_router
from app.api.{table_name} import router as {table_name}_router

api_router = APIRouter()
api_router.include_router(auth_router)
api_router.include_router({table_name}_router)
'''
        files.append({
            "path": "backend/app/api/router.py",
            "filename": "router.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": api_router_py,
        })

        # ---------------------------------------------------------
        # 11. Backend: tests/test_api.py (Automated Runnable Test Suite)
        # ---------------------------------------------------------
        tests_py = f'''import os
import sys
import pytest

# Ensure backend root is on sys.path for direct VS Code and CLI execution
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test_temp.db"
test_engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={{"check_same_thread": False}})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def setup_database():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "{project_name}"


def test_user_registration_and_login():
    email = "tester@domain.com"
    password = "secretpassword123"
    
    # Register
    reg_res = client.post("/api/auth/register", json={{
        "email": email,
        "full_name": "Senior Test Engineer",
        "password": password
    }})
    assert reg_res.status_code == 201
    token_data = reg_res.json()
    assert "access_token" in token_data
    assert token_data["email"] == email

    # Login
    login_res = client.post("/api/auth/login", json={{
        "email": email,
        "password": password
    }})
    assert login_res.status_code == 200
    assert "access_token" in login_res.json()


def test_{entity_snake}_crud_operations():
    # 1. Create Record
    create_payload = {{
        "title": "Primary Automated Test Entity",
        "category": "HighPriority",
        "status": "active",
        "priority": "critical",
        "data_payload": {{"test_key": "test_val"}}
    }}
    create_res = client.post("/api/{table_name}", json=create_payload)
    assert create_res.status_code == 201
    created = create_res.json()
    record_id = created["id"]
    assert created["title"] == create_payload["title"]

    # 2. List Records
    list_res = client.get("/api/{table_name}")
    assert list_res.status_code == 200
    items = list_res.json()
    assert len(items) >= 1
    assert any(item["id"] == record_id for item in items)

    # 3. Get Details
    get_res = client.get(f"/api/{table_name}/{{record_id}}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == record_id

    # 4. Update
    update_res = client.put(f"/api/{table_name}/{{record_id}}", json={{"status": "completed"}})
    assert update_res.status_code == 200
    assert update_res.json()["status"] == "completed"

    # 5. Delete
    del_res = client.delete(f"/api/{table_name}/{{record_id}}")
    assert del_res.status_code == 204
'''
        files.append({
            "path": "backend/tests/test_api.py",
            "filename": "test_api.py",
            "extension": "py",
            "language": "python",
            "file_type": "backend",
            "content": tests_py,
        })

        # Backend pytest.ini
        files.append({
            "path": "backend/pytest.ini",
            "filename": "pytest.ini",
            "extension": "ini",
            "language": "ini",
            "file_type": "config",
            "content": '''[pytest]
pythonpath = .
testpaths = tests
filterwarnings = ignore::DeprecationWarning
''',
        })

        # Package __init__.py files
        for init_path in [
            "backend/app/__init__.py",
            "backend/app/core/__init__.py",
            "backend/app/models/__init__.py",
            "backend/app/schemas/__init__.py",
            "backend/app/api/__init__.py",
            "backend/tests/__init__.py",
        ]:
            files.append({
                "path": init_path,
                "filename": "__init__.py",
                "extension": "py",
                "language": "python",
                "file_type": "backend",
                "content": '"""Package marker."""\n',
            })

        # ---------------------------------------------------------
        # 12. Backend: requirements.txt & Dockerfile
        # ---------------------------------------------------------
        files.append({
            "path": "backend/requirements.txt",
            "filename": "requirements.txt",
            "extension": "txt",
            "language": "plaintext",
            "file_type": "config",
            "content": '''fastapi>=0.115.0
uvicorn[standard]>=0.30.0
sqlalchemy>=2.0.30
pydantic>=2.7.0
pydantic-settings>=2.3.0
python-jose[cryptography]>=3.3.0
passlib[bcrypt]>=1.7.4
bcrypt==4.0.1
python-multipart>=0.0.9
httpx>=0.27.0
pytest>=8.2.0
pytest-asyncio>=0.23.0
email-validator>=2.0.0
''',
        })

        files.append({
            "path": "backend/Dockerfile",
            "filename": "Dockerfile",
            "extension": "dockerfile",
            "language": "dockerfile",
            "file_type": "docker",
            "content": '''FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
''',
        })

        # ---------------------------------------------------------
        # 13. Frontend: App.tsx (Interactive, Domain-Specific UI)
        # ---------------------------------------------------------
        frontend_app_tsx = FrontendUISynthesizer.synthesize_app_tsx(
            domain=domain,
            project_name=project_name,
            idea=idea,
            primary_entity=primary_entity,
            secondary_entity=secondary_entity,
            features=profile.get("features", []),
            requirements=requirements,
            theme=theme,
        )

        files.append({
            "path": "frontend/src/App.tsx",
            "filename": "App.tsx",
            "extension": "tsx",
            "language": "typescript",
            "file_type": "frontend",
            "content": frontend_app_tsx,
        })

        # Theme metadata JSON file
        palette = FrontendUISynthesizer.get_theme_palette(theme)
        theme_json = f'''{{
  "theme_id": "{theme}",
  "theme_name": "{palette.get('name', 'Custom Theme')}",
  "mode": "{palette.get('mode', 'dark')}",
  "font": "{palette.get('font', 'font-sans')}",
  "palette": {{
    "primary": "{palette.get('primary', '#6366F1')}",
    "secondary": "{palette.get('secondary', '#8B5CF6')}",
    "accent": "{palette.get('accent', '#06B6D4')}",
    "background": "{palette.get('background', '#090D16')}",
    "surface": "{palette.get('surface', '#111827')}",
    "cardBg": "{palette.get('cardBg', '#1E293B')}",
    "text": "{palette.get('text', '#F9FAFB')}",
    "textMuted": "{palette.get('textMuted', '#9CA3AF')}",
    "border": "{palette.get('border', '#374151')}",
    "glow": "{palette.get('glow', 'rgba(99, 102, 241, 0.35)')}",
    "buttonBg": "{palette.get('buttonBg', '#6366F1')}",
    "buttonText": "{palette.get('buttonText', '#FFFFFF')}",
    "badgeBg": "{palette.get('badgeBg', 'rgba(99, 102, 241, 0.2)')}",
    "badgeText": "{palette.get('badgeText', '#A5B4FC')}"
  }},
  "project_name": "{project_name}",
  "domain": "{domain}",
  "generated_at": "auto"
}}'''
        files.append({
            "path": "frontend/src/theme.json",
            "filename": "theme.json",
            "extension": "json",
            "language": "json",
            "file_type": "frontend",
            "content": theme_json,
        })

        # ---------------------------------------------------------
        # 14. Frontend: services/api.ts
        # ---------------------------------------------------------
        frontend_api_ts = f'''const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

export interface {primary_entity}Payload {{
  title: string;
  category?: string;
  status?: string;
  priority?: string;
  data_payload?: Record<string, any>;
}}

export const api = {{
  async list{table_name.capitalize()}(search?: string, status?: string) {{
    const params = new URLSearchParams();
    if (search) params.append('search', search);
    if (status && status !== 'all') params.append('status', status);
    const res = await fetch(`${{API_BASE_URL}}/{table_name}?${{params.toString()}}`);
    if (!res.ok) throw new Error('Failed to fetch records');
    return res.json();
  }},

  async create{primary_entity}(payload: {primary_entity}Payload) {{
    const res = await fetch(`${{API_BASE_URL}}/{table_name}`, {{
      method: 'POST',
      headers: {{ 'Content-Type': 'application/json' }},
      body: JSON.stringify(payload),
    }});
    if (!res.ok) throw new Error('Failed to create record');
    return res.json();
  }},

  async delete{primary_entity}(id: string) {{
    const res = await fetch(`${{API_BASE_URL}}/{table_name}/${{id}}`, {{
      method: 'DELETE',
    }});
    if (!res.ok) throw new Error('Failed to delete record');
    return true;
  }},

  async getHealth() {{
    const res = await fetch(`${{API_BASE_URL.replace('/api', '')}}/health`);
    return res.json();
  }},
}};
'''
        files.append({
            "path": "frontend/src/services/api.ts",
            "filename": "api.ts",
            "extension": "ts",
            "language": "typescript",
            "file_type": "frontend",
            "content": frontend_api_ts,
        })

        # ---------------------------------------------------------
        # 15. Root: README.md (Comprehensive Run Guide)
        # ---------------------------------------------------------
        readme_md = f'''# {project_name}

**Domain:** {domain.upper()}  
**Business Idea:** {idea}  
**Architecture:** Layered Decoupled Micro-modular (FastAPI + React 18 + PostgreSQL/SQLite)

---

## 🚀 Quick Start Guide

### 1. Run the Backend API Server

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

- **Interactive API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **Health Check:** [http://localhost:8000/health](http://localhost:8000/health)

### 2. Run Automated Pytest Test Suite

```bash
cd backend
pytest
```

### 3. Run the Frontend Client

```bash
cd frontend
npm install
npm run dev
```

- **Client Web UI:** [http://localhost:5173](http://localhost:5173)

---

## 📁 Architecture & File Layout

- `backend/app/main.py` — High-performance FastAPI application with auto-migration lifespan
- `backend/app/models/{entity_snake}.py` — SQLAlchemy ORM schema for domain entities
- `backend/app/schemas/{entity_snake}.py` — Pydantic v2 validation and response models
- `backend/app/api/{table_name}.py` — Full CRUD database endpoints with search and filters
- `backend/tests/test_api.py` — Complete test suite
- `frontend/src/App.tsx` — Interactive domain console with metrics, table filters, and modals
'''
        files.append({
            "path": "README.md",
            "filename": "README.md",
            "extension": "md",
            "language": "markdown",
            "file_type": "documentation",
            "content": readme_md,
        })

        # 16. Root: docker-compose.yml
        docker_compose_yml = f'''version: '3.8'

services:
  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    container_name: {clean_name}_backend
    restart: always
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: sqlite:///./{clean_name}.db
      SECRET_KEY: super_secure_production_jwt_key_32_chars_long
      CORS_ORIGINS: "http://localhost:5173,http://localhost:3000"

  frontend:
    image: node:20-alpine
    working_dir: /app
    volumes:
      - ./frontend:/app
    command: sh -c "npm install && npm run dev -- --host 0.0.0.0"
    ports:
      - "5173:5173"
    depends_on:
      - backend
'''
        files.append({
            "path": "docker-compose.yml",
            "filename": "docker-compose.yml",
            "extension": "yml",
            "language": "yaml",
            "file_type": "docker",
            "content": docker_compose_yml,
        })

        # 17. Frontend: package.json
        files.append({
            "path": "frontend/package.json",
            "filename": "package.json",
            "extension": "json",
            "language": "json",
            "file_type": "config",
            "content": f'''{{
  "name": "{clean_name}-frontend",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {{
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview"
  }},
  "dependencies": {{
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "lucide-react": "^0.344.0"
  }},
  "devDependencies": {{
    "@types/react": "^18.3.3",
    "@types/react-dom": "^18.3.0",
    "@vitejs/plugin-react": "^4.3.1",
    "tailwindcss": "^3.4.1",
    "typescript": "^5.5.3",
    "vite": "^5.4.1"
  }}
}}
''',
        })

        # 18. Frontend: index.html
        font_family_css = "'JetBrains Mono', monospace" if palette.get('font') == 'font-mono' else "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
        files.append({
            "path": "frontend/index.html",
            "filename": "index.html",
            "extension": "html",
            "language": "html",
            "file_type": "frontend",
            "content": f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{project_name}</title>
    <script src="https://cdn.tailwindcss.com"></script>
  </head>
  <body class="antialiased {palette.get('font', 'font-sans')}" style="background-color: {palette.get('background', '#090D16')}; color: {palette.get('text', '#F9FAFB')};">
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
''',
        })

        # 19. Frontend: src/main.tsx
        files.append({
            "path": "frontend/src/main.tsx",
            "filename": "main.tsx",
            "extension": "tsx",
            "language": "typescript",
            "file_type": "frontend",
            "content": '''import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
''',
        })

        # 20. Frontend: src/index.css
        files.append({
            "path": "frontend/src/index.css",
            "filename": "index.css",
            "extension": "css",
            "language": "css",
            "file_type": "frontend",
            "content": f'''@tailwind base;
@tailwind components;
@tailwind utilities;

:root {{
  --theme-id: "{theme}";
  --theme-name: "{palette.get('name', 'Custom Theme')}";
  --color-primary: {palette.get('primary', '#6366F1')};
  --color-secondary: {palette.get('secondary', '#8B5CF6')};
  --color-accent: {palette.get('accent', '#06B6D4')};
  --color-background: {palette.get('background', '#090D16')};
  --color-surface: {palette.get('surface', '#111827')};
  --color-card-bg: {palette.get('cardBg', '#1E293B')};
  --color-text: {palette.get('text', '#F9FAFB')};
  --color-text-muted: {palette.get('textMuted', '#9CA3AF')};
  --color-border: {palette.get('border', '#374151')};
  --color-glow: {palette.get('glow', 'rgba(99, 102, 241, 0.35)')};
  --color-button-bg: {palette.get('buttonBg', '#6366F1')};
  --color-button-text: {palette.get('buttonText', '#FFFFFF')};
  --color-badge-bg: {palette.get('badgeBg', 'rgba(99, 102, 241, 0.2)')};
  --color-badge-text: {palette.get('badgeText', '#A5B4FC')};
}}

body {{
  margin: 0;
  background-color: {palette.get('background', '#090D16')};
  color: {palette.get('text', '#F9FAFB')};
  font-family: {font_family_css};
  -webkit-font-smoothing: antialiased;
}}
''',
        })

        # 21. Frontend: vite.config.ts
        files.append({
            "path": "frontend/vite.config.ts",
            "filename": "vite.config.ts",
            "extension": "ts",
            "language": "typescript",
            "file_type": "config",
            "content": '''import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true,
  },
});
''',
        })

        # 22. VS Code Configuration: .vscode/launch.json
        files.append({
            "path": ".vscode/launch.json",
            "filename": "launch.json",
            "extension": "json",
            "language": "json",
            "file_type": "config",
            "content": f'''{{
  "version": "0.2.0",
  "configurations": [
    {{
      "name": "🚀 Run FastAPI Backend",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": [
        "app.main:app",
        "--reload",
        "--host",
        "0.0.0.0",
        "--port",
        "8000"
      ],
      "cwd": "${{workspaceFolder}}/backend",
      "jinja": true,
      "justMyCode": true
    }},
    {{
      "name": "🧪 Run Pytest Suite",
      "type": "python",
      "request": "launch",
      "module": "pytest",
      "cwd": "${{workspaceFolder}}/backend"
    }}
  ]
}}
''',
        })

        # 23. VS Code Configuration: .vscode/tasks.json
        files.append({
            "path": ".vscode/tasks.json",
            "filename": "tasks.json",
            "extension": "json",
            "language": "json",
            "file_type": "config",
            "content": f'''{{
  "version": "2.0.0",
  "tasks": [
    {{
      "label": "🚀 Start Full Stack (Run Script)",
      "type": "shell",
      "command": "chmod +x run.sh && ./run.sh",
      "problemMatcher": [],
      "group": {{
        "kind": "build",
        "isDefault": true
      }}
    }},
    {{
      "label": "🟢 Start Backend (FastAPI)",
      "type": "shell",
      "command": "cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000",
      "problemMatcher": []
    }},
    {{
      "label": "💻 Start Frontend (Vite React)",
      "type": "shell",
      "command": "cd frontend && npm install && npm run dev",
      "problemMatcher": []
    }}
  ]
}}
''',
        })

        # 24. One-Click Startup Script for macOS/Linux: run.sh
        files.append({
            "path": "run.sh",
            "filename": "run.sh",
            "extension": "sh",
            "language": "bash",
            "file_type": "script",
            "content": f'''#!/bin/bash
echo "===================================================="
echo "🚀 Launching {project_name} in VS Code"
echo "===================================================="

# 0. Clean up any existing processes on ports 8000 & 5173
lsof -ti:8000,5173 | xargs kill -9 2>/dev/null || true

# 1. Start Backend
echo "📦 Setting up Python backend virtual environment..."
cd backend
python3 -m venv venv 2>/dev/null || python -m venv venv
source venv/bin/activate 2>/dev/null || source venv/Scripts/activate
pip install -r requirements.txt

echo "🟢 Starting FastAPI server at http://localhost:8000..."
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!
cd ..

# 2. Start Frontend
if [ -d "frontend" ]; then
  echo "📦 Installing frontend dependencies..."
  cd frontend
  npm install
  echo "💻 Starting Vite UI at http://localhost:5173..."
  npm run dev &
  FRONTEND_PID=$!
  cd ..
fi

echo "===================================================="
echo "✨ {project_name} is running!"
echo "📡 Backend API:      http://localhost:8000"
echo "📚 Swagger Docs:     http://localhost:8000/docs"
echo "💻 Frontend UI:      http://localhost:5173"
echo "===================================================="
echo "Press [CTRL+C] to stop all servers."

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" SIGINT SIGTERM
wait
''',
        })

        # 25. One-Click Startup Script for Windows: run.bat
        files.append({
            "path": "run.bat",
            "filename": "run.bat",
            "extension": "bat",
            "language": "bat",
            "file_type": "script",
            "content": f'''@echo off
echo ====================================================
echo 🚀 Launching {project_name} in VS Code (Windows)
echo ====================================================

cd backend
if not exist venv (
    echo 📦 Creating Python virtual environment...
    python -m venv venv
)
call venv\\Scripts\\activate.bat
pip install -r requirements.txt
start "Backend (FastAPI)" cmd /k "uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"
cd ..

if exist frontend (
    cd frontend
    call npm install
    start "Frontend (Vite)" cmd /k "npm run dev"
    cd ..
)

echo ====================================================
echo ✨ {project_name} is running!
echo 📡 Backend API:      http://localhost:8000
echo 📚 Swagger Docs:     http://localhost:8000/docs
echo 💻 Frontend UI:      http://localhost:5173
echo ====================================================
''',
        })

        # 26. Environment Variables Example: backend/.env.example
        files.append({
            "path": "backend/.env.example",
            "filename": ".env.example",
            "extension": "env",
            "language": "shell",
            "file_type": "config",
            "content": f'''PROJECT_NAME="{project_name}"
DATABASE_URL="sqlite:///./{clean_name}.db"
SECRET_KEY="development_jwt_secret_key_please_change_in_production_32chars"
CORS_ORIGINS="http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173"
''',
        })

        return files
