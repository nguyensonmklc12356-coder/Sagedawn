import uuid
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Lesson, SavedSimulation, User
from ..schemas import SavedSimulationCreateIn, SavedSimulationOut
from ..services.auth_service import get_client_session_id, get_optional_user

router = APIRouter(prefix="/api", tags=["simulations"])


def _sim_to_out(item: SavedSimulation) -> SavedSimulationOut:
    return SavedSimulationOut(
        id=item.id,
        lesson_id=item.lesson_id,
        sim_type=item.sim_type,
        title=item.title,
        author_role=item.author_role,
        description=item.description,
        params_json=item.params_json or {},
        is_system=bool(getattr(item, "is_system", False)),
        created_at=item.created_at,
    )


def _apply_simulation_visibility(query, user: Optional[User], client_session_id: Optional[str]):
    if user is not None:
        return query.filter(
            or_(SavedSimulation.is_system.is_(True), SavedSimulation.user_id == user.id)
        )
    if client_session_id is not None:
        return query.filter(
            or_(
                SavedSimulation.is_system.is_(True),
                (
                    SavedSimulation.user_id.is_(None)
                    & (SavedSimulation.client_session_id == client_session_id)
                ),
            )
        )
    return query.filter(SavedSimulation.is_system.is_(True))


@router.get("/simulations", response_model=List[SavedSimulationOut])
def list_simulations(
    lesson_id: Optional[str] = Query(default=None),
    sim_type: Optional[str] = Query(default=None),
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    query = _apply_simulation_visibility(db.query(SavedSimulation), user, client_session_id)
    if lesson_id:
        query = query.filter(SavedSimulation.lesson_id == lesson_id)
    if sim_type:
        query = query.filter(SavedSimulation.sim_type == sim_type)
    items = query.order_by(SavedSimulation.created_at.desc()).all()
    return [_sim_to_out(item) for item in items]


@router.post("/simulations", response_model=SavedSimulationOut, status_code=201)
def create_simulation(
    payload: SavedSimulationCreateIn,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    if payload.lesson_id:
        exists = db.query(Lesson.id).filter(Lesson.id == payload.lesson_id).first()
        if not exists:
            raise HTTPException(status_code=404, detail="Không tìm thấy bài học liên kết")

    sim = SavedSimulation(
        id=f"sim-{uuid.uuid4().hex[:10]}",
        lesson_id=payload.lesson_id,
        user_id=user.id if user is not None else None,
        client_session_id=None if user is not None else client_session_id,
        is_system=False,
        sim_type=payload.sim_type,
        title=payload.title.strip(),
        author_role=payload.author_role,
        description=payload.description.strip(),
        params_json=payload.params_json or {},
    )
    db.add(sim)
    db.commit()
    db.refresh(sim)
    return _sim_to_out(sim)


@router.delete("/simulations/{sim_id}")
def delete_simulation(
    sim_id: str,
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    sim = db.query(SavedSimulation).filter(SavedSimulation.id == sim_id).first()
    if not sim:
        raise HTTPException(status_code=404, detail="Không tìm thấy cấu hình mô phỏng")

    if sim.is_system and not (user is not None and user.role == "admin"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Không thể xóa cấu hình mô phỏng mặc định của hệ thống",
        )
    if sim.user_id is not None:
        if user is None or (user.id != sim.user_id and user.role != "admin"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa cấu hình mô phỏng này",
            )
    elif sim.client_session_id is not None:
        if client_session_id != sim.client_session_id and not (user is not None and user.role == "admin"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa cấu hình mô phỏng này",
            )
    else:
        if user is not None and user.role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa cấu hình mô phỏng này",
            )
        if client_session_id is not None and not (user is not None and user.role == "admin"):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Không có quyền xóa cấu hình mô phỏng này",
            )

    db.delete(sim)
    db.commit()
    return {"ok": True, "deleted_id": sim_id}

