from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as an inline preview of a message inside a canvas message.
    https://docs.slack.dev/reference/block-kit/block-elements/canvas-message-unfurl-element/

    A rich text block with a canvas message unfurl in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.CanvasMessageUnfurl(
                        root_message_ts="1783613573",
                        root_message_channel="CABCDEFGHI",
                    ),
                ]
            )
        ]
    )
    return block
