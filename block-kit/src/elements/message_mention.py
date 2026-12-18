from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a link to a Slack message.
    https://docs.slack.dev/reference/block-kit/block-elements/message-mention-element/

    A rich text block with a message mention in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.MessageMention(
                        channel_id="C123ABC456",
                        message_ts="1720710212.123456",
                    ),
                ]
            )
        ]
    )
    return block
