from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a link to a canvas.
    https://docs.slack.dev/reference/block-kit/block-elements/canvas-element/

    A rich text block with a canvas link in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Canvas(
                        file_id="F123ABC456",
                    ),
                ]
            )
        ]
    )
    return block
