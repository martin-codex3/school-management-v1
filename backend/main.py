from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi_canon import Composition, ErrorOptions, Feature

from app.config.database.app_database import app_database_engine, database_init
from app.routes.academic_terms.academic_term import academic_terms_router
from app.routes.academic_years.academic_year_router import academic_years_router
from app.routes.application_user.application_user_routes import appliication_user_router
from app.routes.auth.auth_router import auth_router
from app.routes.calendar_events.calendar_events_router import calendar_event_router
from app.routes.departments.department_router import department_router
from app.routes.educational_levels.educational_level import education_level_router
from app.routes.tenant.tenant_routes import tenant_router


# the context manager
@asynccontextmanager
async def app_lifespan(app: FastAPI):
    await database_init()
    yield
    await app_database_engine.dispose()


base_app = FastAPI(
    lifespan=app_lifespan,
    version="v1",
    title="School Management System",
    description="The full api documentation for the school management system.",
)

# we will mount the static files here
base_app.mount(
    "/api/uploads", app=StaticFiles(directory="static/uploads"), name="static"
)

# we will group all the routes here
api_router = APIRouter()

api_router.include_router(
    router=auth_router, prefix="/api/authentication", tags=["Authentication"]
)
api_router.include_router(
    router=appliication_user_router, prefix="/api/users", tags=["User"]
)
api_router.include_router(router=tenant_router, prefix="/api/tenants", tags=["Tenants"])

api_router.include_router(
    router=academic_years_router, prefix="/api/academic-years", tags=["Academic Years"]
)
api_router.include_router(
    router=academic_terms_router, prefix="/api/academic-terms", tags=["Academic Terms"]
)
api_router.include_router(
    router=department_router, prefix="/api/departments", tags=["Departments"]
)
api_router.include_router(
    router=education_level_router,
    prefix="/api/educational-levels",
    tags=["Educational Levels"],
)

api_router.include_router(
    router=calendar_event_router,
    prefix="/api/calendar-events",
    tags=["Calendar Events"],
)
# this will be the main entry for thr global error
composition = Composition(
    features=(
        Feature(
            name="api",
            routers=[api_router],
        ),
    ),
    errors=ErrorOptions(
        type_base="https://api.example.com/problems",
        include_http_exceptions=True,
        include_unhandled_error=True,
        include_validation_error=True,
    ),
)


# for the cords here
allowed_origins = ["http://localhost:5173"]

base_app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
    allow_origins=[allowed_origins],
)

app = composition.build(base_app)
