# Methods

An interface for querying information from and enacting change in a Slack workspace.

Read the [docs](https://docs.slack.dev/apis/web-api/) for explanations of concepts, or explore [reference](https://docs.slack.dev/reference/methods) pages for specific functionalities.

## Making a request

```sh
$ python3 -m venv .venv  # Create a virtual environment
$ source .venv/bin/activate  # Activate it, or .\.venv\Scripts\Activate on Windows
$ pip install -e .  # Install dependencies
$ cd src/chat  # Navigate to a method family
$ slack install --environment local  # Create an app
$ vim chat_post_message.py  # Edit arguments
$ export SLACK_TOKEN=xoxb-example  # Set if unchanged
$ slack run chat_post_message.py  # Make the request
```

## What's on call

### admin

- **[admin.analytics.channels.activity](https://docs.slack.dev/reference/methods/admin.analytics.channels.activity)**: Retrieves activity metrics for each channel of an organization or workspace for one day. Returns the same metrics as the channel analytics dashboard, sorted by channel ID. [Implementation](./src/admin/analytics/channels/admin_analytics_channels_activity.py).
- **[admin.analytics.channels.metadata](https://docs.slack.dev/reference/methods/admin.analytics.channels.metadata)**: Retrieves metadata for each channel of an organization or workspace: name, topic, purpose, sharing, and member counts as of the latest day with analytics data. Sorted by channel ID, with optional search by name. [Implementation](./src/admin/analytics/channels/admin_analytics_channels_metadata.py).
- **[admin.analytics.slackbot.skills](https://docs.slack.dev/reference/methods/admin.analytics.slackbot.skills)**: Retrieve per-user Slackbot skill usage for an Enterprise organization on a single date, returned as paginated JSON. [Implementation](./src/admin/analytics/slackbot/admin_analytics_slackbot_skills.py).
- **[admin.analytics.slackbot.tools](https://docs.slack.dev/reference/methods/admin.analytics.slackbot.tools)**: Retrieve per-user Slackbot tool usage for an Enterprise organization on a single date, returned as paginated JSON. [Implementation](./src/admin/analytics/slackbot/admin_analytics_slackbot_tools.py).
- **[admin.apps.mcp.servers.list](https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.list)**: List third-party app MCP servers approved for an organization. [Implementation](./src/admin/apps/mcp/servers/admin_apps_mcp_servers_list.py).
- **[admin.apps.mcp.servers.permissions.list](https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.permissions.list)**: List MCP servers for an app with their access control permissions. [Implementation](./src/admin/apps/mcp/servers/permissions/admin_apps_mcp_servers_permissions_list.py).
- **[admin.apps.mcp.servers.permissions.set](https://docs.slack.dev/reference/methods/admin.apps.mcp.servers.permissions.set)**: Set the access control permission for who can use an MCP server. [Implementation](./src/admin/apps/mcp/servers/permissions/admin_apps_mcp_servers_permissions_set.py).
- **[admin.conversations.bulkSetProperties](https://docs.slack.dev/reference/methods/admin.conversations.bulkSetProperties)**: Set properties on channels in bulk. [Implementation](./src/admin/conversations/admin_conversations_bulk_set_properties.py).
- **[admin.conversations.createForObjects](https://docs.slack.dev/reference/methods/admin.conversations.createForObjects)**: Create a Salesforce channel for the corresponding object provided. [Implementation](./src/admin/conversations/admin_conversations_create_for_objects.py).
- **[admin.conversations.linkObjects](https://docs.slack.dev/reference/methods/admin.conversations.linkObjects)**: Link a Salesforce record to a channel. [Implementation](./src/admin/conversations/admin_conversations_link_objects.py).
- **[admin.conversations.unlinkObjects](https://docs.slack.dev/reference/methods/admin.conversations.unlinkObjects)**: Unlink a Salesforce record from a channel. [Implementation](./src/admin/conversations/admin_conversations_unlink_objects.py).
- **[admin.slackbot.skills.list](https://docs.slack.dev/reference/methods/admin.slackbot.skills.list)**: Lists metadata for skills owned by the organization, including invite-only skills. [Implementation](./src/admin/slackbot/skills/admin_slackbot_skills_list.py).
- **[admin.slackbot.skills.publish](https://docs.slack.dev/reference/methods/admin.slackbot.skills.publish)**: Publishes Slackbot skills to an organization's catalog. [Implementation](./src/admin/slackbot/skills/admin_slackbot_skills_publish.py).
- **[admin.slackbot.skills.setAutoEnabled](https://docs.slack.dev/reference/methods/admin.slackbot.skills.setAutoEnabled)**: Sets who a Slackbot skill is automatically turned on for. [Implementation](./src/admin/slackbot/skills/admin_slackbot_skills_set_auto_enabled.py).
- **[admin.slackbot.skills.unpublish](https://docs.slack.dev/reference/methods/admin.slackbot.skills.unpublish)**: Removes Slackbot skills from the org catalog, preserving access, libraries, and deployments. [Implementation](./src/admin/slackbot/skills/admin_slackbot_skills_unpublish.py).

### agents

- **[agents.conversations.archive](https://docs.slack.dev/reference/methods/agents.conversations.archive)**: Archive a code channel. [Implementation](./src/agents/conversations/agents_conversations_archive.py).
- **[agents.conversations.create](https://docs.slack.dev/reference/methods/agents.conversations.create)**: Create a dedicated code channel for an agent session. [Implementation](./src/agents/conversations/agents_conversations_create.py).
- **[agents.conversations.getCanvas](https://docs.slack.dev/reference/methods/agents.conversations.getCanvas)**: Fetch a canvas attached to a code channel. [Implementation](./src/agents/conversations/agents_conversations_get_canvas.py).
- **[agents.conversations.listViews](https://docs.slack.dev/reference/methods/agents.conversations.listViews)**: List the views currently attached to a code channel. [Implementation](./src/agents/conversations/agents_conversations_list_views.py).
- **[agents.conversations.removeView](https://docs.slack.dev/reference/methods/agents.conversations.removeView)**: Remove a view from a code channel. [Implementation](./src/agents/conversations/agents_conversations_remove_view.py).
- **[agents.conversations.setCanvasContent](https://docs.slack.dev/reference/methods/agents.conversations.setCanvasContent)**: Replace the full markdown content of a plan canvas attached to a code channel. [Implementation](./src/agents/conversations/agents_conversations_set_canvas_content.py).
- **[agents.conversations.setCommands](https://docs.slack.dev/reference/methods/agents.conversations.setCommands)**: Register the set of agent-defined slash commands for the calling agent in a code channel. [Implementation](./src/agents/conversations/agents_conversations_set_commands.py).
- **[agents.conversations.setProperties](https://docs.slack.dev/reference/methods/agents.conversations.setProperties)**: Set properties on a code channel. [Implementation](./src/agents/conversations/agents_conversations_set_properties.py).
- **[agents.conversations.setView](https://docs.slack.dev/reference/methods/agents.conversations.setView)**: Create or update a view in a code channel. [Implementation](./src/agents/conversations/agents_conversations_set_view.py).
- **[agents.sessions.rename](https://docs.slack.dev/reference/methods/agents.sessions.rename)**: Rename an agent session. [Implementation](./src/agents/sessions/agents_sessions_rename.py).
- **[agents.sessions.setStatus](https://docs.slack.dev/reference/methods/agents.sessions.setStatus)**: Set an agent session's lifecycle status, creating the session if needed. [Implementation](./src/agents/sessions/agents_sessions_set_status.py).

### apps

- **[apps.auth.external.delete](https://docs.slack.dev/reference/methods/apps.auth.external.delete)**: Delete external auth tokens only on the Slack side. [Implementation](./src/apps/auth/external/apps_auth_external_delete.py).
- **[apps.auth.external.get](https://docs.slack.dev/reference/methods/apps.auth.external.get)**: Get the access token for the provided token ID. [Implementation](./src/apps/auth/external/apps_auth_external_get.py).
- **[apps.collaborators.add](https://docs.slack.dev/reference/methods/apps.collaborators.add)**: Add a collaborator to a managed app. [Implementation](./src/apps/collaborators/apps_collaborators_add.py).
- **[apps.collaborators.list](https://docs.slack.dev/reference/methods/apps.collaborators.list)**: List collaborators for a managed app. [Implementation](./src/apps/collaborators/apps_collaborators_list.py).
- **[apps.collaborators.remove](https://docs.slack.dev/reference/methods/apps.collaborators.remove)**: Remove a collaborator from a managed app. [Implementation](./src/apps/collaborators/apps_collaborators_remove.py).
- **[apps.connectManager](https://docs.slack.dev/reference/methods/apps.connectManager)**: Connect an existing app to the calling manager app so the manager app can configure it. The calling user must be an owner of the app being connected. [Implementation](./src/apps/apps_connect_manager.py).
- **[apps.disconnectManager](https://docs.slack.dev/reference/methods/apps.disconnectManager)**: Disconnect the manager app from a managed app so it is no longer managed. The managed app's developer regains full control. [Implementation](./src/apps/apps_disconnect_manager.py).
- **[apps.icon.set](https://docs.slack.dev/reference/methods/apps.icon.set)**: Sets the app icon. [Implementation](./src/apps/icon/apps_icon_set.py).
- **[apps.managed.permissions.set](https://docs.slack.dev/reference/methods/apps.managed.permissions.set)**: Set who can interact with a managed app. Lets the builder who created a managed app on a partner platform configure the app's permissions, using a user token or bot token from the manager app. Permissions can only be set before the app is installed: if the app is already installed, this method makes no change and returns the app's current permissions. [Implementation](./src/apps/managed/permissions/apps_managed_permissions_set.py).
- **[apps.managed.teamAccess.revoke](https://docs.slack.dev/reference/methods/apps.managed.teamAccess.revoke)**: Revoke a managed app's access to workspaces in an org. The app stays installed on the org, and only the workspace grants named in `team_ids` are removed. [Implementation](./src/apps/managed/teamAccess/apps_managed_team_access_revoke.py).
- **[apps.managedInstall](https://docs.slack.dev/reference/methods/apps.managedInstall)**: Install a managed app on behalf of a manager app. [Implementation](./src/apps/apps_managed_install.py).

### assistant

- **[assistant.search.context](https://docs.slack.dev/reference/methods/assistant.search.context)**: Searches messages, files, channels and users across your Slack organization. [Implementation](./src/assistant/search/assistant_search_context.py).
- **[assistant.search.info](https://docs.slack.dev/reference/methods/assistant.search.info)**: Returns search capabilities on a given team. [Implementation](./src/assistant/search/assistant_search_info.py).
- **[assistant.threads.setStatus](https://docs.slack.dev/reference/methods/assistant.threads.setStatus)**: Set the status for an AI assistant thread. [Implementation](./src/assistant/threads/assistant_threads_set_status.py).
- **[assistant.threads.setTitle](https://docs.slack.dev/reference/methods/assistant.threads.setTitle)**: Set the title for the given assistant thread. [Implementation](./src/assistant/threads/assistant_threads_set_title.py).

### blocks

- **[blocks.validate](https://docs.slack.dev/reference/methods/blocks.validate)**: Validates blocks, messages, and views Block Kit JSON payloads. [Implementation](./src/blocks/blocks_validate.py).

### bookmarks

- **[bookmarks.add](https://docs.slack.dev/reference/methods/bookmarks.add)**: Add bookmark to a channel. [Implementation](./src/bookmarks/bookmarks_add.py).
- **[bookmarks.edit](https://docs.slack.dev/reference/methods/bookmarks.edit)**: Edit bookmark. [Implementation](./src/bookmarks/bookmarks_edit.py).
- **[bookmarks.list](https://docs.slack.dev/reference/methods/bookmarks.list)**: List bookmark for the channel. [Implementation](./src/bookmarks/bookmarks_list.py).
- **[bookmarks.remove](https://docs.slack.dev/reference/methods/bookmarks.remove)**: Remove bookmark from the channel. [Implementation](./src/bookmarks/bookmarks_remove.py).

### canvases

- **[canvases.create](https://docs.slack.dev/reference/methods/canvases.create)**: Create canvas for a user. [Implementation](./src/canvases/canvases_create.py).
- **[canvases.getContent](https://docs.slack.dev/reference/methods/canvases.getContent)**: Get the content of a canvas as markdown (default) or HTML. [Implementation](./src/canvases/canvases_get_content.py).

### chat

- **[chat.appendStream](https://docs.slack.dev/reference/methods/chat.appendStream)**: Appends text to an existing streaming conversation. [Implementation](./src/chat/chat_append_stream.py).
- **[chat.postMessage](https://docs.slack.dev/reference/methods/chat.postmessage)**: Sends a message to a channel. [Implementation](./src/chat/chat_post_message.py).
- **[chat.startStream](https://docs.slack.dev/reference/methods/chat.startStream)**: Starts a new streaming conversation. [Implementation](./src/chat/chat_start_stream.py).
- **[chat.stopStream](https://docs.slack.dev/reference/methods/chat.stopStream)**: Stops a streaming conversation. [Implementation](./src/chat/chat_stop_stream.py).

### entity

- **[entity.acknowledgeCommentAction](https://docs.slack.dev/reference/methods/entity.acknowledgeCommentAction)**: Acknowledge a comment mutation (edit, delete, or post) on a work object entity. Apps call this endpoint to confirm they have processed a comment action, and the backend emits a dedicated RTM event to the user. [Implementation](./src/entity/entity_acknowledge_comment_action.py).
- **[entity.presentComments](https://docs.slack.dev/reference/methods/entity.presentComments)**: Provide comments for work objects. Apps call this endpoint to send per-user flexpane comment data to the client. [Implementation](./src/entity/entity_present_comments.py).

### functions

- **[functions.distributions.permissions.add](https://docs.slack.dev/reference/methods/functions.distributions.permissions.add)**: Grant users access to a custom slack function if its permission_type is set to named_entities. [Implementation](./src/functions/distributions/permissions/functions_distributions_permissions_add.py).
- **[functions.distributions.permissions.list](https://docs.slack.dev/reference/methods/functions.distributions.permissions.list)**: List the access type of a custom slack function and include the users, team or org ids with access if its permission_type is set to named_entities. [Implementation](./src/functions/distributions/permissions/functions_distributions_permissions_list.py).
- **[functions.distributions.permissions.remove](https://docs.slack.dev/reference/methods/functions.distributions.permissions.remove)**: Revoke user access to a custom slack function if permission_type set to named_entities. [Implementation](./src/functions/distributions/permissions/functions_distributions_permissions_remove.py).
- **[functions.distributions.permissions.set](https://docs.slack.dev/reference/methods/functions.distributions.permissions.set)**: Set the access type of a custom slack function and define the users, team or org ids to be granted access if permission_type is set to named_entities. [Implementation](./src/functions/distributions/permissions/functions_distributions_permissions_set.py).
- **[functions.workflows.steps.list](https://docs.slack.dev/reference/methods/functions.workflows.steps.list)**: List the steps of a specific function of a workflow's versions. [Implementation](./src/functions/workflows/steps/functions_workflows_steps_list.py).
- **[functions.workflows.steps.responses.export](https://docs.slack.dev/reference/methods/functions.workflows.steps.responses.export)**: Download form responses of a workflow. [Implementation](./src/functions/workflows/steps/responses/functions_workflows_steps_responses_export.py).

### oauth

- **[oauth.v2.access](https://docs.slack.dev/reference/methods/oauth.v2.access)**: Exchanges a temporary OAuth verifier code for an access token. [Implementation](./src/oauth/v2/oauth_v2_access.py).
- **[oauth.v2.beginShortTokenRotation](https://docs.slack.dev/reference/methods/oauth.v2.beginShortTokenRotation)**: Call this to rotate the secret on an old API token with a short secret. Must be paired with a call to oauth.v2.completeShortTokenRotation to confirm the change. [Implementation](./src/oauth/v2/oauth_v2_begin_short_token_rotation.py).
- **[oauth.v2.completeShortTokenRotation](https://docs.slack.dev/reference/methods/oauth.v2.completeShortTokenRotation)**: Call this to finish rotating the secret on an old API token with a short secret. Must be paired with a call to oauth.v2.beginShortTokenRotation to start the process. [Implementation](./src/oauth/v2/oauth_v2_complete_short_token_rotation.py).
- **[oauth.v2.user.access](https://docs.slack.dev/reference/methods/oauth.v2.user.access)**: Exchanges a temporary OAuth verifier code for a user access token. [Implementation](./src/oauth/v2/user/oauth_v2_user_access.py).

### slackbot

- **[slackbot.feedback.list](https://docs.slack.dev/reference/methods/slackbot.feedback.list)**: List the feedback people gave Slackbot in this org, newest first. Only the last 30 days are kept. [Implementation](./src/slackbot/feedback/slackbot_feedback_list.py).
- **[slackbot.skillSets.create](https://docs.slack.dev/reference/methods/slackbot.skillSets.create)**: Creates an empty, private Slackbot skill set and attempts to add it to the caller's library. [Implementation](./src/slackbot/skillSets/slackbot_skill_sets_create.py).
- **[slackbot.skillSets.delete](https://docs.slack.dev/reference/methods/slackbot.skillSets.delete)**: Deletes a Slackbot skill set. The skills in it, and their library entries, are kept. [Implementation](./src/slackbot/skillSets/slackbot_skill_sets_delete.py).
- **[slackbot.skillSets.info](https://docs.slack.dev/reference/methods/slackbot.skillSets.info)**: Returns one Slackbot skill set and the skills in it, in display order. [Implementation](./src/slackbot/skillSets/slackbot_skill_sets_info.py).
- **[slackbot.skillSets.items.add](https://docs.slack.dev/reference/methods/slackbot.skillSets.items.add)**: Adds skills to a Slackbot skill set. [Implementation](./src/slackbot/skillSets/items/slackbot_skill_sets_items_add.py).
- **[slackbot.skillSets.items.remove](https://docs.slack.dev/reference/methods/slackbot.skillSets.items.remove)**: Removes skills from a Slackbot skill set. [Implementation](./src/slackbot/skillSets/items/slackbot_skill_sets_items_remove.py).
- **[slackbot.skillSets.library.add](https://docs.slack.dev/reference/methods/slackbot.skillSets.library.add)**: Adds a Slackbot skill set to the caller's library. [Implementation](./src/slackbot/skillSets/library/slackbot_skill_sets_library_add.py).
- **[slackbot.skillSets.library.remove](https://docs.slack.dev/reference/methods/slackbot.skillSets.library.remove)**: Removes a Slackbot skill set from the caller's library. [Implementation](./src/slackbot/skillSets/library/slackbot_skill_sets_library_remove.py).
- **[slackbot.skillSets.list](https://docs.slack.dev/reference/methods/slackbot.skillSets.list)**: Lists Slackbot skill sets from the caller's point of view. The skills in each set are not included. [Implementation](./src/slackbot/skillSets/slackbot_skill_sets_list.py).
- **[slackbot.skillSets.update](https://docs.slack.dev/reference/methods/slackbot.skillSets.update)**: Changes a Slackbot skill set's display name or description. [Implementation](./src/slackbot/skillSets/slackbot_skill_sets_update.py).
- **[slackbot.skills.create](https://docs.slack.dev/reference/methods/slackbot.skills.create)**: Creates a skill from markdown instructions, or turns an existing canvas the caller owns into a skill. [Implementation](./src/slackbot/skills/slackbot_skills_create.py).
- **[slackbot.skills.delete](https://docs.slack.dev/reference/methods/slackbot.skills.delete)**: Deletes a Slackbot skill and its canvas, and removes it from every library, skill set, and the org catalog. [Implementation](./src/slackbot/skills/slackbot_skills_delete.py).
- **[slackbot.skills.info](https://docs.slack.dev/reference/methods/slackbot.skills.info)**: Returns one Slackbot skill, including its instructions. [Implementation](./src/slackbot/skills/slackbot_skills_info.py).
- **[slackbot.skills.library.add](https://docs.slack.dev/reference/methods/slackbot.skills.library.add)**: Turns a skill on in the caller's personal library. [Implementation](./src/slackbot/skills/library/slackbot_skills_library_add.py).
- **[slackbot.skills.library.remove](https://docs.slack.dev/reference/methods/slackbot.skills.library.remove)**: Turns a skill off in the caller's personal library. [Implementation](./src/slackbot/skills/library/slackbot_skills_library_remove.py).
- **[slackbot.skills.list](https://docs.slack.dev/reference/methods/slackbot.skills.list)**: Lists Slackbot skills from the caller's point of view. Instructions are not included. [Implementation](./src/slackbot/skills/slackbot_skills_list.py).
- **[slackbot.skills.update](https://docs.slack.dev/reference/methods/slackbot.skills.update)**: Changes a Slackbot skill's instructions or metadata. Only the inputs you send are changed; a call that changes nothing succeeds without writing. [Implementation](./src/slackbot/skills/slackbot_skills_update.py).
- **[slackbot.traces.list](https://docs.slack.dev/reference/methods/slackbot.traces.list)**: List Slackbot traces in this org as OTLP JSON, oldest first. Only the last 30 days are kept. Traces are loaded once a day, so a trace can take up to a day to show up. When pulling on a schedule, leave a gap of a day or more between `until` and now. [Implementation](./src/slackbot/traces/slackbot_traces_list.py).

### todos

- **[todos.create](https://docs.slack.dev/reference/methods/todos.create)**: Creates a to-do for the calling user, either a free-text to-do or one sourced from a Slack message. [Implementation](./src/todos/todos_create.py).
- **[todos.list](https://docs.slack.dev/reference/methods/todos.list)**: Returns the user's to-dos, including messages and files they've saved to act on, manually created to-dos, and Salesforce task to-dos. [Implementation](./src/todos/todos_list.py).
- **[todos.update](https://docs.slack.dev/reference/methods/todos.update)**: Updates one of the user's to-dos: mark it complete, reschedule it, snooze it, or retitle a manual to-do. A Salesforce task to-do can only be snoozed or woken with this method. [Implementation](./src/todos/todos_update.py).

### workflows

- **[workflows.triggers.permissions.add](https://docs.slack.dev/reference/methods/workflows.triggers.permissions.add)**: Allows users to run a trigger that has its permission type set to named_entities. [Implementation](./src/workflows/triggers/permissions/workflows_triggers_permissions_add.py).
- **[workflows.triggers.permissions.list](https://docs.slack.dev/reference/methods/workflows.triggers.permissions.list)**: Returns the permission type of a trigger and if applicable, includes the entities that have been granted access. [Implementation](./src/workflows/triggers/permissions/workflows_triggers_permissions_list.py).
- **[workflows.triggers.permissions.remove](https://docs.slack.dev/reference/methods/workflows.triggers.permissions.remove)**: Revoke an entity's access to a trigger that has its permission type set to named_entities. [Implementation](./src/workflows/triggers/permissions/workflows_triggers_permissions_remove.py).
- **[workflows.triggers.permissions.set](https://docs.slack.dev/reference/methods/workflows.triggers.permissions.set)**: Set the permission type for who can run a trigger. [Implementation](./src/workflows/triggers/permissions/workflows_triggers_permissions_set.py).
