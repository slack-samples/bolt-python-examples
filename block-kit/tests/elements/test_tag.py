import json

from src.elements import tag


def test_example01():
    block = tag.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "tag",
                        "text": "In progress",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = tag.example02()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "Login times out on mobile ",
                    },
                    {
                        "type": "tag",
                        "text": "Bug",
                        "color": "red",
                    },
                    {
                        "type": "text",
                        "text": " ",
                    },
                    {
                        "type": "tag",
                        "text": "In review",
                        "color": "yellow",
                    },
                    {
                        "type": "text",
                        "text": " ",
                    },
                    {
                        "type": "tag",
                        "text": "Mobile",
                        "color": "blue",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example03():
    block = tag.example03()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_list",
                "style": "bullet",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "Billing page redesign ",
                            },
                            {
                                "type": "tag",
                                "text": "Shipped",
                                "color": "green",
                            },
                        ],
                    },
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "Search filters ",
                            },
                            {
                                "type": "tag",
                                "text": "In progress",
                                "color": "indigo",
                            },
                        ],
                    },
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": "Dark mode for reports ",
                            },
                            {
                                "type": "tag",
                                "text": "Not started",
                                "color": "gray",
                            },
                        ],
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
