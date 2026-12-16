from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as an AI citation (file, external, web, message, or memory).
    https://docs.slack.dev/reference/block-kit/block-elements/citation-element/

    A rich text block with a citation of a canvas, using a file details object.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="The launch moved to March 4.",
                    ),
                    RichTextElementParts.Citation(
                        url="https://example.slack.com/docs/T0123456789/F0123456789",
                        text="Borant launch plan",
                        index=1,
                        is_slack_url=True,
                        details=RichTextElementParts.CitationFileDetails(
                            descriptor="Canvas",
                            file_id="F0123456789",
                        ),
                    ),
                ]
            )
        ]
    )
    return block


def example02() -> RichTextBlock:
    """
    A rich text block with two citations in one answer, using web and message details objects.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="Borant's support hours are 8 AM to 6 PM Central",
                    ),
                    RichTextElementParts.Citation(
                        url="https://example.com/support",
                        text="Borant support",
                        index=1,
                        details=RichTextElementParts.CitationWebDetails(
                            display_name="example.com",
                            title="Borant support",
                            snippet="Our support team is available weekdays from 8 AM to 6 PM Central.",
                        ),
                    ),
                    RichTextElementParts.Text(
                        text=", and weekend coverage starts next month",
                    ),
                    RichTextElementParts.Citation(
                        url="https://example.slack.com/archives/C0123456789/p1720710212123456",
                        text="Message in #help-desk",
                        index=2,
                        is_slack_url=True,
                        details=RichTextElementParts.CitationMessageDetails(
                            channel="C0123456789",
                            message_ts="1720710212.123456",
                        ),
                    ),
                    RichTextElementParts.Text(
                        text=".",
                    ),
                ]
            )
        ]
    )
    return block
