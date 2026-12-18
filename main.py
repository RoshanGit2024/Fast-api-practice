from fastapi import FastAPI,Request
from routes.clients import router as cust_routes
from routes.blogs import router  as blog_routes
from routes.chat import router as chat_routes
from dotenv import load_dotenv
import time

load_dotenv()

app = FastAPI()

@app.middleware('http')
async def test_middleware(request:Request,call_next):
    print("url requested",request.url.path)
    print("Method",request.method)
    
    start_time = time.time()

    response = await call_next(request)

    end_time = time.time()

    proccesed_time = end_time - start_time

    print("total time",proccesed_time)
    return response

app.include_router(cust_routes)
app.include_router(blog_routes)
app.include_router(chat_routes)

@app.get('/')
def home():
    return {"message":"Fast api started"}
