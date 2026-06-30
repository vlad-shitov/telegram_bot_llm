from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from app.api.deps import get_auth_uc, get_current_user_id
from app.schemas.auth import RegisterRequest, TokenResponse
from app.schemas.user import UserPublic
from app.usecases.auth import AuthUseCase

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
async def register(
    request: RegisterRequest,
    usecase: AuthUseCase = Depends(get_auth_uc),
) -> UserPublic:
    user = await usecase.register(request.email, request.password)
    return user


@router.post("/login", response_model=TokenResponse)
async def login(
    form: OAuth2PasswordRequestForm = Depends(),
    usecase: AuthUseCase = Depends(get_auth_uc),
) -> TokenResponse:
    access_token = await usecase.login(email=form.username, password=form.password)
    return TokenResponse(access_token=access_token, token_type="bearer")


@router.get("/me", response_model=UserPublic)
async def get_me(
    user_id: int = Depends(get_current_user_id),
    usecase: AuthUseCase = Depends(get_auth_uc),
) -> UserPublic:
    return await usecase.me(user_id)
