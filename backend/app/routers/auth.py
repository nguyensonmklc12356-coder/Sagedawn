import hmac
from typing import List, Optional
from urllib.parse import urlencode, urlsplit

from fastapi import APIRouter, Body, Depends, HTTPException, Query, Request, Response, status
from fastapi.responses import JSONResponse, RedirectResponse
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
    LogoutIn,
    OAuthExchangeIn,
    UserOut,
    UserProfilePatchIn,
)
from ..security import enforce_rate_limit, extract_cookie_values
from ..services.auth_service import (
    OAUTH_STATE_COOKIE_NAME,
    REFRESH_COOKIE_NAME,
    _banned_exception,
    build_auth_token_response,
    claim_guest_data,
    clear_auth_cookies,
    clear_oauth_state_cookie,
    consume_oauth_exchange_jti,
    consume_oauth_nonce,
    create_oauth_exchange_code,
    create_oauth_state_token,
    decode_token,
    enforce_csrf_and_origin,
    exchange_google_code,
    get_client_session_id,
    get_current_user,
    get_frontend_url,
    get_google_client_id,
    get_google_redirect_uri,
    get_optional_user,
    is_dev_auth_enabled,
    is_google_oauth_enabled,
    resolve_claim_session_id,
    resolve_user_from_refresh_cookie,
    revoke_all_user_sessions,
    revoke_refresh_token_family,
    rotate_refresh_session,
    set_oauth_state_cookie,
    update_user_profile,
    upsert_user,
    user_to_out,
    verify_google_id_token,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])


def _resolve_google_login_url() -> Optional[str]:
    if not is_google_oauth_enabled():
        return None
    parsed = urlsplit(get_google_redirect_uri())
    scheme = (parsed.scheme or "").lower()
    netloc = (parsed.netloc or "").strip()
    if scheme not in ("http", "https") or not netloc or "@" in netloc:
        return None
    return f"{scheme}://{netloc}/api/auth/google/login"


@router.get("/config", response_model=AuthConfigOut)
def get_auth_config():
    return AuthConfigOut(
        google_enabled=is_google_oauth_enabled(),
        dev_login_enabled=is_dev_auth_enabled(),
        google_login_url=_resolve_google_login_url(),
    )


@router.get("/google/login")
def google_login(request: Request):
    enforce_rate_limit(request, "oauth_login", max_requests=20, window_seconds=60)
    if not is_google_oauth_enabled():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth chưa được cấu hình. Dùng chế độ đăng nhập thử (Dev) trên môi trường local.",
        )
    parsed_cb = urlsplit(get_google_redirect_uri())
    cb_scheme = (parsed_cb.scheme or "").lower()
    cb_netloc = (parsed_cb.netloc or "").strip().lower()
    fwd_host = (request.headers.get("x-forwarded-host") or "").split(",")[0].strip().lower()
    if (
        cb_scheme in ("http", "https")
        and cb_netloc
        and "@" not in cb_netloc
        and fwd_host
        and fwd_host != cb_netloc
    ):
        return RedirectResponse(
            url=f"{cb_scheme}://{cb_netloc}/api/auth/google/login",
            status_code=status.HTTP_302_FOUND,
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
        set_oauth_state_cookie(resp, nonce)
    return resp


def _extract_oauth_state_cookies(request: Request) -> List[str]:
    return extract_cookie_values(request, OAUTH_STATE_COOKIE_NAME)


@router.get("/google/callback")
def google_callback(
    request: Request,
    code: Optional[str] = Query(default=None),
    state: Optional[str] = Query(default=None),
    error: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "oauth_callback", max_requests=20, window_seconds=60)
    if error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Google OAuth bị từ chối")
    if not code or not state:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Thiếu code hoặc state từ Google OAuth")

    claims = decode_token(state, expected_type="oauth_state")
    nonce = claims.get("nonce")
    if not nonce:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="OAuth state thiếu nonce hợp lệ")

    cookie_values = _extract_oauth_state_cookies(request)
    nonce_bytes = str(nonce).encode("utf-8")
    if not cookie_values or any(
        not hmac.compare_digest(cv.encode("utf-8"), nonce_bytes) for cv in cookie_values
    ):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="OAuth state cookie không hợp lệ hoặc bị thiếu")

    consume_oauth_nonce(db, str(nonce))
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
    # Deliver single-use exchange code in URL fragment so it never leaks to HTTP logs / Referer
    redirect_target = f"{get_frontend_url()}/#{urlencode({'oauth_code': oauth_code})}"
    resp = RedirectResponse(url=redirect_target, status_code=status.HTTP_302_FOUND)
    clear_oauth_state_cookie(resp)
    return resp


