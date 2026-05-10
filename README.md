Amam Shamil - Bscs23025
Course: Parallel and Distributed Computing (PDC)
Assignment: Building Resilient Distributed Systems

## Overview
This project solves the "Frozen Server" (Fault Tolerance) issue. When an external LLM service crashes, it blocks FastAPI's asynchronous event loop. I implemented a Custom Circuit Breaker pattern to fail fast and keep the server responsive.

## Project Files
1. `server.py` - Main FastAPI application with Student ID Middleware.
2. `breaker.py` - Core logic for the Circuit Breaker.
3. `fake_llm.py` - A mock external API to simulate network timeouts.
4. `run_naive.py` - Simulates the failure state (without protection).
5. `run_protected.py` - Simulates the resilient state (with Circuit Breaker).

## Instructions to Run
**1. Install packages:**
```bash
python -m pip install fastapi uvicorn httpx