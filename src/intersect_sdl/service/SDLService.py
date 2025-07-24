import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI
from intersect_sdk import IntersectService, IntersectServiceConfig


class SDLService:
    """ Class representing a SDL Service

        All SDL services are LDP services, for more detail see: https://www.w3.org/TR/ldp-primer/ an https://www.w3.org/TR/ldp/
    """
    
    _organization='ornl'
    _facility='acl'
    _system='dms'
    _subsystem='data-catalog'
    _service='hello-service'

    _app: FastAPI = None
    _service: IntersectService = None
    _serviceConfig: IntersectServiceConfig = None

    def __init__(self):
        self._app = FastAPI(lifespan=self.lifespan)
        pass

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        # put setup code here
        loop = asyncio.get_running_loop()
        await app.broker_client.connect(loop)
        
        yield
        
        # put shutdown code here
        await app.broker_client.disconnect()

    def run():
        pass