@router.post("/oauth-exchange", response_model=AuthTokenResponse)
def oauth_exchange(
    request: Request,
    response: Response,
    payload: OAuthExchangeIn,
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "oauth_exchange", max_requests=20, window_seconds=60)
    claims = decode_token(payload.code, expected_type="oauth_exchange")
    consume_oauth_exchange_jti(db, claims.get("jti"), raw_token=payload.code)
    user_id = claims.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Tài khoản không tồn tại")
    if not user.is_active:
        raise _banned_exception(user)
    claim_guest_data(db, user.id, client_session_id)
    return build_auth_token_response(db, user, response)


@router.post("/google/token", response_model=AuthTokenResponse)
def google_token_login(
    request: Request,
    response: Response,
    payload: GoogleTokenIn,
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "google_token", max_requests=20, window_seconds=60)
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
    return build_auth_token_response(db, user, response)


@router.post("/dev-login", response_model=AuthTokenResponse)
def dev_login(
    request: Request,
    response: Response,
    payload: Optional[DevLoginIn] = Body(default=None),
    client_session_id: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "dev_login", max_requests=30, window_seconds=60)
    if not is_dev_auth_enabled():
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chế độ đăng nhập thử (Dev) bị tắt trên môi trường hiện tại.",
        )

    data = payload or DevLoginIn()
    explicit_fields = set(payload.model_fields_set) if payload is not None else set()
    update_explicit = bool(explicit_fields & {"full_name", "grade"})
    explicit_grade_provided = "grade" in explicit_fields and data.grade in (10, 11, 12)
    onboarding_flag: Optional[bool] = True if explicit_grade_provided else None

    user = upsert_user(
        db,
        email=data.email,
        full_name=data.full_name,
        auth_provider="dev",
        grade=data.grade,
        update_explicit_fields=update_explicit,
        onboarding_completed=onboarding_flag,
    )
    claim_guest_data(db, user.id, client_session_id)
    return build_auth_token_response(db, user, response)


@router.post("/claim-guest-data", response_model=ClaimGuestDataOut)
def claim_guest_data_endpoint(
    request: Request,
    payload: Optional[ClaimGuestDataIn] = Body(default=None),
    current_user: User = Depends(get_current_user),
    header_cid: Optional[str] = Depends(get_client_session_id),
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "claim_guest", max_requests=15, window_seconds=60, subject_key=current_user.id)
    body_cid = payload.client_session_id if payload else None
    cid = resolve_claim_session_id(header_cid, body_cid)
    return claim_guest_data(db, current_user.id, cid)


@router.post("/refresh", response_model=AuthTokenResponse)
def refresh_tokens(
    request: Request,
    response: Response,
    db: Session = Depends(get_db),
):
    enforce_rate_limit(request, "auth_refresh", max_requests=30, window_seconds=60)
    enforce_csrf_and_origin(request)
    refresh_values = extract_cookie_values(request, REFRESH_COOKIE_NAME)
    raw_refresh = refresh_values[0] if refresh_values and refresh_values[0] else None
    if not raw_refresh:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thiếu refresh cookie hợp lệ",
        )
    try:
        user, new_raw, new_csrf = rotate_refresh_session(db, raw_refresh)
    except HTTPException as exc:
        err_headers = dict(exc.headers or {})
        err_resp = JSONResponse(
            status_code=exc.status_code,
            content={
                "detail": exc.detail,
                "code": (
                    err_headers.get("X-Error-Code")
                    or err_headers.get("x-error-code")
                    or "auth_refresh_failed"
                ),
            },
            headers=err_headers,
        )
        clear_auth_cookies(err_resp)
        return err_resp

    return build_auth_token_response(
        db,
        user,
        response,
        raw_refresh=new_raw,
        csrf_token=new_csrf,
    )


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
def logout(
    request: Request,
    response: Response,
    all_devices_query: bool = Query(default=False, alias="all_devices"),
    payload: Optional[LogoutIn] = Body(default=None),
    optional_user: Optional[User] = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    enforce_csrf_and_origin(request)
    refresh_values = extract_cookie_values(request, REFRESH_COOKIE_NAME)
    raw_refresh = refresh_values[0] if refresh_values and refresh_values[0] else None
    all_devices = all_devices_query or bool(payload and payload.all_devices)
    if all_devices:
        target_user = optional_user or resolve_user_from_refresh_cookie(db, raw_refresh)
        if target_user is None:
            err_resp = JSONResponse(
                status_code=status.HTTP_401_UNAUTHORIZED,
                content={
                    "detail": "Phiên đăng nhập không hợp lệ hoặc đã hết hạn để đăng xuất khỏi mọi thiết bị."
                },
            )
            clear_auth_cookies(err_resp)
            return err_resp
        revoke_all_user_sessions(db, target_user, bump_token_version=True)
    elif raw_refresh:
        revoke_refresh_token_family(db, raw_refresh)
    clear_auth_cookies(response)
    return {"ok": True}
