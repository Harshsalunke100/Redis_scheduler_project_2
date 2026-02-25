import time, json
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)
KEY = "demo:scheduler"

def add_job(task, delay_sec):
    run_at = time.time() + delay_sec
    job = json.dumps({"task": task, "run_at": run_at})
    r.zadd(KEY, {job: run_at})

def start_scheduler():
    while True:
        now = time.time()
        due_jobs = r.zrangebyscore(KEY, 0, now)
        for job in due_jobs:
            if r.zrem(KEY, job):
                print("RUNNING:", json.loads(job)["task"])
        time.sleep(1)

add_job("expire_otp_user_45", 5)
add_job("cancel_order_991", 10)
print("Scheduler started...")
start_scheduler()
