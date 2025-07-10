# Template YAML Documentation

This documentation explains the structure, purpose, and usage of YAML templates for equipment, systems, and catalogs. It covers all major sections, the difference between Equipment and System templates, and how to add schema.org metadata for catalog integration.

---

## 1. What is a Template?
A template is a YAML file that defines the structure, properties, and interconnections of a product, equipment, or system. Templates enable modular, reusable, and catalog-friendly definitions for building automation and digital twin applications.

---

## 2. Equipment vs. System Templates

### Equipment Template
Defines a single device or product, its properties, sensors, connection points, and optional catalog metadata.

**Example:**
```yaml
name: 22DTH-51ML
template_class:
  - scratch|Product
  - Equipment
params:
  comment: Duct sensor Humidity / Temperature
properties:
  temperature:
    class: Temperature
    hasUnit: UNIT.DEG_C
sensors:
  temperature_sensor:
    class: AirTemperatureSensor
    hasUnit: UNIT.DEG_C
cp:
  electricalInlet: Electricity_24VLN_1Ph_60HzInletConnectionPoint
```

### System Template
Defines a group of equipment, their interconnections, and system-level properties. Used for assemblies like air handling units or controller+sensor groups.

**Example:**
```yaml
name: ahu_template
template_class: System
params:
  label: AHU
  comment: AHU delivering air to 2 VAV boxes
equipment:
  SF:
    class: Fan
    comment: Supply Air Fan
    electricalInlet: Electricity_600VLL_3Ph_60HzInletConnectionPoint
  CLGCOIL:
    class: ChilledWaterCoil
    comment: Cooling Coil
air_connections:
  - SF -> CLGCOIL
```

---

## 3. Adding Schema.org Metadata for Catalogs

Use the `params_SchemaOrg` section to add rich metadata for catalog integration. This enables linking to manufacturer, product URLs, and standard catalog fields.

**Example:**
```yaml
params_SchemaOrg:
  package: scratch.schemaorg
  name: 22DTH-51ML
  url: https://www.belimo.com/us/shop/en_US/Sensors-Meters/Duct-Sensors-(Air)/22DTH-51ML/p?code=22DTH-51ML
  description: Duct sensor Humidity / Temperature active, 0...5 V, 0...10 V
  sku: 22DTH-51ML
  manufacturer: http://example/catalog/manufacturer#belimo
  model: 22DTH-51ML
```

---

## 4. Template Sections Explained

### name
A unique identifier or model name for the template.

### template_class
A list of class tags, e.g., `scratch|Product`, `Equipment`, `System`, `Controller`.

### params
Free-form metadata, such as `comment`, `label`, or other descriptive fields.

### params_SchemaOrg
Schema.org-compatible metadata for catalog integration.

### properties
Defines properties, their class, units, and optional comments.

**Example:**
```yaml
properties:
  temperature:
    class: Temperature
    hasUnit: UNIT.DEG_C
```

### sensors
Defines sensors, their class, and units.

**Example:**
```yaml
sensors:
  temperature_sensor:
    class: AirTemperatureSensor
    hasUnit: UNIT.DEG_C
```

### equipment
Defines sub-components or assemblies within a system.

**Example:**
```yaml
equipment:
  SF:
    class: Fan
    comment: Supply Air Fan
```

### cp (Connection Points)
Defines the ports, terminals, or connection points for the device.

**Example:**
```yaml
cp:
  electricalInlet: Electricity_24VLN_1Ph_60HzInletConnectionPoint
```

### air_connections, electrical_connections, etc.
Lists of how equipment and connection points are linked.

**Example:**
```yaml
air_connections:
  - SF -> CLGCOIL
```

### internal_references, internal_mapsTo
Defines property or signal mappings within the template.

**Example:**
```yaml
internal_references:
  - temperature_sensor.observes -> temperature
```

### functions, functions_inputs, functions_outputs
Defines logic/calculation blocks and their input/output mappings.

**Example:**
```yaml
functions:
  airflow_calc:
    class: Function
    comment: Calculates airflow
functions_inputs:
  - airflow_calc -> VelocityPressureSensor.differential_static_pressure
functions_outputs:
  - airflow_calc -> airflow
```

---

## 5. Tips
- Indent with spaces, not tabs.
- Use clear, descriptive names for all keys.
- Use lists for multiple items (e.g., `template_class`, `air_connections`).
- Use `->` to indicate mapping or connection direction.
- Use `params_SchemaOrg` for catalog integration and richer metadata.

---

This guide is based on your actual YAML files and should be used as the reference for creating new templates.
---

## 6. Using Catalog Templates and Addons

Templates can reference other catalog templates to build composite equipment or systems, and can use the `addon` key to include additional details or configuration from another YAML file.

### Including Catalog Templates
Use the `from_catalog` section to include other templates as components. Each entry specifies a name, the referenced template, and optional comments or addons.

**Example:**
```yaml
from_catalog:
  NS:
    template: NSB8BTN240-0
    comment: Room module
  CVM:
    template: f4-cvm03050-0
    addon: path/to/cvm_bacnet.yaml
    comment: The controller
  DATH_Sensor:
    template: 22DTH-51ML
    comment: Duct sensor for temperature and humidity
```

### Using Addons for More Details
The `addon` key allows you to extend a referenced template with additional configuration, such as protocol mappings, extra properties, or vendor-specific details. The addon file is a YAML file that augments the base template.

**Example:**
```yaml
from_catalog:
  CVM:
    template: f4-cvm03050-0
    addon: D:/0Programmes/Ashrae/si-templates/samples/jci_cvm/src/cvm_bacnet.yaml
    comment: The controller
```
In this example, the `cvm_bacnet.yaml` file can define extra BACnet properties, references, or mappings for the CVM controller.

---

## 7. Example: Composite System with Catalog and Addon

```yaml
name: cvm_and_ns8000
template_class:
  - System
  - scratch|ProductGroup
from_catalog:
  NS:
    template: NSB8BTN240-0
    comment: Room module
  CVM:
    template: f4-cvm03050-0
    addon: D:/0Programmes/Ashrae/si-templates/samples/jci_cvm/src/cvm_bacnet.yaml
    comment: The controller
  DATH_Sensor:
    template: 22DTH-51ML
    comment: Duct sensor for temperature and humidity
cvm_connections:
  - CVM.sabus -> NS.sabus
  - DATH_Sensor.st -> CVM.ui1
  - DATH_Sensor.ao2 -> CVM.ui2
internal_references:
  - NS.zone_temperature -> CVM.zone_temperature
  - DATH_Sensor.temperature -> CVM.discharge_air_temperature
  - DATH_Sensor.humidity -> CVM.discharge_air_humidity
```

---
