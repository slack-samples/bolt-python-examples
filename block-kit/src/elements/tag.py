from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextListElement,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a colored tag or pill.
    https://docs.slack.dev/reference/block-kit/block-elements/tag-element/

    A rich text block with a tag without a color.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Tag(
                        text="In progress",
                    ),
                ]
            )
        ]
    )
    return block


def example02() -> RichTextBlock:
    """
    A rich text block with tags in different colors after a line of text.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.Text(
                        text="Login times out on mobile ",
                    ),
                    RichTextElementParts.Tag(
                        text="Bug",
                        color="red",
                    ),
                    RichTextElementParts.Text(
                        text=" ",
                    ),
                    RichTextElementParts.Tag(
                        text="In review",
                        color="yellow",
                    ),
                    RichTextElementParts.Text(
                        text=" ",
                    ),
                    RichTextElementParts.Tag(
                        text="Mobile",
                        color="blue",
                    ),
                ]
            )
        ]
    )
    return block


def example03() -> RichTextBlock:
    """
    A rich text block with a bulleted list that has a status tag on each item.
    """
    block = RichTextBlock(
        elements=[
            RichTextListElement(
                style="bullet",
                elements=[
                    RichTextSectionElement(
                        elements=[
                            RichTextElementParts.Text(
                                text="Billing page redesign ",
                            ),
                            RichTextElementParts.Tag(
                                text="Shipped",
                                color="green",
                            ),
                        ]
                    ),
                    RichTextSectionElement(
                        elements=[
                            RichTextElementParts.Text(
                                text="Search filters ",
                            ),
                            RichTextElementParts.Tag(
                                text="In progress",
                                color="indigo",
                            ),
                        ]
                    ),
                    RichTextSectionElement(
                        elements=[
                            RichTextElementParts.Text(
                                text="Dark mode for reports ",
                            ),
                            RichTextElementParts.Tag(
                                text="Not started",
                                color="gray",
                            ),
                        ]
                    ),
                ],
            )
        ]
    )
    return block
