from pathlib import Path

from bob.core import bind_model_namespace, dump
from bob.equipment.hvac.damper import Damper
from bob.template import config_from_yaml, template_update
from scratch.schemaorg import ProductFromTemplate
from header import ttl_test_header

from si_templates import get_template

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


def test_create_jci_controller():
    c = config_from_yaml(get_template("jci.f4-cgm09090-0"))
    cgm = ProductFromTemplate(config=c, label="JCI CGM09090")
    dump(filename=f"tests/ttl/{model_name}.ttl", header=ttl_test_header(model_name))


def test_create_CVM_jci_controller():
    c = config_from_yaml(get_template("cvm03050"))
    cgm = ProductFromTemplate(config=c, label="JCI CVM03050")
    dump(filename=f"tests/ttl/{model_name}.ttl", header=ttl_test_header(model_name))
