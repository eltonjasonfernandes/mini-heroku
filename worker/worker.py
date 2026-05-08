from rq import Worker, Queue
import redis

redis_conn = redis.Redis(host="localhost", port=6379)

queues = [Queue("deployments", connection=redis_conn)]

worker = Worker(queues, connection=redis_conn)

worker.work()
