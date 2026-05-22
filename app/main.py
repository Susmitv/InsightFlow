from fastapi import FastAPI
from app.api.route import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AgenticAi Assignment")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)