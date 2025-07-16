# SI Template YAML Guide

This guide explains how to fill out a SI Template YAML file according to the schema. Each section is described with its purpose and examples.

---

## `name`
**Description:**  
Human-readable name or identifier for the template.

**Example:**
```yaml
name: AHU_Main
```

---

## `template_class`
**Description:**  
List of class names (capitalized, no spaces) or package|Classname references.

**Example:**
```yaml
template_class:
  - System
  - scratch|Product
  - si_templates|Controller
```

---

## `params`
**Description:**  
Dictionary of parameters and metadata for the template (e.g., comment, label).

**Example:**
```yaml
params:
  label: Main Air Handling Unit
  comment: AHU serving two zones
```

---

## `params_SchemaOrg`
**Description:**  
Optional Schema.org metadata for catalog integration.

**Example:**
```yaml
params_SchemaOrg:
  package: scratch.schemaorg
  name: AHU_Main
  url: https://example.com/ahu_main
  description: Main air handling unit for building
  sku: AHU-001
  manufacturer: http://example.com/manufacturer#acme
  model: AHU-2025
  brand: http://example.com/brand#acme
```

---

## `catalog_source`
**Description:**  
Reference to a catalog source in the format package|function.

**Example:**
```yaml
catalog_source: si_templates|get_template
```

---

## `junctions`
**Description:**  
Defines junction points (e.g., electrical, air, water) and their properties.

**Example:**
```yaml
junctions:
  VoltageSupply600VAC:
    class: Junction
    comment: 600VAC Voltage Supply
    hasMedium: Electricity.AC
```

---

## `connections`
**Description:**  
Defines named connection objects and their properties.

**Example:**
```yaml
connections:
  supply_air:
    class: AirConnection
    comment: Connects supply air duct to AHU
```

---

## `properties`
**Description:**  
Defines properties for the template, such as sensor readings or setpoints.

**Example:**
```yaml
properties:
  zone_temperature:
    class: Temperature
    hasUnit: UNIT.DEG_C
    comment: Zone temperature
  humidity:
    class: RelativeHumidity
    hasUnit: UNIT.PERCENT_RH
    hasValue: 45
    comment: Zone humidity
```

---

## `equipment`
**Description:**  
Defines equipment components and their properties.

**Example:**
```yaml
equipment:
  supply_fan:
    class: Fan
    comment: Main supply fan
  filter:
    class: Filter
    comment: MERV 13 filter
```

## `from_catalog`
**Description:**  
References to other catalog templates to compose this template. The name of the yaml provided in si-templates can be used, or a more specific identifier using folder.subfolder.template or even a Path on the computer where the template is.

**Example:**
```yaml
from_catalog:
  NS:
    template: NSB8BTN240-0
    comment: Room sensor module
  CVM:
    template: f4-cvm03050-0
    comment: Controller module
  humidistat: 
    template: generic.sensor.duct_humidistat
  CUSTOM_EQUIPMENT:
    template: c:\projectFolder\subFolder\custom_template.yaml
  
```

---

## `sensors`
**Description:**  
Defines sensors and their properties.

**Example:**
```yaml
sensors:
  temp_sensor:
    class: AirTemperatureSensor
    comment: Measures supply air temperature
    hasUnit: UNIT.DEG_C
```

---

## `cp`
**Description:**  
Defines connection points for the equipment or system.

**Example:**
```yaml
cp:
  electricalInlet: Electricity_240VLL_1Ph_60HzInletConnectionPoint
  airOutlet: AirOutletConnectionPoint
  customPointCP: custom_package|CustomConnectionPoint
```

---

## Flexible Connections Sections (`*_connections`)
**Description:**  
Any section ending with `_connections` (e.g., `air_connections`, `electrical_connections`, `custom_connections`) defines connections between entities using `' -> '` as a separator.

**Example:**
```yaml
air_connections:
  - supply_fan.outlet -> supply_air.inlet
  - filter.outlet -> supply_fan.inlet

custom_connections:
  - my_device.portA -> another_device.portB
```

Each item must be in the format:  
`entity.property -> entity.property`

---

## `internal_references`
**Description:**  
Defines internal property mappings using `' -> '` as a separator.

**Example:**
```yaml
internal_references:
  - temp_sensor.observes -> zone_temperature
  - humidity_sensor.observes -> humidity
```

---

## `internal_mapsTo`
**Description:**  
Defines internal mapsTo property mappings using `' -> '` as a separator.

**Example:**
```yaml
internal_mapsTo:
  - zone_temperature -> controller.zone_temp
```

---

## `functions`
**Description:**  
Defines functions or calculations performed by the template.

**Example:**
```yaml
functions:
  airflow_calc:
    class: Function
    comment: Calculates airflow from pressure
```

---

## `functions_inputs`
**Description:**  
Defines function input mappings using `' -> '` as a separator.

**Example:**
```yaml
functions_inputs:
  - airflow_calc -> pressure_sensor.differential_pressure
```

---

## `functions_outputs`
**Description:**  
Defines function output mappings using `' -> '` as a separator.

**Example:**
```yaml
functions_outputs:
  - airflow_calc -> airflow
```

---

## `sensors_observation_location`
**Description:**  
Defines where sensors observe properties using `' -> '` as a separator.

**Example:**
```yaml
sensors_observation_location:
  - temp_sensor -> supply_air
```

---

## `boundaries`
**Description:**  
Defines boundary connection points for the system.

**Example:**
```yaml
boundaries:
  - supply_air.inlet
  - supply_air.outlet
```

---

## Required Sections

- `name`
- `template_class`

---

**Note:**  
You can add any number of custom connection sections ending with `_connections` to organize your template as needed.  
All connection items must use the format: `entity.property -> entity.property`. Examples : electrical_connections, water_connections, air_connections, etc.
