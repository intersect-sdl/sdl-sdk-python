from intersect_sdl.models.dcat import DCATCatalog
from intersect_sdl.rdf import LiteralField
from rdflib import Graph, URIRef


def test_create_catalog():
    title = LiteralField(value="A test Catalog", language="en")
    description = LiteralField(
        value="A catalog created for testing purposes", language="en"
    )

    catalog = DCATCatalog(title=[title], description=[description])
    g: Graph = catalog.to_graph(subject=URIRef(value="", base=""))
    print(g.serialize(format="turtle"))
