from pathlib import Path

from bob.core import bind_model_namespace, dump
from bob.equipment.hvac.damper import Damper
from bob.template import config_from_yaml, template_update
from header import ttl_test_header
from scratch.schemaorg import ProductFromTemplate, ProductGroupFromTemplate
from scratch.assemblage import create_data_and_schema_ttl, sample_header
from si_templates import get_template

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")


c = config_from_yaml(get_template("jci.f4-cgm09090-0"))

cgm = ProductFromTemplate(config=c, label="JCI CGM09090")

#ahu_config = config_from_yaml(get_template("airhandlingunit_junctions"))
#ahu = ProductGroupFromTemplate(config=ahu_config, label="AHU Junctions")

_folder = Path(__file__).parent
create_data_and_schema_ttl(model_name, _folder, header=sample_header(model_name))