from fastapi import FastAPI

from crate_diggr.api.routes import router


def create_app() -> FastAPI:
    app = FastAPI(
        title="CrateDiggr",
        description="A multi-agent music discovery assistant",
        version="0.7.0",
    )

    app.include_router(router)

    return app
