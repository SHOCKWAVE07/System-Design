from fastapi import FastAPI, Request, HTTPException
from module import TokenBucket

app = FastAPI()
buckets = {}

@app.get('/')
async def root(request: Request):
    ip = request.client.host
    bucket = buckets.get(ip)

    if bucket is None:
        bucket = TokenBucket()
        buckets[ip] = bucket

    if not bucket.consume_token():
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    
    return {'message': "Hello World"}
    