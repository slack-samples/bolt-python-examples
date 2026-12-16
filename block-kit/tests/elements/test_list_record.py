import json

from src.elements import list_record


def test_example01():
    block = list_record.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "list_record",
                        "file_id": "F0123456789",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = list_record.example02()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "Ron is fixing ",
                    },
                    {
                        "type": "list_record",
                        "file_id": "F0123456789",
                        "record_id": "Rec0123456789",
                        "text": "Login times out on mobile",
                        "url": "https://example.slack.com/lists/T0123456789/F0123456789?record_id=Rec0123456789",
                    },
                    {
                        "type": "text",
                        "text": " this sprint.",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
