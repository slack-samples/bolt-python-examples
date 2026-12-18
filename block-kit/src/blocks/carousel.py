from slack_sdk.models.blocks import CardBlock, CarouselBlock
from slack_sdk.models.blocks.basic_components import MarkdownTextObject, PlainTextObject
from slack_sdk.models.blocks.block_elements import ButtonElement, ImageElement


def example01() -> CarouselBlock:
    """
    Displays related card blocks in a horizontally-scrolling container.
    https://docs.slack.dev/reference/block-kit/blocks/carousel-block/

    A sample carousel block.
    """
    block = CarouselBlock(
        elements=[
            CardBlock(
                block_id="carousel-card-1",
                icon=ImageElement(
                    image_url="https://docs.slack.dev/img/logos/slackbot.png",
                    alt_text="Icon",
                ),
                title=MarkdownTextObject(
                    text="MDR",
                    verbatim=False,
                ),
                subtitle=MarkdownTextObject(
                    text="Refining data files",
                    verbatim=False,
                ),
                hero_image=ImageElement(
                    image_url="https://docs.slack.dev/img/guides/surfaces/app_home_abstract.png",
                    alt_text="Sample hero image",
                ),
                body=MarkdownTextObject(
                    text="Blue badge required to gain access.",
                    verbatim=False,
                ),
                actions=[
                    ButtonElement(
                        text=PlainTextObject(text="Action Button", emoji=False),
                        action_id="button_action_1",
                    )
                ],
            ),
            CardBlock(
                block_id="carousel-card-2",
                icon=ImageElement(
                    image_url="https://docs.slack.dev/img/logos/slackbot.png",
                    alt_text="Icon",
                ),
                title=MarkdownTextObject(
                    text="O&D",
                    verbatim=False,
                ),
                subtitle=MarkdownTextObject(
                    text="Storage, maintenance, and rotation of art pieces",
                    verbatim=False,
                ),
                hero_image=ImageElement(
                    image_url="https://docs.slack.dev/img/guides/messaging/message-abstract.png",
                    alt_text="Sample hero image",
                ),
                body=MarkdownTextObject(
                    text="Green badge required to gain access.",
                    verbatim=False,
                ),
                actions=[
                    ButtonElement(
                        text=PlainTextObject(text="Action Button", emoji=False),
                        action_id="button_action_2",
                    )
                ],
            ),
            CardBlock(
                block_id="carousel-card-3",
                icon=ImageElement(
                    image_url="https://docs.slack.dev/img/logos/slackbot.png",
                    alt_text="Icon",
                ),
                title=MarkdownTextObject(
                    text="Wellness Center",
                    verbatim=False,
                ),
                subtitle=MarkdownTextObject(
                    text="Wellness sessions",
                    verbatim=False,
                ),
                hero_image=ImageElement(
                    image_url="https://docs.slack.dev/img/guides/surfaces/modals/modal-abstract.png",
                    alt_text="Sample hero image",
                ),
                body=MarkdownTextObject(
                    text="Please take a seat in the waiting room until called.",
                    verbatim=False,
                ),
                actions=[
                    ButtonElement(
                        text=PlainTextObject(text="Action Button", emoji=False),
                        action_id="button_action_3",
                    )
                ],
            ),
        ],
    )
    return block
