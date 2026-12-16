from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a link to a Slack list record.
    https://docs.slack.dev/reference/block-kit/block-elements/list-record-element/

    A rich text block with a list record element in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.ListRecord(
                        file_id="F0123456789",
                    ),
                ]
            )
        ]
    )
    return block


def example02() -> RichTextBlock:
    """
    A rich text block with a list record element that has a record_id, title, and URL, inside a sentence.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="Ron is fixing ",
                    ),
                    RichTextElementParts.ListRecord(
                        file_id="F0123456789",
                        record_id="Rec0123456789",
                        text="Login times out on mobile",
                        url="https://example.slack.com/lists/T0123456789/F0123456789?record_id=Rec0123456789",
                    ),
                    RichTextElementParts.Text(
                        text=" this sprint.",
                    ),
                ]
            )
        ]
    )
    return block
