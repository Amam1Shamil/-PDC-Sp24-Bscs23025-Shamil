import asyncio
import uvicorn
from fastapi import FastAPI, HTTPException

app = FastAPI()
system_config = {"condition": "working"}

@app.post("/ask-llm")
async def process_llm(payload: dict):
    mode = system_config["condition"]
    
    if mode == "laggy":
        print("[Mock API] Freezing request for 60 seconds...")
        await asyncio.sleep(60)
        return {"reply": "Took too long"}
        
    elif mode == "broken":
        print("[Mock API] Throwing Internal Server Error!")
        raise HTTPException(status_code=500, detail="Database Down")
        
    else:
        await asyncio.sleep(0.5)
        return {"reply": f"Summary of: {payload.get('query')}"}

@app.put("/config/{new_state}")
async def change_state(new_state: str):
    system_config["condition"] = new_state
    print(f"--> Mock LLM changed to: {new_state}")
    return {"status": "updated", "current": new_state}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)