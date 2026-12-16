import json

from src.elements import citation


def test_example01():
    block = citation.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "The launch moved to March 4.",
                    },
                    {
                        "type": "citation",
                        "url": "https://example.slack.com/docs/T0123456789/F0123456789",
                        "text": "Borant launch plan",
                        "index": 1,
                        "is_slack_url": True,
                        "details": {
                            "citation_type": "file",
                            "descriptor": "Canvas",
                            "file_id": "F0123456789",
                        },
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = citation.example02()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "Borant's support hours are 8 AM to 6 PM Central",
                    },
                    {
                        "type": "citation",
                        "url": "https://example.com/support",
                        "text": "Borant support",
                        "index": 1,
                        "details": {
                            "citation_type": "web",
                            "display_name": "example.com",
                            "title": "Borant support",
                            "snippet": "Our support team is available weekdays from 8 AM to 6 PM Central.",
                        },
                    },
                    {
                        "type": "text",
                        "text": ", and weekend coverage starts next month",
                    },
                    {
                        "type": "citation",
                        "url": "https://example.slack.com/archives/C0123456789/p1720710212123456",
                        "text": "Message in #help-desk",
                        "index": 2,
                        "is_slack_url": True,
                        "details": {
                            "citation_type": "message",
                            "channel": "C0123456789",
                            "message_ts": "1720710212.123456",
                        },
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
