from fastapi import FastAPI, HTTPException
from logging_middleware.logger import Log
from logging_middleware.middleware import logging_middleware
from client import fetch_depots_and_vehicles
from scheduler import Task, knapsack_select

app = FastAPI(title="Vehicle Maintenance Scheduler Microservice")

app = FastAPI()

app.middleware("http")(logging_middleware)

@app.get("/health")
async def health():
    return {"status": "ok"}





@app.get("/schedule")
async def schedule_maintenance():

    Log("backend", "info", "handler", "Schedule API started")

    try:
        depots, vehicles = await fetch_depots_and_vehicles()

        Log("backend", "debug", "handler",
            f"Fetched {len(depots)} depots and {len(vehicles)} vehicles")

        if not depots:
            Log("backend", "warn", "handler", "No depots found")
            raise HTTPException(status_code=404, detail="No depots found.")

        if not vehicles:
            Log("backend", "warn", "handler", "No vehicles found")
            raise HTTPException(status_code=404, detail="No vehicles found.")

        tasks = [
            Task(
                task_id=item["TaskID"],
                duration=int(item["Duration"]),
                impact=int(item["Impact"]),
            )
            for item in vehicles
        ]

        results = []

        for depot in depots:
            depot_id = depot["ID"]
            hours = int(depot["MechanicHours"])

            Log("backend", "debug", "service",
                f"Running scheduler for depot {depot_id} with {hours} hours")

            selected, impact, duration = knapsack_select(tasks, hours)

            Log("backend", "info", "service",
                f"Depot {depot_id}: impact={impact}, duration={duration}")

            results.append({
                "depot_id": depot_id,
                "total_impact": impact,
                "total_duration": duration,
                "selected_task_ids": [t.task_id for t in selected]
            })

        Log("backend", "info", "handler", "Scheduling completed successfully")

        return {
            "message": "Scheduling completed successfully",
            "results": results
        }

    except Exception as e:
        Log("backend", "fatal", "handler", f"Schedule failed: {str(e)}")
        raise e