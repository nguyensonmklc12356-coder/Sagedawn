from typing import List, Optional
from urllib.parse import urlencode

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import (
    AuthConfigOut,
    AuthTokenResponse,
    ClaimGuestDataIn,
    ClaimGuestDataOut,
    DevLoginIn,
    GoogleTokenIn,
    OAuthExchangeIn,
    RefreshTokenIn,
    UserOut,
    UserProfilePatchIn,
)
from ..services.auth_service import (
    build_auth_token_response,
    claim_guest_data,
    consume_oauth_exchange_jti,
    consume_oauth_nonce,
    create_oauth_exchange_code,
    create_oauth_state_token,
    decode_token,
    exchange_google_code,
    get_app_env,
    get_client_session_id,
    get_current_user,
    get_frontend_url,
    get_google_client_id,
    get_google_redirect_uri,
    is_dev_auth_enabled,
    is_google_oauth_enabled,
    update_user_profile,
    upsert_user,
    user_to_out,
    verify_google_id_token,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.get("/config", response_model=AuthConfigOut)
def get_auth_config():
    return AuthConfigOut(
        google_enabled=is_google_oauth_enabled(),
        dev_login_enabled=is_dev_auth_enabled(),
    )


@router.get("/google/login")
def google_login():
    if not is_google_oauth_enabled():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth chưa được cấu hình. Dùng chế độ đăng nhập thử (Dev) trên môi trường local.",
        )
    state = create_oauth_state_token()
    nonce = str(decode_token(state, expected_type="oauth_state").get("nonce") or "")
    params = {
        "client_id": get_google_client_id(),
        "redirect_uri": get_google_redirect_uri(),
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "offline",
        "prompt": "select_account",
    }
    auth_url = f"https://accounts.google.com/o/oauth2/v2/auth?{urlencode(params)}"
    resp = RedirectResponse(url=auth_url, status_code=status.HTTP_302_FOUND)
    if nonce:
        resp.set_cookie(
            key="sagedawn_oauth_state",
            value=nonce,
            max_age=300,
            httponly=True,
            samesite="lax",
            secure=(get_app_env() == "production"),
        )
    return resp


def _extract_oauth_state_cookies(request: Request) -> List[str]:
    values: List[str] = []
    raw_header = request.headers.get("cookie") or ""
    for part in raw_header.split(";"):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        if k.strip() == "sagedawn_oauth_state":
            values.append(v.strip().strip('"'))
    parsed_cookie = request.cookies.get("sagedawn_oauth_state")
    if parsed_cookie is not None and parsed_cookie not in values:
        values.append(parsed_cookie)
    return values


@router.get("/google/callback")
def google_callback(
    request: Request,
    code: Optional[str] = Query(default=None),
    state: Optional[str] = Query(default=None),
    error: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    if error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Google OAuth bị từ chối: {error}")
    if not code or not state:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Thiếu code hoặc state từ Google OAuth")

    claims = decode_token(state, expected_type="oauth_state")
    nonce = claims.get("nonce")
    if not nonce:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="OAuth state thiếu nonce hợp lệ")

    cookie_values = _extract_oauth_state_cookies(request)
    if any(cv != nonce for cv in cookie_values):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="OAuth state cookie không khớp")

    consume_oauth_nonce(str(nonce))
    info = exchange_google_code(code)

    user = upsert_user(
        db,
        email=info["email"],
        full_name=info.get("name") or info["email"].split("@")[0],
        auth_provider="google",
        google_sub=info.get("sub"),
        avatar_url=info.get("picture"),
    )
    oauth_code = create_oauth_exchange_code(user)
    redirect_target = f"{get_frontend_url()}/?{urlencode({'oauth_code': oauth_code})}"
    resp = RedirectResponse(url=redirect_target, status_code=status.HTTP_302_FOUND)
    resp.delete_cookie("sagedawn_oauth_state")
    return resp


@router.post("/oauth-exchange", response_model=AuthTokenResponse)
def oauth_exchange(
    payload: OAuthExchangeIn,
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    claims = decode_token(payload.code, expected_type="oauth_exchange")
    consume_oauth_exchange_jti(claims.get("jti"), raw_token=payload.code)
    user_id = claims.get("sub")
    user = db.query(User).filter(User.id == user_id, User.is_active.is_(True)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Tài khoản không tồn tại")
    claim_guest_data(db, user.id, client_session_id)
    return build_auth_token_response(user)


@router.post("/google/token", response_model=AuthTokenResponse)
def google_token_login(
    payload: GoogleTokenIn,
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    info = verify_google_id_token(payload.id_token)
    user = upsert_user(
        db,
        email=info["email"],
        full_name=info.get("name") or info["email"].split("@")[0],
        auth_provider="google",
        google_sub=info.get("sub"),
        avatar_url=info.get("picture"),
    )
    claim_guest_data(db, user.id, client_session_id)
    return build_auth_token_response(user)


@router.post("/dev-login", response_model=AuthTokenResponse)
def dev_login(
    payload: Optional[DevLoginIn] = Body(default=None),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    if not is_dev_auth_enabled():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chế độ đăng nhập thử (Dev) bị tắt trên môi trường hiện tại.",
        )

    data = payload or DevLoginIn()
    explicit_fields = set(payload.model_fields_set) if payload is not None else set()
    update_explicit = bool(explicit_fields & {"full_name", "role", "grade"})
    explicit_grade_provided = "grade" in explicit_fields and data.grade in (10, 11, 12)
    onboarding_flag: Optional[bool] = True if explicit_grade_provided else None

    user = upsert_user(
        db,
        email=data.email,
        full_name=data.full_name,
        auth_provider="dev",
        role=data.role,
        grade=data.grade,
        update_explicit_fields=update_explicit,
        onboarding_completed=onboarding_flag,
    )
    claim_guest_data(db, user.id, client_session_id)
    return build_auth_token_response(user)


@router.post("/claim-guest-data", response_model=ClaimGuestDataOut)
def claim_guest_data_endpoint(
    payload: Optional[ClaimGuestDataIn] = Body(default=None),
    current_user: User = Depends(get_current_user),
    header_cid: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    cid = (
        payload.client_session_id if payload and payload.client_session_id else None
    ) or header_cid
    return claim_guest_data(db, current_user.id, cid)


@router.post("/refresh", response_model=AuthTokenResponse)
def refresh_tokens(payload: RefreshTokenIn, db: Session = Depends(get_db)):
    claims = decode_token(payload.refresh_token, expected_type="refresh")
    user_id = claims.get("sub")
    user = db.query(User).filter(User.id == user_id, User.is_active.is_(True)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token không hợp lệ")
    return build_auth_token_response(user)


@router.get("/me", response_model=UserOut)
def get_me(current_user: User = Depends(get_current_user)):
    return user_to_out(current_user)


@router.patch("/me", response_model=UserOut)
def patch_me(
    payload: UserProfilePatchIn,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return update_user_profile(db, current_user, payload)


@router.post("/onboarding/skip", response_model=UserOut)
def skip_onboarding(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    current_user.onboarding_completed = True
    db.commit()
    db.refresh(current_user)
    return user_to_out(current_user)


@router.post("/logout")
def logout():
    return {"ok": True}
