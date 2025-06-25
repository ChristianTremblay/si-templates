from bob.schemaorg import (
    Brand,
    ContactPoint,
    Country,
    ImageObject,
    Organization,
    PostalAddress,
    Product,
)
from rdflib import URIRef

_namespace = "http://example/catalog/country#"

# Should we create classes instead of instances ?

usa = Country(name="United States", _node_iri=URIRef(_namespace + "usa"))
canada = Country(name="Canada", _node_iri=URIRef(_namespace + "canada"))
france = Country(name="France", _node_iri=URIRef(_namespace + "france"))
germany = Country(name="Germany", _node_iri=URIRef(_namespace + "germany"))
uk = Country(name="United Kingdom", _node_iri=URIRef(_namespace + "uk"))
mexico = Country(name="Mexico", _node_iri=URIRef(_namespace + "mexico"))
japan = Country(name="Japan", _node_iri=URIRef(_namespace + "japan"))
china = Country(name="China", _node_iri=URIRef(_namespace + "china"))
india = Country(name="India", _node_iri=URIRef(_namespace + "india"))
