import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the apps.auth.external.get method
response = client.apps_auth_external_get(
    external_token_id="Et12345ABCDE",
    force_refresh=True,
)

# Inspect the response
print(response)
