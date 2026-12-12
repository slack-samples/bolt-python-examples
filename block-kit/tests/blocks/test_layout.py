import json

from src.blocks import layout


def test_example01():
    block = layout.example01()
    actual = block.to_dict()
    expected = {
        "type": "layout",
        "label": "Deal summary for Borant Corp",
        "rows": [
            {
                "items": [
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Stage*\nNegotiation",
                            },
                        },
                    },
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Amount*\n$125,000",
                            },
                        },
                    },
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Close*\n2026-08-15",
                            },
                        },
                    },
                ],
            },
            {
                "items": [
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Next Steps*\nSchedule sponsor meeting and finalize agreement",
                            },
                        },
                    },
                ],
            },
            {
                "items": [
                    {
                        "width": "narrow",
                        "horizontal_alignment": "end",
                        "block": {
                            "type": "actions",
                            "elements": [
                                {
                                    "type": "button",
                                    "text": {
                                        "type": "plain_text",
                                        "text": "View in Salesforce",
                                    },
                                    "style": "primary",
                                },
                                {
                                    "type": "button",
                                    "text": {
                                        "type": "plain_text",
                                        "text": "Update Stage",
                                    },
                                    "style": "danger",
                                },
                            ],
                        },
                    },
                ],
            },
        ],
        "fallback": [
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": "*Deal summary for Borant Corp*\nStage: Negotiation · Amount: $125,000 · Close: 2026-10-15",
                },
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = layout.example02()
    actual = block.to_dict()
    expected = {
        "type": "layout",
        "block_id": "deal_summary_layout",
        "label": "Deal summary for Borant Corp",
        "is_label_visible": True,
        "rows": [
            {
                "items": [
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Stage*\nNegotiation",
                            },
                        },
                    },
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Amount*\n$125,000",
                            },
                        },
                    },
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Close*\n2026-08-15",
                            },
                        },
                    },
                ],
            },
            {
                "items": [
                    {
                        "block": {
                            "type": "section",
                            "text": {
                                "type": "mrkdwn",
                                "text": "*Next Steps*\nSchedule sponsor meeting and finalize agreement",
                            },
                        },
                    },
                ],
            },
            {
                "items": [
                    {
                        "width": "narrow",
                        "horizontal_alignment": "end",
                        "block": {
                            "type": "actions",
                            "elements": [
                                {
                                    "type": "button",
                                    "text": {
                                        "type": "plain_text",
                                        "text": "View in Salesforce",
                                    },
                                    "style": "primary",
                                },
                                {
                                    "type": "button",
                                    "text": {
                                        "type": "plain_text",
                                        "text": "Update Stage",
                                    },
                                    "style": "danger",
                                },
                            ],
                        },
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
