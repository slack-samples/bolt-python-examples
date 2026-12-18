import json

from src.elements import message_mention


def test_example01():
    block = message_mention.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "message_mention",
                        "channel_id": "C123ABC456",
                        "message_ts": "1720710212.123456",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
