from fastapi import Request
from fastapi.responses import Response
from rdflib import Graph


class LDPResponse(Response):
    def __init__(self, graph: Graph, request: Request, status_code: int = 200):
        accept = request.headers.get("accept", "text/turtle")

        if "turtle" in accept:
            media_type = "text/turtle"
            serialization_format = "turtle"
        elif "json" in accept:
            media_type = "application/ld+json"
            serialization_format = "json-ld"
        elif "rdf+xml" in accept:
            media_type = "application/rdf+xml"
            serialization_format = "xml"
        else:
            media_type = "text/turtle"
            serialization_format = "turtle"

        try:
            content = graph.serialize(format=serialization_format)
        except Exception as e:
            content = f"Serialization error: {e}"
            media_type = "text/plain"
            status_code = 500

        super().__init__(
            content=content, media_type=media_type, status_code=status_code
        )
