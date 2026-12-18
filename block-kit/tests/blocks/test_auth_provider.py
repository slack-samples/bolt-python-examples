import json

from src.blocks import auth_provider


def test_example01():
    block = auth_provider.example01()
    actual = block.to_dict()
    expected = {
        "type": "auth_provider",
        "value": "borant",
        "name": {
            "type": "plain_text",
            "text": "Borant",
        },
        "description": {
            "type": "plain_text",
            "text": "Get updates from Borant in Slack.",
        },
        "is_connected": True,
        "icon_url": "https://docs.slack.dev/img/logos/parrot.png",
        "disconnect_url": "https://accounts.example.com/disconnect",
        "connected_identity": {
            "type": "plain_text",
            "text": "zev@example.com",
        },
        "connected_context": {
            "type": "plain_text",
            "text": "Borant Corp workspace",
        },
        "accessory": {
            "type": "overflow",
            "action_id": "borant_manage",
            "options": [
                {
                    "text": {
                        "type": "plain_text",
                        "text": "Switch accounts",
                    },
                    "value": "switch_accounts",
                },
            ],
        },
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
