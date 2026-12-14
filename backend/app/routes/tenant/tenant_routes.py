import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, UploadFile, status
from PIL import UnidentifiedImageError
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from starlette.concurrency import run_in_threadpool

from app.config.database.app_database import app_session
from app.config.settings.app_settings import AppSettings
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.tenants.tenant_schemas import TenantResponseSchema, UpdateTenantSchema
from app.services.tenants.tenant_service import TenantService
from app.services.user_service import CurrentUser
from app.utils.image_processing import delete_profile_image, process_image

tenant_router = APIRouter()
tenant_service = TenantService()


@tenant_router.get(
    "/{user_id}", status_code=status.HTTP_200_OK, response_model=TenantResponseSchema
)
async def get_current_tenant(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get the current tenant base on the logged in user"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to update the record",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == current_user.id)
    )

    tenant = statement.scalars().first()

    return tenant


@tenant_router.patch(
    "/{user_id}/update-tenant",
    response_model=TenantResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def update_tenant_details(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    tenant_data: UpdateTenantSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will use this to update the tenant details"""

    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authorized to update the record",
            headers={"WWW-Authenticate": "Bearer"},
        )

    tenant_to_update = await tenant_service.get_current_tenant(
        current_user=current_user, session=session
    )

    if not tenant_to_update:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Tenant not found",
        )

    tenant_data_dict = tenant_data.model_dump(exclude_unset=True)

    for keys, values in tenant_data_dict.items():
        setattr(tenant_to_update, keys, values)

    await session.commit()
    return tenant_to_update


@tenant_router.patch(
    "/{user_id}/update-profile",
    response_model=TenantResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def upload_profile_picture(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    file: UploadFile,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will update the profile photo"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not Authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    tenant = await tenant_service.get_current_tenant(
        current_user=current_user, session=session
    )

    content = await file.read()

    if len(content) > AppSettings.maximum_image_file_size:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"The file is too big. The maximum allowed size is: {AppSettings.maximum_image_file_size}MB",
        )

    try:
        filename = await run_in_threadpool(process_image, content=content)
    except UnidentifiedImageError as err:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid image file. Please upload a valid image file (JPEG, JPG, PNG)",
        ) from err

    old_filename = tenant.profile_image_name
    tenant.profile_image_name = filename

    await session.commit()
    await session.refresh(tenant)

    if old_filename:
        delete_profile_image(old_filename)
    return tenant
