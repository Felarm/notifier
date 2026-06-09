import asyncio

from faststream import FastStream

from config import settings
from kafka import broker


app = FastStream(broker)


@broker.subscriber(settings.NOTES_TOPIC_NAME)
async def notes_handler(body):
    print(body)


@broker.subscriber(settings.TASKS_TOPIC_NAME)
async def tasks_handler(body):
    print(body)


async def main():
    await app.run()  # blocking method


if __name__ == "__main__":
    asyncio.run(main())