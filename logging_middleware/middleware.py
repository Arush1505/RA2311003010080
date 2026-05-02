import middleware

from fastapi import Request
import time
from logger import Log
import json


async def logging_middleware (request:Request, call_next):
    start = time.time()
    
    
    stack = "backend"
    level = "info"
    package = "middleware"
    
    try:
        
        body_data = await request.body()
        
        if body_data:
            body_data_json = json.loads(body_data.decode())

            stack = body_data_json.get("stack")
            level = body_data_json.get("level")
            package = body_data_json.get("package")
                            
        
        Log("backend","info","middleware","Request Started")
        response = await call_next(request)
        Log("backend","info","middleware","Request ended")
            
    
    except Exception as e:
        Log(stack,level,package,str(e))
        raise e
    
    