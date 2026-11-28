from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.config.db import Base, engine, DEFAULT_SCHEMA_NAME
from sqlalchemy import text
from app.routers import user_router, extract_router, resume_router
from fastapi.middleware.cors import CORSMiddleware
# import uvicorn


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        async with engine.begin() as conn:
            print("Database Connected Successfully")

            await conn.execute(
                text(f'CREATE SCHEMA IF NOT EXISTS "{DEFAULT_SCHEMA_NAME}"')
            )

            await conn.run_sync(Base.metadata.create_all)

    except Exception as e:
        print("Database Error:", e)

    yield

    await engine.dispose()
    print("application stops")


app = FastAPI(lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        # "https://main.dby11627468e4.amplifyapp.com",
        "http://localhost:5173",
        "https://RohitGusai.github.io",
        "https://rohitgusai.github.io",
    ],
    # allow_origin_regex=r"https://.*\.amplifyapp\.com",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

routers = [user_router, extract_router, resume_router]

for router in routers:
    app.include_router(router=router, prefix="/api")

# if __name__ == "__main__":
#     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
