from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi_canon import Composition, Error, ErrorOptions, Feature

from app.config.database.app_database import app_database_engine, database_init
from app.routes.application_user.application_user_routes import appliication_user_router
from app.routes.auth.auth_router import auth_router
from app.routes.branch.branch_router import branch_router
from app.routes.tenant.tenant_routes import tenant_router


# the context manager
@asynccontextmanager
async def app_lifespan(app: FastAPI):
    await database_init()
    yield
    await app_database_engine.dispose()


app = FastAPI(
    lifespan=app_lifespan,
    version="v1",
    title="School Management System",
    description="The full api documentation for the school management system.",
)

# we will mount the static files here
app.mount(
    "/static", app=StaticFiles(directory="static/uploads/profiles"), name="static"
)


app.include_router(
    router=auth_router, prefix="/api/authentication", tags=["Authentication"]
)

# this will be the main entry for thr global error
app = Composition(
    features=(
        Feature(
            name="projects",
            routers=[appliication_user_router, tenant_router, branch_router],
        )
    ),
    errors=ErrorOptions(type_base="https://api.example.com/problems"),
).build(FastAPI())

app.include_router(router=appliication_user_router, prefix="/api/users", tags=["User"])
app.include_router(router=tenant_router, prefix="/api/tenants", tags=["Tenants"])
app.include_router(router=branch_router, prefix="/api/branches", tags=["Branches"])
# for the cords here
allowed_origins = ["http://localhost:5173"]

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],
    allow_origins=[allowed_origins],
)
