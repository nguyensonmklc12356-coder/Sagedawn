from typing import Literal, Optional

from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, Request, UploadFile, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import DashboardOut, LeaderboardOut, UserOut, UserProfilePatchIn
from ..security import enforce_rate_limit
from ..services.auth_service import (
    get_client_session_id,
    get_current_user,
    get_optional_user,
    update_user_profile,
    user_to_out,
)
from ..services.dashboard_service import build_leaderboard, build_user_dashboard
from ..services.storage_service import MAX_PROFILE_MEDIA_BYTES, save_uploaded_bytes

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/me/dashboard", response_model=DashboardOut)
def get_my_dashboard(
    user: Optional[User] = Depends(get_optional_user),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    return build_user_dashboard(db, user, client_session_id)


@router.patch("/me", response_model=UserOut)
def patch_user_me(
    payload: UserProfilePatchIn,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return update_user_profile(db, current_user, payload)


@router.post("/me/media", response_model=UserOut)
async def upload_profile_media(
    request: Request,
    kind: Literal["avatar", "banner"] = Form(...),
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "profile_media", max_requests=10, window_seconds=60, subject_key=current_user.id)
    filename = file.filename or f"{kind}.png"
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in {".png", ".jpg", ".jpeg", ".webp"}:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Chỉ hỗ trợ ảnh PNG, JPG, JPEG hoặc WEBP.",
        )
    content = await file.read(MAX_PROFILE_MEDIA_BYTES + 1)
    if len(content) > MAX_PROFILE_MEDIA_BYTES:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail="Ảnh đại diện/ảnh bìa vượt quá giới hạn 5 MB.",
        )
    stored = save_uploaded_bytes(
        data=content,
        filename=filename,
        mime_type=None,
        subdir="profiles",
        max_bytes=MAX_PROFILE_MEDIA_BYTES,
    )
    if kind == "avatar":
        current_user.avatar_url = stored.file_url
    else:
        current_user.banner_url = stored.file_url
    db.commit()
    db.refresh(current_user)
    return user_to_out(current_user)


@router.get("/leaderboard", response_model=LeaderboardOut)
def get_leaderboard(
    grade: Optional[int] = Query(default=None, ge=10, le=12),
    sort_by: Literal["xp", "streak"] = Query(default="xp"),
    limit: int = Query(default=50, ge=1, le=100),
    user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    return build_leaderboard(db, user, grade=grade, sort_by=sort_by, limit=limit)
