import json

from src.blocks import carousel


def test_example01():
    block = carousel.example01()
    actual = block.to_dict()
    expected = {
        "type": "carousel",
        "elements": [
            {
                "type": "card",
                "block_id": "carousel-card-1",
                "icon": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/logos/slackbot.png",
                    "alt_text": "Icon",
                },
                "title": {
                    "type": "mrkdwn",
                    "text": "MDR",
                    "verbatim": False,
                },
                "subtitle": {
                    "type": "mrkdwn",
                    "text": "Refining data files",
                    "verbatim": False,
                },
                "hero_image": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/guides/surfaces/app_home_abstract.png",
                    "alt_text": "Sample hero image",
                },
                "body": {
                    "type": "mrkdwn",
                    "text": "Blue badge required to gain access.",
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
                        "action_id": "button_action_1",
                    }
                ],
            },
            {
                "type": "card",
                "block_id": "carousel-card-2",
                "icon": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/logos/slackbot.png",
                    "alt_text": "Icon",
                },
                "title": {
                    "type": "mrkdwn",
                    "text": "O&D",
                    "verbatim": False,
                },
                "subtitle": {
                    "type": "mrkdwn",
                    "text": "Storage, maintenance, and rotation of art pieces",
                    "verbatim": False,
                },
                "hero_image": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/guides/messaging/message-abstract.png",
                    "alt_text": "Sample hero image",
                },
                "body": {
                    "type": "mrkdwn",
                    "text": "Green badge required to gain access.",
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
                        "action_id": "button_action_2",
                    }
                ],
            },
            {
                "type": "card",
                "block_id": "carousel-card-3",
                "icon": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/logos/slackbot.png",
                    "alt_text": "Icon",
                },
                "title": {
                    "type": "mrkdwn",
                    "text": "Wellness Center",
                    "verbatim": False,
                },
                "subtitle": {
                    "type": "mrkdwn",
                    "text": "Wellness sessions",
                    "verbatim": False,
                },
                "hero_image": {
                    "type": "image",
                    "image_url": "https://docs.slack.dev/img/guides/surfaces/modals/modal-abstract.png",
                    "alt_text": "Sample hero image",
                },
                "body": {
                    "type": "mrkdwn",
                    "text": "Please take a seat in the waiting room until called.",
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
                        "action_id": "button_action_3",
                    }
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
