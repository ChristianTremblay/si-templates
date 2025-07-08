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

from ...country import usa, canada

MANUFACTURER = bind_namespace("catalog", "http://example/catalog/manufacturer#")

belimocanada_address = PostalAddress(
    streetAddress="2495 Meadowpine Boulevard",
    addressLocality="Mississauga",
    addressRegion="Ontario",
    postalCode="L5N 6C3",
    # addressCountry=canada,
)

belimo = Organization(
    name="Belimo",
    url=URIRef("https://www.belimo.com//"),
    description="Belimo has earned the place of the market leader by valuing ingenuity and craftsmanship and never resting on our accomplishments. Very simply, we strive to build damper actuators, control valves and sensors that solve comfort and energy challenges, perform flawlessly and earn your trust through a long and productive life.",
    legalName="Belimo",
    email="carlon@carlonmeter.com",
    telephone="+1-616-842-0420",
    address=belimocanada_address,
    _node_iri=URIRef("http://example/catalog/manufacturer#belimo"),
)
