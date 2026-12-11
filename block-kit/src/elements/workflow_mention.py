from slack_sdk.models.blocks import RichTextBlock
from slack_sdk.models.blocks.block_elements import (
    RichTextElementParts,
    RichTextSectionElement,
)


def example01() -> RichTextBlock:
    """
    Renders as a link to a workflow.
    https://docs.slack.dev/reference/block-kit/block-elements/workflow-mention-element/

    A rich text block with a workflow mention in a section.
    """
    block = RichTextBlock(
        elements=[
            RichTextSectionElement(
                elements=[
                    RichTextElementParts.WorkflowMention(
                        workflow_id="Wf123ABC456",
                        function_trigger_id="Ft123ABC456",
                        text="Run workflow",
                    ),
                ]
            )
        ]
    )
    return block
