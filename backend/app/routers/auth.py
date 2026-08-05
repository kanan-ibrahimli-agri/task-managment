from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.db.session import get_db
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
)
from app.schemas.user import UserResponse
from app.services.auth_service import AuthService
from fastapi.security import OAuth2PasswordRequestForm

router = APIRouter(
    prefix="/api/v1/auth",
    tags=["Authentication"]
)

service = AuthService()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db),
):
    return service.register(
        db,
        request
    )


@router.post(
    "/login",
    response_model=TokenResponse,
)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db),
):
    return service.login(
        db,
        request
    )

@router.post(
    "/token",
    response_model=TokenResponse,
)
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    request = LoginRequest(
        email=form_data.username,
        password=form_data.password,
    )

    return service.login(
        db,
        request,
    )

@router.get(
    "/me",
    response_model=UserResponse,
)
def me(
    current_user=Depends(get_current_user),
):
    return current_user