from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a Salesforce data field reference.
    https://docs.slack.dev/reference/block-kit/block-elements/salesforce-data-field-element/

    A rich text block with a Salesforce data field in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.SalesforceDataField(
                        salesforce_record_id="001ABC456DEF789",
                    ),
                ]
            )
        ]
    )
    return block


def example02() -> RichTextBlock:
    """
    A rich text block with a Salesforce data field that shows its field label.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="Borant renewal ",
                    ),
                    RichTextElementParts.SalesforceDataField(
                        salesforce_record_id="006ABC456DEF789",
                        salesforce_field_label="Close Date",
                        salesforce_field_api_name="CloseDate",
                        salesforce_include_field_label=True,
                    ),
                ]
            )
        ]
    )
    return block
