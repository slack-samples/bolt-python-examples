import os

from slack_sdk import WebClient

# Read a token from an environment variable
token = os.environ.get("SLACK_TOKEN")

# Initialize
client = WebClient(token=token)

# Call the functions.distributions.permissions.set method
response = client.functions_distributions_permissions_set(
    function_id="Fn12345",
    permission_type="named_entities",
    user_ids=["U1234", "U2345", "U3456"],
)

# Inspect the response
print(response)
