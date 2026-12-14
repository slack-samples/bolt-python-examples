from slack_sdk.models.blocks import CardBlock
from slack_sdk.models.blocks.basic_components import MarkdownTextObject, SlackIconObject


def example01() -> CardBlock:
    """
    Defines an object containing Slack icon information to be used in a card block.
    https://docs.slack.dev/reference/block-kit/composition-objects/slack-icon-object/

    A card block using slack_icon.
    """
    block = CardBlock(
        slack_icon=SlackIconObject(name="rocket"),
        title=MarkdownTextObject(text="Lumon Industries"),
        subtitle=MarkdownTextObject(text="Committed to work-life balance"),
        body=MarkdownTextObject(text="Please enjoy each card equally."),
    )
    return block
