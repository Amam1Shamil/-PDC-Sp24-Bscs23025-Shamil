import httpx
import asyncio
import time

LLM_BASE = "http://127.0.0.1:8001"

async def demonstrate_freeze():
    print("\n--- DEMO: SERVER FREEZE WITHOUT CIRCUIT BREAKER ---")
    
    async with httpx.AsyncClient() as c:
        await c.put(f"{LLM_BASE}/config/laggy")
    print("Mock API is now LAGGY (60s response time).")
    
    start_time = time.time()
    
    async def make_call(client_id):
        print(f"[{client_id}] Calling API...")
        try:
            async with httpx.AsyncClient(timeout=65.0) as c:
                await c.post(f"{LLM_BASE}/ask-llm", json={"query": "test"})
        except Exception:
            pass
        print(f"[{client_id}] Failed after {time.time() - start_time:.1f} seconds")

    # Launching 3 concurrent requests
    await asyncio.gather(make_call("Student_A"), make_call("Student_B"), make_call("Student_C"))
    
    print("--- SERVER IS COMPLETELY BLOCKED --- \n")
    
    async with httpx.AsyncClient() as c:
        await c.put(f"{LLM_BASE}/config/working")

if __name__ == "__main__":
    asyncio.run(demonstrate_freeze())