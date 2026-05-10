import httpx
import asyncio
import time

MAIN_API = "http://127.0.0.1:8000"
MOCK_API = "http://127.0.0.1:8001"

async def toggle_mock(state: str):
    async with httpx.AsyncClient() as c:
        await c.put(f"{MOCK_API}/config/{state}")

async def reset_app():
    async with httpx.AsyncClient() as c:
        await c.post(f"{MAIN_API}/reset-system")

async def send_req(caller_name: str):
    try:
        async with httpx.AsyncClient(timeout=10.0) as c:
            res = await c.get(f"{MAIN_API}/api/v1/summarize")
            header = res.headers.get("X-Student-ID", "N/A")
            data = res.json()
            print(f"[{caller_name}] -> Status: {res.status_code} | Breaker: {data.get('state')} | Header: {header}")
    except Exception as e:
        print(f"[{caller_name}] Error: {str(e)}")

async def run_resilience_test():
    print("\n*** INITIATING CIRCUIT BREAKER TEST FOR AMAM SHAMIL (Bscs23025) ***\n")
    
    await reset_app()
    await toggle_mock("working")
    
    print(">> STAGE 1: API is Healthy")
    await send_req("Req_1")
    await send_req("Req_2")
    
    print("\n>> STAGE 2: API Crashes (Tripping the breaker)")
    await toggle_mock("broken")
    await send_req("Req_3")
    await send_req("Req_4")
    await send_req("Req_5") # After this, it should trip!
    
    print("\n>> STAGE 3: Circuit is OPEN (Instant Fallback responses)")
    await send_req("Req_6")
    await send_req("Req_7")
    
    print("\n>> STAGE 4: Waiting for cooldown (10 seconds)...")
    await toggle_mock("working")
    await asyncio.sleep(11)
    
    print("\n>> STAGE 5: Recovery (HALF_OPEN to CLOSED)")
    await send_req("Req_8") # This will test the connection
    await send_req("Req_9") # Back to normal
    
    print("\n*** TEST FINISHED ***\n")

if __name__ == "__main__":
    asyncio.run(run_resilience_test())