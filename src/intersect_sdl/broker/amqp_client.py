
from typing import TYPE_CHECKING, Callable

from aio_pika import Exchange, Message, connect_robust
from aio_pika.abc import AbstractRobustChannel, AbstractRobustConnection
from loguru import logger

from .broker_client import BrokerClient
from .config import BrokerSettings
from .topic_handler import TopicHandler

import json


class AMQPClient (BrokerClient):
    connection: AbstractRobustConnection | None = None
    channel: AbstractRobustChannel | None = None
    exchange: Exchange | None = None
    settings: BrokerSettings | None = None

    def __init__(
        self,
        host: str,
        port: int,
        username: str,
        password: str
    ) -> None:
        """The default constructor.

        Args:
            host: String for hostname of AMQP broker
            port: port number of AMQP broker
            username: username credentials for AMQP broker
            password: password credentials for AMQP broker
            topics_to_handlers: callback function which gets the topic to handler map from the channel manager
        """

        self.settings = BrokerSettings(user=username, password=password, hostname=host, port=port)

    async def connect(self, loop) -> None:
        """
        Establish connection with the RabbitMQ

        :return: None
        """
        logger.info("Connecting to Broker")
        try:
            self.connection = await connect_robust(url=self.settings.url, loop=loop)
            self.channel = await self.connection.channel(publisher_confirms=False)
            self.exchange = await self.channel.declare_exchange("minio.notifications", type="topic")
            logger.info("Connection successful")
        except Exception as e:
            await self._clear()
            logger.error(e.__dict__)

    async def disconnect(self) -> None:
        """
        Disconnect and clear connections from RabbitMQ

        :return: None
        """
        await self._clear()

    def status(self) -> bool:
        """
            Checks if connection established

            :return: True if connection established
        """
        if self.connection.is_closed or self.channel.is_closed:
            return False
        return True

    async def _clear(self) -> None:
        if not self.channel.is_closed:
            await self.channel.close()
        if not self.connection.is_closed:
            await self.connection.close()

        self.connection = None
        self.channel = None

    async def listener(self, loop):
        """Setup message listener with the current running loop"""
        connection = await connect_robust(url=self.settings.url, loop=loop)
        channel = await connection.channel()

        # Maximum message count which will be processing at the same time.
        await channel.set_qos(prefetch_count=100)

        self.exchange = await channel.declare_exchange("minio.notifications", type="topic")
        
        # Declaring queue
        queue = await channel.declare_queue("minio.bucketevents", auto_delete=False, durable=True, passive=True)
        
        await queue.consume(self.process_incoming_message, no_ack=False)
        logger.info('Established pika async listener')
        return connection
    
    async def process_incoming_message(self, message):
        """Processing incoming message from RabbitMQ"""
        message.ack()
        body = message.body
        logger.info('Received message: \n{}', body)