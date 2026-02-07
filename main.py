from fastapi import FastAPI
from routes.chat import router as chat_router
from routes.gst import router as gst_router

app = FastAPI(title="AI-BOS")

# Chat / AI routes
app.include_router(chat_router)

# GST Calculator routes
app.include_router(gst_router)

@app.get("/")
def root():
    return {"status": "AI-BOS is running"}
