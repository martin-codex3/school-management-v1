from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from app.models.application_user.application_user import ApplicationUser
from app.models.tenant import tenant
from app.schemas.application_users.application_user_schemas import ApplicationUserSchemaBase
from app.schemas.tenants.tenant_schemas import TenantSchemaBase
class AuthenticationService:

    async def check_if_user_exists()