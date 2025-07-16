import warnings  # Import the warnings module
from importlib import resources
from importlib.resources.abc import Traversable
from pathlib import Path
from jsonschema import validate, ValidationError
import json
import yaml

from .catalog import jci
from .country import canada, china, france, germany, india, japan, mexico, uk, usa


def _find_template_paths(
    directory: Traversable, filename_stem: str
) -> list[Traversable]:
    """
    Recursively searches for all files matching a stem and returns a list of paths.
    """
    found = []
    for item in directory.iterdir():
        if item.is_file() and filename_stem.lower() in Path(item.name.lower()).stem:
            found.append(item)
        elif item.is_dir():
            # Extend the list with results from the recursive call
            found.extend(_find_template_paths(item, filename_stem))
    return found


def get_template(template_identifier: str) -> dict | None:
    """
    Loads a specific YAML template from the si_templates package.
    ...
    """
    try:
        templates_dir = resources.files("si_templates").joinpath("catalog")
        template_path = None

        if "." in template_identifier:
            # ... (Direct path resolution code remains the same)
            path_parts = template_identifier.split(".")
            filename = f"{path_parts[-1]}.yaml"
            directories = path_parts[:-1]
            relative_path = Path(*directories, filename)
            template_path = templates_dir.joinpath(relative_path)
        else:
            # Mode 2: Recursive search by filename stem
            found_paths = _find_template_paths(templates_dir, template_identifier)

            # add what is required to raise a warning about multiple element found
            if len(found_paths) > 1:
                ambiguous_paths = []
                # This outer 'with' gets the base path for comparison.
                with resources.as_file(templates_dir) as real_templates_dir:
                    # Loop through each found path to correctly get its real path.
                    for p in found_paths:
                        # This inner 'with' gets the real path for each item.
                        with resources.as_file(p) as real_p_path:
                            # Now both are Path objects, and we can get the relative path.
                            relative_p_path = real_p_path.relative_to(
                                real_templates_dir
                            )
                            ambiguous_paths.append(
                                str(relative_p_path).replace("\\", "/")
                            )

                warnings.warn(
                    f"Multiple templates found for '{template_identifier}': {ambiguous_paths}. "
                    f"Using the first one found: '{ambiguous_paths[0]}'. "
                    "Use a more specific dot-path to avoid ambiguity."
                )

            if found_paths:
                # Default to using the first result found
                template_path = found_paths[0]
        if template_path is None:
            # Check if it's a relative path from the current working directory
            rel_path = Path(template_identifier)
            if rel_path.is_file():
                template_path = rel_path
            else:
                # Maybe they provided a full path
                template_path = Path(template_identifier)

        if not template_path or not template_path.is_file():
            raise FileNotFoundError(
                f"Template '{template_identifier}' could not be found."
            )

        with resources.files("si_templates").joinpath("schema.json").open(
            "r", encoding="utf-8"
        ) as schema_file:
            schema = json.load(schema_file)
        with template_path.open("r", encoding="utf-8") as f:
            template = yaml.safe_load(f)
            # Validate
            try:
                validate(instance=template, schema=schema)
                return template
            except ValidationError as e:
                raise ValueError(
                    f"Template '{template_identifier}' is not valid according to the schema.\n"
                    f"Error: {e.message}\n"
                    f"Path: {'/'.join([str(p) for p in e.path])}\n"
                    f"Validator: {e.validator}\n"
                    f"Validator value: {e.validator_value}\n"
                    f"Instance: {e.instance}"
                )

    except (FileNotFoundError, ModuleNotFoundError, IndexError) as e:
        raise FileNotFoundError(
            f"Error: Could not load template '{template_identifier}'. Reason: {e}"
        )
