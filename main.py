import time
import uuid
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.middleware import Middleware

# 1. Define the Custom Header Middleware
class CustomHeaderMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()
        request_id = str(uuid.uuid4())
        
        # Process the request down the stack
        response = await call_next(request)
        
        # Calculate duration and append required headers
        process_time = time.perf_counter() - start_time
        response.headers["X-Request-ID"] = request_id
        response.headers["X-Process-Time"] = f"{process_time:.6f}"
        
        return response

# 2. Define the Middleware Stack 
# Executed top-to-bottom. Custom headers wrap CORS to ensure preflights get them too.
middleware = [
    Middleware(CustomHeaderMiddleware),
    Middleware(
        CORSMiddleware,
        allow_origins=["https://dash-g9sqz9.example.com"], # Strict origin matching
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )
]

# 3. Initialize FastAPI with the middleware
app = FastAPI(middleware=middleware)

# 4. Define the Endpoint
@app.get("/stats")
def compute_stats(values: str):
    # Parse the comma-separated integers
    try:
        nums = [int(v.strip()) for v in values.split(",") if v.strip()]
    except ValueError:
        return {"error": "Invalid input. Values must be comma-separated integers."}
        
    if not nums:
        return {"error": "No values provided."}
        
    count = len(nums)
    total_sum = sum(nums)
    minimum = min(nums)
    maximum = max(nums)
    mean = total_sum / count

    return {
        "email": "24f1000541@ds.study.iitm.ac.in", # ⚠️ CHANGE THIS TO YOUR LOGGED-IN EMAIL
        "count": count,
        "sum": total_sum,
        "min": minimum,
        "max": maximum,
        "mean": mean
    }