import json

from src.elements import canvas_message_unfurl


def test_example01():
    block = canvas_message_unfurl.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "canvas_message_unfurl",
                        "root_message_ts": "1783613573",
                        "root_message_channel": "CABCDEFGHI",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
