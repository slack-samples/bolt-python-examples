from slack_sdk.models.blocks import (
    ActionsBlock,
    LayoutBlock,
    LayoutItem,
    LayoutRow,
    SectionBlock,
)
from slack_sdk.models.blocks.basic_components import MarkdownTextObject, PlainTextObject
from slack_sdk.models.blocks.block_elements import ButtonElement


def example01() -> LayoutBlock:
    """
    Arranges other blocks into a grid of rows and side-by-side items.
    https://docs.slack.dev/reference/block-kit/blocks/layout-block/

    A sales agent summarizes a deal with structured side-by-side layout.
    """
    block = LayoutBlock(
        block_id="deal_summary_layout",
        label="Deal summary for Borant Corp",
        is_label_visible=True,
        rows=[
            LayoutRow(
                items=[
                    LayoutItem(
                        block=SectionBlock(
                            text=MarkdownTextObject(
                                text="*Stage*\nNegotiation",
                            ),
                        ),
                    ),
                    LayoutItem(
                        block=SectionBlock(
                            text=MarkdownTextObject(
                                text="*Amount*\n$125,000",
                            ),
                        ),
                    ),
                    LayoutItem(
                        block=SectionBlock(
                            text=MarkdownTextObject(
                                text="*Close*\n2026-08-15",
                            ),
                        ),
                    ),
                ],
            ),
            LayoutRow(
                items=[
                    LayoutItem(
                        block=SectionBlock(
                            text=MarkdownTextObject(
                                text="*Next Steps*\nSchedule sponsor meeting and finalize agreement",
                            ),
                        ),
                    ),
                ],
            ),
            LayoutRow(
                items=[
                    LayoutItem(
                        width="narrow",
                        horizontal_alignment="end",
                        block=ActionsBlock(
                            elements=[
                                ButtonElement(
                                    text=PlainTextObject(
                                        text="View in Salesforce",
                                    ),
                                    style="primary",
                                ),
                                ButtonElement(
                                    text=PlainTextObject(
                                        text="Update Stage",
                                    ),
                                    style="danger",
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        ],
    )
    return block
