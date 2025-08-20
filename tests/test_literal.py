from intersect_sdl.rdf import LiteralField


def testLiteral():
    """Test str-y serialization of Resources."""
    test_label = LiteralField(value="Test Label", language="en")

    print(test_label)
