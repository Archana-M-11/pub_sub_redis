
import asyncio
import redis.asyncio as redis

async def subscribe():
    r=redis.from_url(
        "redis://localhost:6379",
        decode_responses=True
    )

    pubsub=r.pubsub()
    await pubsub.subscribe('noti')
    print('waiting for message')
    async for message in pubsub.listen():
        if message['type']=='message':
            print('recieved:',message['data'])
asyncio.run(subscribe())


