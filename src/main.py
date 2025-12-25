from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes import router as api_router
from src.config.settings import settings


def create_app() -> FastAPI:
    """
    Application factory.
    Keeps app creation explicit and testable.
    """

    app = FastAPI(
        title="Calculator Agent API",
        description="Planner + Tool-only Executor using Ollama and LangChain",
        version="1.0.0",
    )

    # -----------------------------
    # Middleware
    # -----------------------------
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ALLOW_ORIGINS,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # -----------------------------
    # Routes
    # -----------------------------
    app.include_router(api_router, prefix="/api")

    # -----------------------------
    # Health Check
    # -----------------------------
    @app.get("/health", tags=["system"])
    async def health_check():
        return {"status": "ok"}

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

