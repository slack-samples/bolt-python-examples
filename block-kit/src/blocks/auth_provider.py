from slack_sdk.models.blocks import AuthProviderBlock
from slack_sdk.models.blocks.basic_components import Option, PlainTextObject
from slack_sdk.models.blocks.block_elements import OverflowMenuElement


def example01() -> AuthProviderBlock:
    """
    Displays authentication provider information, including its icon, name, and connection state.
    https://docs.slack.dev/reference/block-kit/blocks/auth-provider-block/

    An auth provider block for a connected account.
    """
    block = AuthProviderBlock(
        value="borant",
        name=PlainTextObject(text="Borant"),
        description=PlainTextObject(text="Get updates from Borant in Slack."),
        is_connected=True,
        icon_url="https://docs.slack.dev/img/logos/parrot.png",
        disconnect_url="https://accounts.example.com/disconnect",
        connected_identity=PlainTextObject(text="zev@example.com"),
        connected_context=PlainTextObject(text="Borant Corp workspace"),
        accessory=OverflowMenuElement(
            action_id="borant_manage",
            options=[
                Option(
                    text=PlainTextObject(text="Switch accounts"),
                    value="switch_accounts",
                ),
            ],
        ),
    )
    return block
