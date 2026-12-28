import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from validate import validate  # noqa: E402


@pytest.mark.parametrize("released", ["2025-02-31", "2025-04-31", "2023-02-29"])
def test_impossible_release_date_is_an_error(tmp_path, released):
    data = tmp_path / "data.yaml"
    data.write_text(
        yaml.safe_dump(
            {
                "completion": [
                    {
                        "name": "Example",
                        "link": "https://example.com/tool",
                        "released": released,
                    }
                ]
            }
        )
    )
    errors, _ = validate(data, ROOT / "data" / "schema.json")
    assert errors == [f"completion/Example: released {released} is not a real date"]
