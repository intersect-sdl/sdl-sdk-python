import pprint

from loguru import logger
from starlette.datastructures import MutableHeaders
from starlette.requests import Request
from starlette.types import ASGIApp, Receive, Scope, Send

from ..models.ldp.ldp_constants import LDP_MIME_TYPES

LDP_HEADERS = [
    "Accept-Post",
    "Prefer",
]

class LDPMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def wrapped_receive(self, receive: Receive, scope: Scope):
        request = Request(scope)
        logger.info("Scope: {}", scope)
        logger.info("Request headers: {}", request.headers)
        

        message = await receive()

        logger.info ("Message: {}", message)
        return message

    
    async def send_with_extra_headers(self, send: Send, scope: Scope):
        async def send_with_extra_headers(message):
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                if 'content-type' in headers:
                    headers['content-type'] = "text/turtle"
                else:
                    headers.append("content-type", "text/turtle")

                headers.append("allow", "POST,GET,OPTIONS,HEAD,PUT")
                # This header signals the LDP support of the page
                headers.append("link", '<http://www.w3.org/ns/ldp#Resource>; rel="type"')
                # The container type actually depends on the content
                headers.append("link", '<http://www.w3.org/ns/ldp#BasicContainer>; rel="type"')
                headers.append("accept-post", "text/turtle")
                
            await send(message)
        request = Request(scope)

        # it the request is for the documentation, we do not touch the headers
        if request.url == "{}{}".format(request.base_url, "docs") or request.url == "{}{}".format(request.base_url, "redoc"):
            return send

        return send_with_extra_headers

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope.get("type") != "http":
            return await self.app(scope, receive, send)
            
        receive = await self.wrapped_receive(receive, scope)
        send = await self.send_with_extra_headers(send, scope)
        
        await self.app(scope, receive, send)

            
