from fastapi import FastAPI

def create_app():
    app = FastAPI(title="exam web",version="0.0.1")
    
    @app.get("/")
    def home():
        return {"message": "Welcome to the exam web API!"}
    return app
    
app = create_app()