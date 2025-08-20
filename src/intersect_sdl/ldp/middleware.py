import hashlib

from fastapi import Request, Response
from rdflib import Graph
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint

from .config import LDPSettings
from .prefer import parse_prefer_header

settings = LDPSettings()


class LDPMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint):
        # Init request-level RDF graph
        if not hasattr(request.state, "rdf_graph"):
            request.state.rdf_graph = Graph()

        # Init app-level shared graph
        if not hasattr(request.app.state, "shared_graph"):
            request.app.state.shared_graph = Graph()

        # Parse Prefer header
        header_value = request.headers.get("prefer", "")
        request.state.prefer = parse_prefer_header(header_value)

        # Slug header
        request.state.slug = request.headers.get("slug")

        # Parse RDF body
        content_type = request.headers.get("content-type", "")
        if request.method in ["POST", "PUT", "PATCH"] and "rdf" in content_type:
            body = await request.body()
            try:
                request.state.rdf_graph.parse(
                    data=body.decode("utf-8"), format="turtle"
                )
            except Exception as e:
                return Response(status_code=400, content=f"Invalid RDF: {e}")

        # Proceed to route handler
        response = await call_next(request)

        # Prefer: return=minimal → skip RDF response
        if request.state.prefer.get("return_") == "minimal":
            return Response(status_code=response.status_code, headers=response.headers)

        # RDF serialization
        if getattr(request.state, "rdf_graph_used", False):
            accept = request.headers.get("accept", "text/turtle")
            g = request.state.rdf_graph
            try:
                format = "turtle" if "turtle" in accept else "xml"
                rdf_data = g.serialize(format=format)
                response = Response(content=rdf_data, media_type=accept)
            except Exception as e:
                return Response(status_code=500, content=f"Serialization error: {e}")

        # ETag
        if settings.enable_etag and hasattr(response, "body") and response.body:
            etag = hashlib.md5(response.body).hexdigest()
            response.headers["ETag"] = etag

        return response
