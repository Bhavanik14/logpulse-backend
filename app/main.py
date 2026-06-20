from fastapi import FastAPI, HTTPException, UploadFile, File
from app.parser import parse_raw_logs, analyze_log_dataframe
from app.config import settings

# This line must match exactly for uvicorn to read it
app = FastAPI(title=settings.PROJECT_NAME)

@app.get("/")
def read_root():
    return {"status": "LogPulse API is up and running"}

@app.post("/analyze-instant/")
async def analyze_instant_logs(file: UploadFile = File(...)):
    """
    Endpoint that processes an uploaded log file immediately and returns stats.
    """
    if not file.filename.endswith('.log') and not file.filename.endswith('.txt'):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload a .log or .txt file.")
        
    contents = await file.read()
    log_lines = contents.decode("utf-8").splitlines()
    
    parsed_data = parse_raw_logs(log_lines)
    analytics_result = analyze_log_dataframe(parsed_data)
    
    return {
        "filename": file.filename,
        "results": analytics_result
    }
