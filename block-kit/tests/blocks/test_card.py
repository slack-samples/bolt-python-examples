import json

from src.blocks import card


def test_example01():
    block = card.example01()
    actual = block.to_dict()
    expected = {
        "type": "card",
        "icon": {
            "type": "image",
            "image_url": "https://docs.slack.dev/img/logos/slackbot.png",
            "alt_text": "Icon",
        },
        "title": {
            "type": "mrkdwn",
            "text": "Lumon Industries",
            "verbatim": False,
        },
        "subtitle": {
            "type": "mrkdwn",
            "text": "Committed to work-life balance",
            "verbatim": False,
        },
        "hero_image": {
            "type": "image",
            "image_url": "https://docs.slack.dev/img/guides/surfaces/app_home_abstract.png",
            "alt_text": "Sample hero image",
        },
        "body": {
            "type": "mrkdwn",
            "text": "Please enjoy each card equally.",
            "verbatim": False,
        },
        "actions": [
            {
                "type": "button",
                "text": {
                    "type": "plain_text",
                    "text": "Action Button",
                    "emoji": False,
                },
                "action_id": "button_action",
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
