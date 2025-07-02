from bob.core import bind_namespace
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

from ...country import canada

MANUFACTURER = bind_namespace("catalog", "http://example/catalog/manufacturer#")

flo_address = PostalAddress(
    streetAddress="100-2800 rue Louis Lumière",
    addressLocality="Québec",
    addressRegion="QC",
    postalCode="G1P 0A4",
    # addressCountry=canada,
)

flo = Organization(
    name="flo",
    url=URIRef("https://www.flo.com/"),
    description="FLO operates one of the largest EV charging networks in North America for drivers to plug in wherever they are: at home, work or on the go.",
    legalName="flo",
    email="service@flo.com",
    telephone="+1-855-543-8356",
    address=flo_address,
    _node_iri=URIRef("http://example/catalog/manufacturer#flo"),
)
