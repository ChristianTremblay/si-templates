from pathlib import Path

from bob.core import bind_model_namespace, dump
from bob.equipment.hvac.damper import Damper
from bob.template import config_from_yaml, template_update
from scratch.schemaorg import ProductFromTemplate, ProductGroupFromTemplate
from scratch.assemblage import create_data_and_schema_ttl, sample_header
from si_templates import get_template

model_name = Path(__file__).stem
_namespace = bind_model_namespace("ex", f"urn:ex/{model_name}/")

yml_file = Path(__file__).parent / "cvm_and_sensor.yaml"
c = config_from_yaml(yml_file)

ev = ProductGroupFromTemplate(config=c, label="CVM | VAV Box Controller F4-CVM03050-0 and its sensor")

_folder = Path(__file__).parent
create_data_and_schema_ttl(model_name, _folder, header=sample_header(model_name))