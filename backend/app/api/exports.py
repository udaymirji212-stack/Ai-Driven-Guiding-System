import os
import shutil
import subprocess
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse, JSONResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.deps import get_user_project
from app.models.project import Project
from app.models.generated_file import GeneratedFile
from app.models.documentation import DocumentationItem
from app.services.zip_export_service import ZipExportService

router = APIRouter(prefix="/projects/{project_id}/export", tags=["Project Export"])


@router.get("/zip")
def download_project_zip(
    project: Project = Depends(get_user_project),
    db: Session = Depends(get_db)
):
    files = db.query(GeneratedFile).filter(GeneratedFile.project_id == project.id).all()
    docs = db.query(DocumentationItem).filter(DocumentationItem.project_id == project.id).all()

    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot export empty project. Please generate codebase files before downloading."
        )

    zip_buffer = ZipExportService.create_project_zip(
        project_name=project.name,
        files=files,
        docs=docs
    )

    clean_filename = f"{project.name.lower().replace(' ', '_')}_source.zip"

    # Mark project as completed upon successful export
    project.status = "completed"
    project.current_stage = "completed"
    db.commit()

    return StreamingResponse(
        zip_buffer,
        media_type="application/zip",
        headers={
            "Content-Disposition": f"attachment; filename={clean_filename}",
            "Access-Control-Expose-Headers": "Content-Disposition",
        }
    )


@router.post("/open-vscode")
def open_in_vscode(
    project: Project = Depends(get_user_project),
    db: Session = Depends(get_db)
):
    files = db.query(GeneratedFile).filter(GeneratedFile.project_id == project.id).all()
    docs = db.query(DocumentationItem).filter(DocumentationItem.project_id == project.id).all()

    if not files:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot open empty project. Please generate codebase files first."
        )

    sanitized_folder = project.name.lower().replace(" ", "_").replace("/", "_")
    user_home = os.path.expanduser("~")
    export_base_dir = os.path.join(user_home, "Desktop", "exported_projects")
    target_dir = os.path.join(export_base_dir, sanitized_folder)

    os.makedirs(target_dir, exist_ok=True)

    # 1. Write all source files
    for f in files:
        rel_path = f.path.lstrip("/")
        full_dest = os.path.join(target_dir, rel_path)
        os.makedirs(os.path.dirname(full_dest), exist_ok=True)
        with open(full_dest, "w", encoding="utf-8") as out_file:
            out_file.write(f.content)
        
        # Ensure executable permission for run.sh
        if rel_path.endswith(".sh"):
            try:
                os.chmod(full_dest, 0o755)
            except Exception:
                pass

    # 2. Write all documentation files
    docs_dir = os.path.join(target_dir, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    for d in docs:
        doc_filename = f"{d.doc_type.upper()}.md"
        dest_path = os.path.join(docs_dir, doc_filename)
        if d.doc_type.lower() == "readme":
            dest_path = os.path.join(target_dir, "README.md")
        with open(dest_path, "w", encoding="utf-8") as doc_file:
            doc_file.write(d.markdown_content)

    # 3. Launch VS Code
    vscode_launched = False
    try:
        # Try `code` command in PATH
        subprocess.Popen(["code", target_dir], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        vscode_launched = True
    except Exception:
        # Try macOS open with vscode URL or application
        try:
            subprocess.Popen(["open", "-a", "Visual Studio Code", target_dir], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            vscode_launched = True
        except Exception:
            pass

    vscode_uri = f"vscode://file/{target_dir}"

    return {
        "status": "success",
        "project_name": project.name,
        "local_path": target_dir,
        "vscode_uri": vscode_uri,
        "vscode_launched": vscode_launched,
        "run_command": "chmod +x run.sh && ./run.sh",
        "message": f"Project scaffolded at {target_dir} and opened in VS Code!"
    }

