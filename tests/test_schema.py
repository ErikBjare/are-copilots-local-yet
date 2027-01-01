import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

SCHEMA = json.loads(
    (Path(__file__).resolve().parent.parent / "data" / "schema.json").read_text()
)


@pytest.mark.parametrize(
    "field",
    ["name", "notes", "status_note", "superseded_by", "size", "languages", "license"],
)
@pytest.mark.parametrize("separator", ["|", "\n", "\r", "\r\n"])
@pytest.mark.parametrize("suffix", ["", "more text"])
def test_table_fields_reject_row_and_cell_separators(field, separator, suffix):
    item = {
        "name": "Example",
        "link": "https://example.com/tool",
        field: f"A value{separator}{suffix}",
    }
    data = {"completion": [item]}
    errors = list(Draft202012Validator(SCHEMA).iter_errors(data))
    assert errors
    assert any(list(error.path) == ["completion", 0, field] for error in errors)


@pytest.mark.parametrize("bad_name", ["Evil](https://phish.example)", "Bad [Name]"])
def test_name_rejects_markdown_link_brackets(bad_name):
    data = {"completion": [{"name": bad_name, "link": "https://example.com/tool"}]}
    errors = list(Draft202012Validator(SCHEMA).iter_errors(data))
    assert any(list(error.path) == ["completion", 0, "name"] for error in errors)


@pytest.mark.parametrize(
    "bad_link",
    [
        "https://example.com/tool|injected",
        "https://example.com/tool\n|row|",
        "https://example.com/tool\r\n",
        "https://example.com/tool(1)",
        "https://example.com/tool<x>",
        "https://example.com/`code`",
        "https://example.com/has space",
        "https://example.com/trailing/",
        "http://example.com/insecure",
    ],
)
def test_link_rejects_unsafe_url_characters_and_trailing_slash(bad_link):
    data = {"completion": [{"name": "Example", "link": bad_link}]}
    errors = list(Draft202012Validator(SCHEMA).iter_errors(data))
    assert any(list(error.path) == ["completion", 0, "link"] for error in errors)


@pytest.mark.parametrize("subkey", ["homepage", "docs", "article"])
@pytest.mark.parametrize(
    "bad_url",
    [
        "https://example.com/a|b",
        "https://example.com/a(b)",
        "https://example.com/a b",
        "https://example.com/a\nb",
        "https://example.com/`x`",
        "https://example.com/<a>",
    ],
)
def test_secondary_links_reject_unsafe_url_characters(subkey, bad_url):
    data = {
        "completion": [
            {
                "name": "Example",
                "link": "https://example.com/tool",
                "links": {subkey: bad_url},
            }
        ]
    }
    errors = list(Draft202012Validator(SCHEMA).iter_errors(data))
    assert any(
        list(error.path) == ["completion", 0, "links", subkey] for error in errors
    )
