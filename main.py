from fastapi import FastAPI
from api.users_api import user_router as users_router
from api.tasks_api import tasks_router as tasks_router
from database import Base, engine
from fastapi.middleware.cors import CORSMiddleware


from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import os



Base.metadata.create_all(bind=engine)

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(users_router)
app.include_router(tasks_router)


app.mount("/static", StaticFiles(directory="frontend"), name="static")


@app.get("/")
def open_frontend():
    return FileResponse(os.path.join("frontend", "index.html"))
