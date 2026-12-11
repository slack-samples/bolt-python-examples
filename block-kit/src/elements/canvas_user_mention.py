from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a user mention in canvas content.
    https://docs.slack.dev/reference/block-kit/block-elements/canvas-user-mention-element/

    A rich text block with a canvas user mention in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.CanvasUserMention(
                        user_id="U123ABC456",
                    ),
                ]
            )
        ]
    )
    return block
