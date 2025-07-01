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

from ...country import usa

MANUFACTURER = bind_namespace("catalog", "http://example/catalog/manufacturer#")

carlon_address = PostalAddress(
    streetAddress="1710 Eaton Drive",
    addressLocality="Grand Haven",
    addressRegion="MI",
    postalCode="49417",
    # addressCountry=usa,
)

carlon = Organization(
    name="Carlon Meter",
    url=URIRef("https://www.carlonmeter.com/"),
    description="Carlon Meter was founded in 1962 in Grand Haven, MI. Carlon is known for high quality and long lasting potable water meters.",
    legalName="Carlon Meter",
    slogan="Pioneering Tomorrow",
    email="carlon@carlonmeter.com",
    telephone="+1-616-842-0420",
    address=carlon_address,
    _node_iri=URIRef("http://example/catalog/manufacturer#carlonmeter"),
)
