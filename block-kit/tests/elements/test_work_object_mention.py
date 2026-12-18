import json

from src.elements import work_object_mention


def test_example01():
    block = work_object_mention.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "work_object_mention",
                        "entity_id": "E123ABC456",
                        "app_id": "A123ABC456",
                        "text": "Work object",
                        "url": "https://example.com/work-object",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
