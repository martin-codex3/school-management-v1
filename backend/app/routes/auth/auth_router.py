import uuid
from datetime import UTC, datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession

from app.config.database.app_database import app_session
from app.config.settings.app_settings import AppSettings
from app.models.application_user.application_user import ApplicationUser
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.application_users.application_user_schemas import (
    ApplicationUserResponse,
)
from app.schemas.authentication.create_account_schema import (
    CreateAccountSchema,
)
from app.schemas.tenants.tenant_schemas import TenantResponseSchema
from app.services.authentication.authentication_service import AuthenticationService
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser
from app.utils.password_management import verify_hashed_password
from app.utils.token_management import Token, create_jwt_token

auth_router = APIRouter()
authentication_service = AuthenticationService()
tenant_service = TenantService()


@auth_router.post(
    "/create-account", status_code=status.HTTP_200_OK, response_model=Token
)
async def create_tenant_account(
    data: CreateAccountSchema, session: Annotated[AsyncSession, Depends(app_session)]
):
    """This will create the tenant account"""
    role = await authentication_service.check_if_role_exists(session=session)

    if not role:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Role not found"
        )

    user_exists = await authentication_service.check_if_user_exists(
        application_user_data=data, session=session
    )

    if user_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The provided credentials already taken",
        )

    # we will check if the tenant already exists
    tenant = await tenant_service.check_tenant_email(tenant_data=data, session=session)

    if tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School with those details already exists",
        )

    # we will check the school name here
    tenant = await tenant_service.check_tenant_name(tenant_data=data, session=session)

    if tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="School with those details already exists",
        )

    # we will create the account here
    new_account = await authentication_service.create_new_tenant_account(
        new_account_data=data, session=session
    )

    return new_account


@auth_router.post("/token", status_code=status.HTTP_200_OK, response_model=Token)
async def sign_user_in(
    user_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Annotated[AsyncSession, Depends(app_session)],
):
    # we will first get the user
    statement = await session.execute(
        select(ApplicationUser).where(ApplicationUser.email == user_data.username)
    )

    user = statement.scalars().first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # we will check if the passwor id valid
    if not verify_hashed_password(user_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Provided password is incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will get the tenant here
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == user.id)
    )

    tenant = statement.scalars().first()

    user_data = {
        "sub": str(user.id),
        "tenant_id": str(tenant.id),
        "jti": str(uuid.uuid4()),
        "aud": AppSettings.audience,
        "iss": AppSettings.issuer,
        "iat": datetime.now(UTC),
    }

    expires_delta = timedelta(days=AppSettings.access_token_expiry_days)
    access_token = create_jwt_token(data=user_data, expires_delta=expires_delta)
    return Token(access_token=access_token, token_type="bearer")


@auth_router.get(
    "/me", status_code=status.HTTP_200_OK, response_model=ApplicationUserResponse
)
async def get_current_user(current_user: CurrentUser):
    return current_user


@auth_router.get(
    "/tenant", status_code=status.HTTP_200_OK, response_model=TenantResponseSchema
)
async def get_user_tenant(
    current_user: CurrentUser, session: Annotated[AsyncSession, Depends(app_session)]
):
    """We will get the tenant for the authenticated user"""
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(ApplicationUser.id == current_user.id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return tenant
