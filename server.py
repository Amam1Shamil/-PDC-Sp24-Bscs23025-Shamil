import httpx
import uvicorn
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from breaker import ResilientBreaker, BreakerStatus

# --- STUDENT DETAILS ---
MY_STUDENT_ID = "Bscs23025"
LLM_SERVICE = "http://127.0.0.1:8001/ask-llm"

app = FastAPI()
api_breaker = ResilientBreaker(max_errors=3, timeout_seconds=10.0)

@app.middleware("http")
async def inject_student_identifier(req: Request, call_next):
    """Custom Header Rule Application"""
    resp = await call_next(req)
    resp.headers["X-Student-ID"] = MY_STUDENT_ID
    return resp

@app.get("/system-check")
async def ping():
    return {"app": "StudySync", "breaker_info": api_breaker.info()}

@app.post("/reset-system")
async def manual_reset():
    api_breaker.current_status = BreakerStatus.NORMAL
    api_breaker.error_counter = 0
    return {"msg": "Breaker forced to CLOSED"}

@app.get("/api/v1/summarize")
async def get_summary(text: str = "default text"):
    if not api_breaker.can_proceed():
        return JSONResponse(
            status_code=503,
            content={"error": "AI service offline", "state": api_breaker.current_status}
        )

    try:
        async with httpx.AsyncClient(timeout=8.0) as client:
            res = await client.post(LLM_SERVICE, json={"query": text})
            res.raise_for_status()
            
        api_breaker.log_success()
        return {"data": res.json()["reply"], "state": api_breaker.current_status}

    except httpx.TimeoutException:
        api_breaker.log_error()
        return JSONResponse(
            status_code=503,
            content={"error": "LLM Timeout", "state": api_breaker.current_status}
        )
    except Exception as ex:
        api_breaker.log_error()
        return JSONResponse(
            status_code=503,
            content={"error": "LLM Crash", "state": api_breaker.current_status}
        )

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)