from fastapi import FastAPI
from app.routes import auth, po, supplier, admin

app = FastAPI(
    title="SCM Procurement Mock Server",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(po.router)
app.include_router(supplier.router)
app.include_router(admin.router)

@app.get("/health")
def health():
    return {"status": "UP"}