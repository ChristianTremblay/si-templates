import sys
from pathlib import Path

import pytest

# Assuming your functions are in 'template_loader.py'
from si_templates import get_template


def test_get_template_direct_vs_search():
    """
    create a test that will use get_template to find airhandlingunit.yaml
    or hvac.generic.airhandlingunit and the results for both should be the same
    """

    # --- Act ---
    # 1. Find the template using the direct, dot-separated path
    direct_path_result = get_template("hvac.generic.airhandlingunit_connections")

    # 2. Find the template using the recursive search by name
    search_result = get_template("airhandlingunit")

    # --- Assert ---
    # First, ensure both methods actually found the template
    assert (
        direct_path_result is not None
    ), "Direct path search should have found the template."
    assert search_result is not None, "Recursive search should have found the template."

    # The main assertion: verify the results are identical
    assert (
        direct_path_result == search_result
    ), "The content from the direct path and search should be identical."
