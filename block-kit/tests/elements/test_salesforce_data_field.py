import json

from src.elements import salesforce_data_field


def test_example01():
    block = salesforce_data_field.example01()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "salesforce_data_field",
                        "salesforce_record_id": "001ABC456DEF789",
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)


def test_example02():
    block = salesforce_data_field.example02()
    actual = block.to_dict()
    expected = {
        "type": "rich_text",
        "elements": [
            {
                "type": "rich_text_section",
                "elements": [
                    {
                        "type": "text",
                        "text": "Borant renewal ",
                    },
                    {
                        "type": "salesforce_data_field",
                        "salesforce_record_id": "006ABC456DEF789",
                        "salesforce_field_label": "Close Date",
                        "salesforce_field_api_name": "CloseDate",
                        "salesforce_include_field_label": True,
                    },
                ],
            },
        ],
    }
    assert json.dumps(actual, sort_keys=True) == json.dumps(expected, sort_keys=True)
