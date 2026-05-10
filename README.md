# 🚀 Building Resilient Distributed Systems
**Course:** Parallel and Distributed Computing (PDC)  
**Student:** Amam Shamil  
**Roll Number:** Bscs23025  

---

## 🛠️ Problem Solved
### **Problem 3 — The Frozen Server (Fault Tolerance Failure)**
In this project, I address a critical backend issue: **Thread Starvation**. 

When a synchronous blocking call is made to an external LLM API, it hijacks the event loop. Under load, this causes the entire FastAPI server to hang, making it unresponsive even for non-AI tasks. 

**My Solution:**
- Implemented the **Circuit Breaker Pattern** (CLOSED, OPEN, HALF_OPEN).
- Utilized **Asynchronous I/O** with `httpx` for non-blocking network calls.
- Integrated **FastAPI Middleware** for mandatory student identification.

---

## 📂 Project Structure

| File | Purpose |
| :--- | :--- |
| `server.py` | Main FastAPI backend with **X-Student-ID** Middleware. |
| `breaker.py` | Core Circuit Breaker logic (State Management). |
| `fake_llm.py` | Mock API simulating network lag, timeouts, and server errors. |
| `run_naive.py` | Test script demonstrating the **failure** (system freeze). |
| `run_protected.py` | Test script demonstrating **resilience** (Circuit Breaker in action). |

---

## 🚀 Step-by-Step Instructions

### 1️⃣ Environment Setup
Install the necessary asynchronous networking libraries:
```bash
python -m pip install fastapi uvicorn httpx
```

### 2️⃣ Launch Mock LLM Service (Terminal 1)
This simulates the external dependency.
code
Bash
python fake_llm.py
Mock service running at: http://127.0.0.1:8001
### 3️⃣ Launch Main StudySync API (Terminal 2)
The primary resilient backend.
```bash

python server.py
```
Main API running at: http://127.0.0.1:8000
### 4️⃣ Execution & Simulation (Terminal 3)
Scenario A: The Failure (Naive Approach)
See the system hang when the LLM service is slow:

```bash
python run_naive.py
```
Observation: The server blocks for 60s per request. Total gridlock.
Scenario B: The Fix (Circuit Breaker)
Observe the resilience:

```bash
python run_protected.py
```
Observation: After 3 failures, the breaker trips to OPEN, granting instant fallback responses to keep the platform responsive.
✅ Verification of Strict Requirements
🛡️ Custom HTTP Header
Every single response includes the mandatory student identifier.
To Verify:
Visit http://127.0.0.1:8000/system-check.
Open Developer Tools (F12) → Network Tab.
Refresh and inspect the Response Headers.
You will find: X-Student-ID: Bscs23025.
🔄 State Transitions
CLOSED: Everything is normal. Requests flow to the LLM.
OPEN: Failure threshold reached. LLM calls are blocked; instant fallback provided.
HALF_OPEN: The "recovery test" phase. One probe request is allowed through to check if the LLM is back online.
