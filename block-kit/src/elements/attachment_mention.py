from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a rich app attachment or entity reference.
    https://docs.slack.dev/reference/block-kit/block-elements/attachment-mention-element/

    A rich text block with an attachment mention in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.AttachmentMention(
                        url="https://example.com/attachment",
                    ),
                ]
            )
        ]
    )
    return block
