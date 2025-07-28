from fastapi import Request
from fastapi.responses import Response
from rdflib import Graph


class LDPResponse(Response):
    """
    LDPResponse is a custom FastAPI Response class designed to return RDF data from rdflib.Graphs.

    Features:
    ---------
    - Inspects the `Accept` header from the incoming Request to determine the serialization format.
    - Supports serialization to the following RDF formats:
        * Turtle (text/turtle)
        * JSON-LD (application/ld+json)
        * RDF/XML (application/rdf+xml)
    - Defaults to Turtle if the Accept header is not recognized.
    - Automatically handles serialization errors, returning a 500 error with a plain text message.

    Usage:
    ------
    ```python
    @app.get("/example")
    async def get_example(request: Request):
        g = Graph()
        g.add((EX["subject"], EX["predicate"], EX["object"]))
        return LDPResponse(g, request)
    ```

    Parameters:
    -----------
    graph : rdflib.Graph
        The RDF graph to serialize.
    request : fastapi.Request
        The current HTTP request, used to inspect the `Accept` header.
    status_code : int, optional
        HTTP status code for the response (default is 200).
    """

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
