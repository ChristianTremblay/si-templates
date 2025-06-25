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

jci_address = PostalAddress(
    streetAddress="5757 N Green Bay Ave",
    addressLocality="Milwaukee",
    addressRegion="WI",
    postalCode="53209",
    # addressCountry=usa,
)

facility_explorer = Brand(
    name="Facility Explorer",
    url=URIRef("https://www.johnsoncontrols.com/buildings/products/facility-explorer"),
    description="Facility Explorer is a building management system that provides control and monitoring of HVAC, lighting, and other building systems.",
    _node_iri=URIRef("http://example/catalog/manufacturer/jci/brand#facility_explorer"),
)

york = Brand(
    name="York",
    url=URIRef("https://www.johnsoncontrols.com/york"),
    description="York is a brand of Johnson Controls that specializes in heating, ventilation, and air conditioning (HVAC) systems.",
    _node_iri=URIRef("http://example/catalog/manufacturer/jci/brand#york"),
)

jci = Organization(
    name="Johnson Controls",
    url=URIRef("https://www.johnsoncontrols.com/"),
    description="Johnson Controls International is an American Irish-domiciled multinational conglomerate. It provides building products, technologies, and integrated solutions.",
    legalName="Johnson Controls International plc",
    slogan="Pioneering Tomorrow",
    email="info@johnsoncontrols.com",
    telephone="+1-414-524-1200",
    address=jci_address,
    logo=ImageObject(
        name="Johnson Controls Logo",
        contentUrl=URIRef(
            "https://www.johnsoncontrols.com/-/media/jci/images/header/jci-logo.png"
        ),
        description="Official logo of Johnson Controls",
    ),
    foundingDate="1885-11-20",
    # brand=[facility_explorer, york],
    _node_iri=URIRef("http://example/catalog/manufacturer#jci"),
)

jci.add_brand([facility_explorer, york])
