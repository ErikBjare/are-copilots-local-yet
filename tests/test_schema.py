import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

SCHEMA = json.loads(
    (Path(__file__).resolve().parent.parent / "data" / "schema.json").read_text()
)


@pytest.mark.parametrize("field", ["notes", "status_note"])
@pytest.mark.parametrize("separator", ["|", "\n", "\r", "\r\n"])
@pytest.mark.parametrize("suffix", ["", "more text"])
def test_table_notes_reject_row_and_cell_separators(field, separator, suffix):
    data = {
        "completion": [
            {
                "name": "Example",
                "link": "https://example.com/tool",
                field: f"A notice{separator}{suffix}",
            }
        ]
    }
    errors = list(Draft202012Validator(SCHEMA).iter_errors(data))
    assert errors
    assert any(list(error.path) == ["completion", 0, field] for error in errors)
