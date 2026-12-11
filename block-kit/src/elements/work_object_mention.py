from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a Work Object reference.
    https://docs.slack.dev/reference/block-kit/block-elements/work-object-mention-element/

    A rich text block with a Work Object mention in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.WorkObjectMention(
                        entity_id="E123ABC456",
                        app_id="A123ABC456",
                        text="Work object",
                        url="https://example.com/work-object",
                    ),
                ]
            )
        ]
    )
    return block
