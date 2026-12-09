import uuid
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import selectinload

from app.config.database.app_database import app_session
from app.models.academic_terms.academic_term import AcademicTerm
from app.models.academic_years.academic_years import AcademicYear
from app.models.tenant.tenant import Tenant
from app.models.tenant_user.tenant_user import TenantUser
from app.schemas.academic_terms.academic_term_schemas import (
    AcademicTermResponseSchema,
    CreateAcademicTermSchema,
    UpdateAcademicTermSchema,
)
from app.services.user_service import CurrentUser

academic_terms_router = APIRouter()


@academic_terms_router.post(
    "/{user_id}/create-academic-term/{academic_year_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=AcademicTermResponseSchema,
)
async def crate_academic_term(
    user_id: uuid.UUID,
    academic_year_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_data: CreateAcademicTermSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the academic terms"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticate",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(AcademicYear).options(selectinload(AcademicYear.academic_terms))
    )

    academic_terms = statement.scalars().all()

    if len(academic_terms) >= 4:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You cannot have more 4 academic terms per one academic year",
        )

    if academic_term_data.start_date > academic_term_data.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Starting date cannot exceed the end date",
        )

    if academic_term_data.start_date == academic_term_data.end_date:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Enter valid duration between the dates",
        )

    # we will get the tenant
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, TenantUser.tenant_id == Tenant.id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Tenant not found"
        )

    # we will check for duplicates
    statement = await session.execute(
        select(AcademicTerm).where(
            func.lower(AcademicTerm.name) == academic_term_data.name.lower()
        )
    )

    academic_term = statement.scalars().first()

    if academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="That academic term already created",
        )

    # we will check if the sequence already exists
    statement = await session.execute(
        select(AcademicTerm.sequence).where(
            AcademicTerm.sequence == academic_term_data.sequence
        )
    )

    academic_term_sequence = statement.scalars().first()

    if academic_term_sequence:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="That academic term sequence already created",
        )

    # we will get the associated academic term here
    statement = await session.execute(
        select(AcademicYear).where(AcademicYear.id == academic_year_id)
    )

    academic_year = statement.scalars().first()

    if not academic_year:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="That academic year is unavailable",
        )

    # we will transform the payload here
    academic_term_dict = academic_term_data.model_dump()
    new_academic_term = AcademicTerm(**academic_term_dict)
    new_academic_term.academic_year = academic_year
    new_academic_term.tenant = tenant

    # we will assign the tenant_id and the dates here
    session.add(new_academic_term)
    await session.commit()
    await session.refresh(new_academic_term)
    return new_academic_term


# for fetching all the academic terms
@academic_terms_router.get(
    "/{user_id}/all-academic-terms",
    response_model=list[AcademicTermResponseSchema],
)
async def get_all_academic_terms(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get all the academic terms"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticate",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # we will fetch the tenant
    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, Tenant.id == TenantUser.tenant_id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to get thet tenant"
        )

    # we will fetch all the academic terms based on the
    statement = await session.execute(
        select(AcademicTerm).where(AcademicTerm.tenant_id == Tenant.id).order_by()
    )

    academic_terms = statement.scalars().all()

    return academic_terms


# fetching the academic term based on the id
@academic_terms_router.get(
    "/{user_id}/academic-term-details/{academic_term_id}",
    response_model=AcademicTermResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def get_single_academic_term(
    user_id: uuid.UUID,
    academic_term_id: uuid.UUID,
    current_user: CurrentUser,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will get an academic year by id"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, Tenant.id == TenantUser.tenant_id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to get thet tenant"
        )

    # we will fetch the academic term details
    statement = await session.execute(
        select(AcademicTerm).where(
            AcademicTerm.id == academic_term_id, AcademicTerm.tenant_id == tenant.id
        )
    )

    academic_term = statement.scalars().first()

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Academic term not found"
        )

    return academic_term


# for updating the academic term
@academic_terms_router.patch(
    "/{user_id}/update-academic-term/{academic_term_id}",
    response_model=AcademicTermResponseSchema,
    status_code=status.HTTP_200_OK,
)
async def update_academic_term(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_id: uuid.UUID,
    academic_term_data: UpdateAcademicTermSchema,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will be used to update the academic terms"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, Tenant.id == TenantUser.tenant_id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to get thet tenant"
        )

    # we will fetch the academic term details
    statement = await session.execute(
        select(AcademicTerm).where(
            AcademicTerm.id == academic_term_id, AcademicTerm.tenant_id == tenant.id
        )
    )

    academic_term = statement.scalars().first()

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Academic term not found"
        )

    # we will check if there is alredy an active academic term
    academic_term_data_dict = academic_term_data.model_dump(
        exclude_unset=True, exclude_none=True
    )

    if academic_term_data_dict.get("status") == "active":
        # we will fetch all the academic years
        statement = await session.execute(
            select(AcademicTerm).where(
                AcademicTerm.status == "active",
                AcademicTerm.tenant_id == tenant.id,
                AcademicTerm.id != academic_term.id,
            )
        )

        is_active_academic_term = statement.scalars().first()

        if is_active_academic_term:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="There is already an active academic year",
            )

    for keys, values in academic_term_data_dict.items():
        setattr(academic_term, keys, values)

    session.add(academic_term)
    await session.commit()
    await session.refresh(academic_term)
    return academic_term


# for deleting the academic term
@academic_terms_router.delete("/{user_id}/delete-academic-term/${academic_term_id}")
async def delete_academic_year(
    user_id: uuid.UUID,
    current_user: CurrentUser,
    academic_term_id: uuid.UUID,
    session: Annotated[AsyncSession, Depends(app_session)],
):
    """This will delete the academic term"""
    if user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    statement = await session.execute(
        select(Tenant)
        .join(TenantUser, Tenant.id == TenantUser.tenant_id)
        .where(TenantUser.application_user_id == user_id)
    )

    tenant = statement.scalars().first()

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Failed to get thet tenant"
        )

    # we will fetch the academic term details
    statement = await session.execute(
        select(AcademicTerm).where(
            AcademicTerm.id == academic_term_id, AcademicTerm.tenant_id == tenant.id
        )
    )

    academic_term = statement.scalars().first()

    if not academic_term:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Academic term not found"
        )

    await session.delete(academic_term)
    await session.commit()
