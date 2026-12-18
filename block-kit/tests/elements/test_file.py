import json

from src.elements import file


def test_example01():
    block = file.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "file",
                        "file_id": "F0123456789",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = file.example02()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "The signed contract is ",
                    },
                    {
                        "type": "file",
                        "file_id": "F0123456789",
                        "text": "borant-contract.pdf",
                        "url": "https://example.slack.com/files/U0123456789/F0123456789/borant-contract.pdf",
                    },
                    {
                        "type": "text",
                        "text": ".",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
