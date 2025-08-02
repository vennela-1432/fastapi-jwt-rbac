from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from lib.database import get_session
from lib.models import Project, ProjectCreate
from utils.security import get_current_user, require_role
from typing import List

router = APIRouter()

# GET /projects - accessible by all authenticated users
@router.get("/projects", response_model=List[Project])
def list_projects(
    session: Session = Depends(get_session),
    user=Depends(get_current_user)
):
    return session.exec(select(Project)).all()

# POST /projects - only admin can create
@router.post("/projects", response_model=Project)
def create_project(
    project: ProjectCreate,
    session: Session = Depends(get_session),
    user=Depends(require_role("admin"))
):
    new_project = Project(
        name=project.name,
        description=project.description,
        created_by=user.id  # admin who created this
    )
    session.add(new_project)
    session.commit()
    session.refresh(new_project)
    return new_project

# PUT /projects/{id} - only admin can update
@router.put("/projects/{project_id}", response_model=Project)
def update_project(
    project_id: int,
    project: ProjectCreate,
    session: Session = Depends(get_session),
    user=Depends(require_role("admin"))
):
    db_project = session.get(Project, project_id)
    if not db_project:
        raise HTTPException(status_code=404, detail="Project not found")

    db_project.name = project.name
    db_project.description = project.description
    session.commit()
    session.refresh(db_project)
    return db_project

# DELETE /projects/{id} - only admin can delete
@router.delete("/projects/{project_id}")
def delete_project(
    project_id: int,
    session: Session = Depends(get_session),
    user=Depends(require_role("admin"))
):
    project = session.get(Project, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    session.delete(project)
    session.commit()
    return {"message": "Project deleted"}
