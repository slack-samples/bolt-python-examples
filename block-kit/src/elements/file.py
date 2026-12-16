from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a link to a Slack file.
    https://docs.slack.dev/reference/block-kit/block-elements/file-element/

    A rich text block with a file element in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.File(
                        file_id="F0123456789",
                    ),
                ]
            )
        ]
    )
    return block


def example02() -> RichTextBlock:
    """
    A rich text block with a file element that has a title and URL, inside a sentence.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="The signed contract is ",
                    ),
                    RichTextElementParts.File(
                        file_id="F0123456789",
                        text="borant-contract.pdf",
                        url="https://example.slack.com/files/U0123456789/F0123456789/borant-contract.pdf",
                    ),
                    RichTextElementParts.Text(
                        text=".",
                    ),
                ]
            )
        ]
    )
    return block
