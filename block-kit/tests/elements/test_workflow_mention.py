import json

from src.elements import workflow_mention


def test_example01():
    block = workflow_mention.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "workflow_mention",
                        "workflow_id": "Wf123ABC456",
                        "function_trigger_id": "Ft123ABC456",
                        "text": "Run workflow",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
