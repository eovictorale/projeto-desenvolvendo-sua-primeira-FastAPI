from fastapi import FastAPI
from projeto_atleta.routers import api_router

app=FastAPI(title="ProjetoAtleta")
app.include_router(api_router)