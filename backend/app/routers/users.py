from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import DashboardOut, UserOut, UserProfilePatchIn
from ..services.auth_service import (
    get_client_session_id,
    get_current_user,
    get_optional_user,
    update_user_profile,
)
from ..services.dashboard_service import build_user_dashboard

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
