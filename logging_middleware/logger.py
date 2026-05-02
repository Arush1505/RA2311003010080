import requests

test_url = "http://20.207.122.201/evaluation-service/logs"


allowed_stack = ["backend","frontend"]
allowed_level = ["debug","info","warn", "error" , "fatal"]

allowed_package=["cache",
"controller",
"cron_job",
"db",
"domain",
"handler",
"repository",
"route",
"service",
"auth",
"config",
"middleware",
"utils"]



def Log(stack,level, package, message):
    
    if (stack not in allowed_stack): 
        raise ValueError ("Invalid Stack name in your input")
    
    if (level not in allowed_level):
        raise ValueError ("Invalid Level name in your input")
    if (package not in allowed_package):
        raise ValueError ("Invalid pakage name in your input")
    
    
    log_payload = {
        "stack": stack,
        "level": level,
        "package": package,
        "message": message
    }
    
    response = requests.post(test_url,json=log_payload)
    
    if response.status_code != 200:
        print(f"[LOGGING FAILURE]")
    
    return response.json()
    
    