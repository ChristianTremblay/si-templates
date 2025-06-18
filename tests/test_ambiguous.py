import pytest

# Import the function directly from your installed package
from si_templates import get_template


def test_search_for_ambiguous_name_warns_and_returns_result():
    """
    Tests that searching for a name that exists in multiple locations
    raises a UserWarning and returns the first result found.

    This is an integration test and requires the 'si-templates' package
    to be installed with an ambiguous file structure.
    """
    # --- Arrange ---
    ambiguous_name = "airhandlingunit"
    expected_warning_msg = f"Multiple templates found for '{ambiguous_name}'"

    # --- Act & Assert ---
    # Use pytest.warns to capture and verify the warning
    with pytest.warns(UserWarning, match=expected_warning_msg) as record:
        result = get_template(ambiguous_name)

    # 1. Verify that a warning was indeed raised.
    assert (
        len(record) >= 1
    ), "A UserWarning should have been raised for the ambiguous name."

    # 2. Verify that the function still returned a valid dictionary result.
    assert (
        result is not None
    ), "The function should still return the first found template."
    assert isinstance(result, dict), "The result should be a dictionary."
