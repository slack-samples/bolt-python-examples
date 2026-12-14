import json

from src.compositions import slack_icon


def test_example01():
    block = slack_icon.example01()
    actual = block.to_dict()
    expected = {
        "type": "card",
        "slack_icon": {
            "type": "icon",
            "name": "rocket",
        },
        "title": {
            "type": "mrkdwn",
            "text": "Lumon Industries",
        },
        "subtitle": {
            "type": "mrkdwn",
            "text": "Committed to work-life balance",
        },
        "body": {
            "type": "mrkdwn",
            "text": "Please enjoy each card equally.",
        },
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
