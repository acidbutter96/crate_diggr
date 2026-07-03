from fastapi import FastAPI


def create_app() -> FastAPI:
    app = FastAPI(
        title="CrateDiggr",
        description="A multi-agent music discovery assistant",
        version="0.7.0",
    )

    return app
