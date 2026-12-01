from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.middleware("http")(timing_middleware)
app.include_router(issues_router)


items = [
    {"Number": 1, "Name": "Jonathan"},
    {"Number": 2, "Name": "Joseph"},
    {"Number": 3, "Name": "Jotaro"},
    {"Number": 4, "Name": "Josuke"},
    {"Number": 5, "Name": "Giorno"},
    {"Number": 6, "Name": "Jolyne"}
]

@app.get("/health")
def health_check():
    return {"status": "okay"}


@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_items(item_id : int):
    return items[item_id]

@app.post("/items")
def create_item(item: dict):
    items.append(item)
    return item


