---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 549
  human_in_the_loop: 0
  name: Microsoft Teams Agentic Access
  operation_count: 1004
  slug: microsoft-teams-agentic-access
  summary_line: 1004 operations · 549 acting
api_count: 1
apis:
- baseURL: https://smba.trafficmanager.net/teams/
  baseurl_source: declared
  description: API for building conversational bots that interact with users in Microsoft Teams through the Bot Framework.
  name: Microsoft Teams Bot Framework API
  slug: microsoft-teams-bot-framework-api
- description: APIs for creating incoming webhooks and Office 365 connectors to post messages and notifications to Teams channels.
  name: Microsoft Teams Webhook and Connector API
  slug: microsoft-teams-webhook-and-connector-api
- description: APIs for building calling and meeting experiences in Teams including VoIP calls, group calls, IVR flows, and online meetings.
  name: Microsoft Teams Real-Time Communication APIs
  slug: microsoft-teams-real-time-communication-apis
- description: Hosted, tenant-scoped Teams MCP server (mcp_TeamsServer) documented in the Microsoft Agent 365 MCP server reference, exposing 25 Microsoft Graph chat, team and channel tools. Requires the McpServers.T
  name: Microsoft Teams MCP Server (Agent 365)
  slug: microsoft-teams-mcp-server
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The admin.teamsAdminRoot API from Microsoft Teams — 25 operation(s) for admin.teamsadminroot.
  name: Microsoft Teams Admin.teams Admin Root API
  phrasing_intents:
  - id: admin.GetTeams
    intent: List Teams administration settings
    question: What Teams administration settings are configured for my tenant?
  - id: admin.UpdateTeams
    intent: Update Teams administration settings
    question: Can I change the Teams policy or telephone number management settings?
  - id: admin.DeleteTeams
    intent: Delete Teams administration settings
    question: How do I remove the Teams administration settings from my tenant?
  - id: admin.teams.GetPolicy
    intent: Get the Teams policy assignment
    question: Which Teams policy is assigned to which users?
  - id: admin.teams.UpdatePolicy
    intent: Update the Teams policy assignment
    question: Can I change the user assignments in the Teams policy?
  - id: admin.teams.DeletePolicy
    intent: Delete the Teams policy assignment
    question: How do I remove the Teams policy assignment?
  - id: admin.teams.policy.getPolicyId
    intent: Get a Teams policy ID by name and type
    question: What is the GUID of a Teams policy by its name and type?
  - id: admin.teams.policy.ListUserAssignments
    intent: List Teams policy user assignments
    question: Which users have Teams policies assigned to them?
  phrasing_ops: 44
  slug: microsoft-teams-admin-teamsadminroot-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The appCatalogs.teamsApp API from Microsoft Teams — 7 operation(s) for appcatalogs.teamsapp.
  name: Microsoft Teams App Catalogs.teams App API
  phrasing_intents:
  - id: appCatalogs.ListTeamsApps
    intent: List apps in the organization app catalog
    question: Which apps are published to our organization's app catalog?
  - id: appCatalogs.CreateTeamsApps
    intent: Publish an app to the organization app catalog
    question: How do I publish a Teams app to our organization's app catalog?
  - id: appCatalogs.GetTeamsApps
    intent: Get an app from the organization app catalog
    question: What are the details of a specific app in our organization's app catalog?
  - id: appCatalogs.UpdateTeamsApps
    intent: Rename an app in the organization app catalog
    question: Can I change the display name of an app already in our organization's app catalog?
  - id: appCatalogs.DeleteTeamsApps
    intent: Remove an app from the organization app catalog
    question: How do I remove an app from our organization's app catalog?
  - id: appCatalogs.teamsApps.ListAppDefinitions
    intent: List versions of an app in the organization app catalog
    question: What versions of an app have been published to our organization's app catalog?
  - id: appCatalogs.teamsApps.CreateAppDefinitions
    intent: Add a version to an app in the organization app catalog
    question: How do I add a new version to an app already in our organization's app catalog?
  - id: appCatalogs.teamsApps.GetAppDefinitions
    intent: Get an app definition
    question: What information is stored in a Teams app definition?
  phrasing_ops: 15
  slug: microsoft-teams-appcatalogs-teamsapp-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chat.Actions API from Microsoft Teams — 8 operation(s) for chats.chat.actions.
  name: Microsoft Teams Chats.chat.Actions API
  phrasing_intents:
  - id: chats.chat.completeMigration
    intent: Complete a chat migration
    question: How do I finish migrating external messages into a chat?
  - id: chats.chat.hideForUser
    intent: Hide a chat for a user
    question: How do I hide a chat from a specific user?
  - id: chats.chat.markChatReadForUser
    intent: Mark a chat as read for a user
    question: How do I mark a chat as read for a particular user?
  - id: chats.chat.markChatUnreadForUser
    intent: Mark a chat as unread for a user
    question: How do I mark a chat as unread for a user?
  - id: chats.chat.removeAllAccessForUser
    intent: Remove a user's access to a chat
    question: How do I revoke a user's access to a chat?
  - id: chats.chat.sendActivityNotification
    intent: Send an activity feed notification in a chat
    question: How do I post a notification to the activity feed of a chat?
  - id: chats.chat.startMigration
    intent: Start migrating external messages into a chat
    question: How do I begin importing external messages into an existing chat?
  - id: chats.chat.unhideForUser
    intent: Unhide a chat for a user
    question: How do I unhide a chat for a user?
  phrasing_ops: 8
  slug: microsoft-teams-chats-chat-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chat API from Microsoft Teams — 3 operation(s) for chats.chat.
  name: Microsoft Teams Chats.chat API
  phrasing_intents:
  - id: chats.chat.ListChat
    intent: List chats I'm in
    question: Which Teams chats am I a member of?
  - id: chats.chat.CreateChat
    intent: Start a new chat
    question: How do I create a new chat with a group of people?
  - id: chats.chat.GetChat
    intent: Get a chat without its messages
    question: What are the details of one chat, without its messages?
  - id: chats.chat.UpdateChat
    intent: Update a chat's properties
    question: Can I rename a chat or change its topic?
  - id: chats.chat.DeleteChat
    intent: Delete a chat
    question: How do I delete a chat I no longer need?
  - id: chats.GetCount-61c7
    intent: Count my chats
    question: How many chats do I have?
  phrasing_ops: 6
  slug: microsoft-teams-chats-chat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chat.Functions API from Microsoft Teams — 2 operation(s) for chats.chat.functions.
  name: Microsoft Teams Chats.chat.Functions API
  phrasing_intents:
  - id: chats.getAllMessages
    intent: Export all chat messages
    question: How do I export every message from every chat a user is in?
  - id: chats.getAllRetainedMessages
    intent: Export retained chat messages
    question: How do I export only the messages that are retained in my chats?
  phrasing_ops: 2
  slug: microsoft-teams-chats-chat-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chatMessage API from Microsoft Teams — 26 operation(s) for chats.chatmessage.
  name: Microsoft Teams Chats.chat Message API
  phrasing_intents:
  - id: chats.ListMessages
    intent: List messages in a chat
    question: What messages have been exchanged in a Teams chat?
  - id: chats.CreateMessages
    intent: Send a message to a chat
    question: How do I post a message in a Teams chat?
  - id: chats.GetMessages
    intent: Get a message in a chat
    question: How do I read one specific message from a chat?
  - id: chats.UpdateMessages
    intent: Edit a message in a chat
    question: How do I edit a message I already sent in a chat?
  - id: chats.DeleteMessages
    intent: Delete a message from a chat
    question: How do I delete a message from a Teams chat?
  - id: chats.messages.ListHostedContents
    intent: List hosted content in a chat message
    question: Which files or images are attached to a chat message?
  - id: chats.messages.CreateHostedContents
    intent: Attach a file to a chat message
    question: How do I attach a file to a message in a Teams chat?
  - id: chats.messages.GetHostedContents
    intent: Get hosted content from a chat message
    question: How do I retrieve one hosted content object from a chat message?
  phrasing_ops: 42
  slug: microsoft-teams-chats-chatmessage-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.chatMessageInfo API from Microsoft Teams — 1 operation(s) for chats.chatmessageinfo.
  name: Microsoft Teams Chats.chat Message Info API
  phrasing_intents:
  - id: chats.GetLastMessagePreview
    intent: Preview the last message in a chat
    question: What does the last message in a chat say?
  - id: chats.UpdateLastMessagePreview
    intent: Update a chat's last message preview
    question: How do I change what the last message preview shows for a chat?
  - id: chats.DeleteLastMessagePreview
    intent: Clear the last message preview of a chat
    question: Can I clear the last message preview from a chat?
  phrasing_ops: 3
  slug: microsoft-teams-chats-chatmessageinfo-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.conversationMember API from Microsoft Teams — 5 operation(s) for chats.conversationmember.
  name: Microsoft Teams Chats.conversation Member API
  phrasing_intents:
  - id: chats.ListMembers
    intent: List members of a chat
    question: Who are the members of a Teams chat?
  - id: chats.CreateMembers
    intent: Add a member to a chat
    question: How do I add someone to a Teams chat?
  - id: chats.GetMembers
    intent: Get a chat member
    question: What roles does a specific member have in a chat?
  - id: chats.UpdateMembers
    intent: Update a chat member's roles
    question: Can I change a member's roles in a chat?
  - id: chats.DeleteMembers
    intent: Remove a member from a chat
    question: How do I remove someone from a Teams chat?
  - id: chats.members.GetCount-9627
    intent: Count members of a chat
    question: How many members does a chat have?
  - id: chats.chat.members.add
    intent: Add several members to a chat at once
    question: Can I add multiple people to a chat in one request?
  - id: chats.chat.members.remove
    intent: Remove several members from a chat at once
    question: Can I remove multiple people from a chat in one request?
  phrasing_ops: 8
  slug: microsoft-teams-chats-conversationmember-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.pinnedChatMessageInfo API from Microsoft Teams — 4 operation(s) for chats.pinnedchatmessageinfo.
  name: Microsoft Teams Chats.pinned Chat Message Info API
  phrasing_intents:
  - id: chats.ListPinnedMessages
    intent: List pinned messages in a chat
    question: Which messages are pinned in a Teams chat?
  - id: chats.CreatePinnedMessages
    intent: Pin a message in a chat
    question: How do I pin a message to a Teams chat?
  - id: chats.GetPinnedMessages
    intent: Get a pinned message in a chat
    question: What message is pinned at a given position in a chat?
  - id: chats.UpdatePinnedMessages
    intent: Update a pinned message entry in a chat
    question: How do I change the details of a pinned message entry I already have in a Teams chat?
  - id: chats.DeletePinnedMessages
    intent: Unpin a message from a chat
    question: How do I unpin a message from a Teams chat?
  - id: chats.pinnedMessages.GetMessage
    intent: Get the message behind a pinned message
    question: What is the actual message text behind a pinned message?
  - id: chats.pinnedMessages.GetCount-ad15
    intent: Count pinned messages in a chat
    question: How many messages are pinned in a Teams chat?
  phrasing_ops: 7
  slug: microsoft-teams-chats-pinnedchatmessageinfo-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.resourceSpecificPermissionGrant API from Microsoft Teams — 3 operation(s) for chats.resourcespecificpermissiongrant.
  name: Microsoft Teams Chats.resource Specific Permission Grant API
  phrasing_intents:
  - id: chats.ListPermissionGrants
    intent: List apps with access to a chat
    question: Which Microsoft Entra apps have been granted access to a Teams chat?
  - id: chats.CreatePermissionGrants
    intent: Grant an app access to a chat
    question: How do I give a Microsoft Entra app access to a Teams chat?
  - id: chats.GetPermissionGrants
    intent: Get a chat permission grant
    question: What permission grant exists for a specific app on a chat?
  - id: chats.UpdatePermissionGrants
    intent: Change a chat permission grant
    question: Can I change the permission type of an existing app grant on a chat?
  - id: chats.DeletePermissionGrants
    intent: Revoke an app's access to a chat
    question: How do I revoke an app's access to a Teams chat?
  - id: chats.permissionGrants.GetCount-7597
    intent: Count permission grants on a chat
    question: How many resource-specific permission grants does a chat have?
  phrasing_ops: 6
  slug: microsoft-teams-chats-resourcespecificpermissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.targetedChatMessage API from Microsoft Teams — 20 operation(s) for chats.targetedchatmessage.
  name: Microsoft Teams Chats.targeted Chat Message API
  phrasing_intents:
  - id: chats.ListTargetedMessages
    intent: List targeted messages in a chat
    question: Which targeted messages are visible to specific users in a chat?
  - id: chats.CreateTargetedMessages
    intent: Send a targeted message to a user
    question: How do I send a message to one specific recipient in a chat?
  - id: chats.GetTargetedMessages
    intent: Get a targeted message in a chat
    question: What does a specific targeted message in a chat say?
  - id: chats.UpdateTargetedMessages
    intent: Change a targeted message's recipient
    question: Can I change who a targeted message is sent to?
  - id: chats.DeleteTargetedMessages
    intent: Delete a targeted message from a chat
    question: How do I remove a targeted message from a chat?
  - id: chats.targetedMessages.ListHostedContents
    intent: List hosted content in a targeted message
    question: What images or code snippets are hosted in a targeted message?
  - id: chats.targetedMessages.CreateHostedContents
    intent: Host content in a targeted message
    question: How do I attach an image or code snippet to a targeted message?
  - id: chats.targetedMessages.GetHostedContents
    intent: Get hosted content in a targeted message
    question: What is the content of one hosted file in a targeted message?
  phrasing_ops: 36
  slug: microsoft-teams-chats-targetedchatmessage-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.teamsAppInstallation API from Microsoft Teams — 6 operation(s) for chats.teamsappinstallation.
  name: Microsoft Teams Chats.teams App Installation API
  phrasing_intents:
  - id: chats.ListInstalledApps
    intent: List apps installed in a chat
    question: Which apps are installed in a Teams chat?
  - id: chats.CreateInstalledApps
    intent: Install an app in a chat
    question: How do I install a Teams app into a chat?
  - id: chats.GetInstalledApps
    intent: Get an app installed in a chat
    question: What app is installed at a given installation ID in a chat?
  - id: chats.UpdateInstalledApps
    intent: Update an app installed in a chat
    question: Can I change the consented permissions of an app already installed in a chat?
  - id: chats.DeleteInstalledApps
    intent: Uninstall an app from a chat
    question: How do I remove a Teams app from a chat?
  - id: chats.chat.installedApps.teamsAppInstallation.upgrade
    intent: Upgrade an app in a chat
    question: How do I upgrade an app already installed in a chat?
  - id: chats.installedApps.GetTeamsApp
    intent: Get the app behind a chat installation
    question: Which Teams app does a given chat app installation belong to?
  - id: chats.installedApps.GetTeamsAppDefinition
    intent: Get an app's definition in a chat
    question: Which version of the app is installed in a chat?
  phrasing_ops: 9
  slug: microsoft-teams-chats-teamsappinstallation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The chats.teamsTab API from Microsoft Teams — 4 operation(s) for chats.teamstab.
  name: Microsoft Teams Chats.teams Tab API
  phrasing_intents:
  - id: chats.ListTabs
    intent: List tabs in a chat
    question: Which tabs are pinned in a chat?
  - id: chats.CreateTabs
    intent: Pin a tab to a chat
    question: How do I pin a new tab to a chat?
  - id: chats.GetTabs
    intent: Get a tab in a chat
    question: What app and configuration does a chat tab have?
  - id: chats.UpdateTabs
    intent: Update a chat tab's configuration
    question: Can I change the configuration of a tab already in a chat?
  - id: chats.DeleteTabs
    intent: Unpin a tab from a chat
    question: How do I unpin a tab from a chat?
  - id: chats.tabs.GetTeamsApp
    intent: Get the app behind a chat tab
    question: Which Teams app is a chat tab linked to?
  - id: chats.tabs.GetCount-b645
    intent: Count tabs in a chat
    question: How many tabs are in a chat?
  phrasing_ops: 7
  slug: microsoft-teams-chats-teamstab-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.team API from Microsoft Teams — 4 operation(s) for groups.team.
  name: Microsoft Teams Groups.team API
  phrasing_intents:
  - id: groups.team.channels.tabs.GetTeamsApp
    intent: Get the app behind a channel tab
    question: Which Teams app is installed on a tab in a group channel?
  - id: groups.team.installedApps.GetTeamsApp
    intent: Get the app installed in a team
    question: Which app is installed in a team?
  - id: groups.team.installedApps.GetTeamsAppDefinition
    intent: Get an installed app's app definition
    question: What version details does an installed app have?
  - id: groups.team.primaryChannel.tabs.GetTeamsApp
    intent: Get the app behind the team's primary tab
    question: Which app is on the primary tab of a team?
  phrasing_ops: 4
  slug: microsoft-teams-groups-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.chat API from Microsoft Teams — 82 operation(s) for me.chat.
  name: Microsoft Teams Me.chat API
  phrasing_intents:
  - id: me.ListChats
    intent: List my chats
    question: Which chats do I have in Teams?
  - id: me.CreateChats
    intent: Start a new chat
    question: How do I start a new chat with a colleague?
  - id: me.GetChats
    intent: Get a chat
    question: What are the details of one of my chats?
  - id: me.UpdateChats
    intent: Update a chat
    question: Can I rename an existing chat?
  - id: me.DeleteChats
    intent: Delete a chat
    question: How do I delete a chat I no longer need?
  - id: me.chats.ListInstalledApps
    intent: List apps installed in a chat
    question: Which apps are installed in a chat?
  - id: me.chats.CreateInstalledApps
    intent: Install an app in a chat
    question: How do I add an app to a personal chat in Teams?
  - id: me.chats.GetInstalledApps
    intent: Get an installed app in a chat
    question: What are the details of one app installed in a chat?
  phrasing_ops: 134
  slug: microsoft-teams-me-chat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.team API from Microsoft Teams — 4 operation(s) for me.team.
  name: Microsoft Teams Me.team API
  phrasing_intents:
  - id: me.joinedTeams.channels.tabs.GetTeamsApp
    intent: Get the app behind a tab in a joined team
    question: Which Teams app is a tab in one of my joined teams linked to?
  - id: me.joinedTeams.installedApps.GetTeamsApp
    intent: Get the app installed in a joined team
    question: What app is installed in a team I've joined?
  - id: me.joinedTeams.installedApps.GetTeamsAppDefinition
    intent: Get the app definition of an installed app
    question: Which version of the app is installed in a joined team?
  - id: me.joinedTeams.primaryChannel.tabs.GetTeamsApp
    intent: Get the app behind a tab
    question: Which Teams app is a tab in my team's main channel linked to?
  phrasing_ops: 4
  slug: microsoft-teams-me-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.userTeamwork API from Microsoft Teams — 15 operation(s) for me.userteamwork.
  name: Microsoft Teams Me.user Teamwork API
  phrasing_intents:
  - id: me.GetTeamwork
    intent: Get my Teams user profile
    question: What Teams features are available to me?
  - id: me.UpdateTeamwork
    intent: Update my Teams user profile
    question: How do I change my Teams locale or region?
  - id: me.DeleteTeamwork
    intent: Delete my Teams user profile
    question: Can I delete my Teams user profile?
  - id: me.teamwork.ListAssociatedTeams
    intent: List teams I'm associated with
    question: Which Teams teams am I associated with?
  - id: me.teamwork.CreateAssociatedTeams
    intent: Associate a team with my user profile
    question: How do I associate a new team with my user profile?
  - id: me.teamwork.GetAssociatedTeams
    intent: Get one associated team
    question: What are the details of a specific team I'm associated with?
  - id: me.teamwork.UpdateAssociatedTeams
    intent: Update an associated team
    question: How do I change the settings of a team I'm associated with?
  - id: me.teamwork.DeleteAssociatedTeams
    intent: Remove a team from my user profile
    question: Can I remove a team from my associated teams?
  phrasing_ops: 23
  slug: microsoft-teams-me-userteamwork-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.channel API from Microsoft Teams — 130 operation(s) for teams.channel.
  name: Microsoft Teams Teams.channel API
  phrasing_intents:
  - id: teams.ListAllChannels
    intent: List channels shared with a team
    question: Which channels are shared with a team, not just hosted in it?
  - id: teams.GetAllChannels
    intent: Get one channel shared with a team
    question: How do I look up a single incoming channel on a team?
  - id: teams.allChannels.GetCount-f86a
    intent: Count channels shared with a team
    question: How many channels has a team been shared into?
  - id: teams.ListChannels
    intent: List channels hosted in a team
    question: What channels are hosted in this team?
  - id: teams.CreateChannels
    intent: Create a channel in a team
    question: How do I create a new channel in a team?
  - id: teams.GetChannels
    intent: Get a channel hosted in a team
    question: How do I look up one channel in a team?
  - id: teams.UpdateChannels
    intent: Rename or update a channel
    question: How do I rename a channel in a team?
  - id: teams.DeleteChannels
    intent: Delete a channel from a team
    question: How do I delete a channel from a team?
  phrasing_ops: 195
  slug: microsoft-teams-teams-channel-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.conversationMember API from Microsoft Teams — 5 operation(s) for teams.conversationmember.
  name: Microsoft Teams Teams.conversation Member API
  phrasing_intents:
  - id: teams.ListMembers
    intent: List members of a team
    question: Who are the members of a particular team?
  - id: teams.CreateMembers
    intent: Add a member to a team
    question: How do I add a new person to a team?
  - id: teams.GetMembers
    intent: Get a team member
    question: What roles does a specific team member hold?
  - id: teams.UpdateMembers
    intent: Change a team member's roles
    question: How do I promote a team member to owner?
  - id: teams.DeleteMembers
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  - id: teams.members.GetCount-717b
    intent: Count team members
    question: How many members does a team have?
  - id: teams.team.members.add
    intent: Add several members to a team at once
    question: Can I add multiple people to a team in one request?
  - id: teams.team.members.remove
    intent: Remove several members from a team at once
    question: Can I remove several people from a team in a single call?
  phrasing_ops: 8
  slug: microsoft-teams-teams-conversationmember-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.group API from Microsoft Teams — 3 operation(s) for teams.group.
  name: Microsoft Teams Teams.group API
  phrasing_intents:
  - id: teams.GetGroup
    intent: Get the directory group behind a team
    question: Which directory group object represents a team?
  - id: teams.group.ListServiceProvisioningErrors
    intent: List provisioning errors on a team's group
    question: Why did provisioning fail for a team's directory group?
  - id: teams.group.ServiceProvisioningErrors.GetCount-f5fe
    intent: Count provisioning errors on a team's group
    question: How many provisioning errors exist on a team's group?
  phrasing_ops: 3
  slug: microsoft-teams-teams-group-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.profilePhoto API from Microsoft Teams — 2 operation(s) for teams.profilephoto.
  name: Microsoft Teams Teams.profile Photo API
  phrasing_intents:
  - id: teams.GetPhoto
    intent: Get a team's profile photo metadata
    question: What sizes are available for a team's profile photo?
  - id: teams.UpdatePhoto
    intent: Update a team's profile photo
    question: How do I upload a new profile photo for a team?
  - id: teams.GetPhotoContent
    intent: Download a team's profile photo
    question: How do I download the actual image of a team's profile photo?
  - id: teams.UpdatePhotoContent
    intent: Replace a team's profile photo image
    question: Can I replace a team's profile photo with a new image file?
  - id: teams.DeletePhotoContent
    intent: Remove a team's profile photo
    question: How do I remove the profile photo from a team?
  phrasing_ops: 5
  slug: microsoft-teams-teams-profilephoto-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.resourceSpecificPermissionGrant API from Microsoft Teams — 3 operation(s) for teams.resourcespecificpermissiongrant.
  name: Microsoft Teams Teams.resource Specific Permission Grant API
  phrasing_intents:
  - id: teams.ListPermissionGrants
    intent: List apps with access to a team
    question: Which Microsoft Entra apps have been granted access to a team?
  - id: teams.CreatePermissionGrants
    intent: Grant an app access to a team
    question: How do I give a Microsoft Entra app access to a team?
  - id: teams.GetPermissionGrants
    intent: Get a team permission grant
    question: What permission grant exists for a specific app on a team?
  - id: teams.UpdatePermissionGrants
    intent: Change a team permission grant
    question: Can I change the permission type on an existing app grant for a team?
  - id: teams.DeletePermissionGrants
    intent: Revoke an app's access to a team
    question: How do I revoke an app's access to a team?
  - id: teams.permissionGrants.GetCount-34e2
    intent: Count apps with access to a team
    question: How many apps have been granted access to a team?
  phrasing_ops: 6
  slug: microsoft-teams-teams-resourcespecificpermissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.schedule API from Microsoft Teams — 40 operation(s) for teams.schedule.
  name: Microsoft Teams Teams.schedule API
  phrasing_intents:
  - id: teams.GetSchedule
    intent: Get a team's schedule
    question: Is the team schedule provisioned yet, and what is its status?
  - id: teams.SetSchedule
    intent: Create or replace a team schedule
    question: How do I create a schedule for a team?
  - id: teams.DeleteSchedule
    intent: Delete a team's schedule
    question: How do I delete a team's schedule?
  - id: teams.schedule.ListDayNotes
    intent: List day notes on a team schedule
    question: What notes have been posted on the team schedule?
  - id: teams.schedule.CreateDayNotes
    intent: Post a note on a team schedule
    question: How do I post a note on the team schedule?
  - id: teams.schedule.GetDayNotes
    intent: Get a day note on a team schedule
    question: What does a specific day note on the team schedule say?
  - id: teams.schedule.UpdateDayNotes
    intent: Update a day note on a team schedule
    question: How do I edit a note already posted on the team schedule?
  - id: teams.schedule.DeleteDayNotes
    intent: Delete a day note from a team schedule
    question: How do I delete a note from the team schedule?
  phrasing_ops: 75
  slug: microsoft-teams-teams-schedule-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.team.Actions API from Microsoft Teams — 5 operation(s) for teams.team.actions.
  name: Microsoft Teams Teams.team.Actions API
  phrasing_intents:
  - id: teams.team.archive
    intent: Archive a team
    question: How do I archive a team so members can no longer edit it?
  - id: teams.team.clone
    intent: Clone a team
    question: How do I make a copy of a team with its tabs?
  - id: teams.team.completeMigration
    intent: Complete a team migration
    question: How do I finish a team message migration so no more messages can be imported?
  - id: teams.team.sendActivityNotification
    intent: Send an activity feed notification
    question: How do I post a notification to a team's activity feed?
  - id: teams.team.unarchive
    intent: Restore an archived team
    question: How do I restore a team that was archived?
  phrasing_ops: 5
  slug: microsoft-teams-teams-team-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.team API from Microsoft Teams — 3 operation(s) for teams.team.
  name: Microsoft Teams Teams.team API
  phrasing_intents:
  - id: teams.team.ListTeam
    intent: List Teams in the organization
    question: Which Teams exist in my organization?
  - id: teams.team.CreateTeam
    intent: Create a new Team
    question: How do I create a new Teams team?
  - id: teams.team.GetTeam
    intent: Get a Team's properties and members
    question: What are the properties and members of a specific Team?
  - id: teams.team.UpdateTeam
    intent: Update a Team's properties
    question: How do I rename an existing Team?
  - id: teams.team.DeleteTeam
    intent: Delete a Team
    question: How do I delete a Teams team?
  - id: teams.GetCount-ff25
    intent: Count Teams in the organization
    question: How many Teams exist in my organization?
  phrasing_ops: 6
  slug: microsoft-teams-teams-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.team.Functions API from Microsoft Teams — 1 operation(s) for teams.team.functions.
  name: Microsoft Teams Teams.team.Functions API
  phrasing_intents:
  - id: teams.getAllMessages
    intent: List all messages in a team
    question: How do I get every message from a team's chat?
  phrasing_ops: 1
  slug: microsoft-teams-teams-team-functions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.teamsAppInstallation API from Microsoft Teams — 6 operation(s) for teams.teamsappinstallation.
  name: Microsoft Teams Teams.teams App Installation API
  phrasing_intents:
  - id: teams.ListInstalledApps
    intent: List apps installed in a team
    question: Which apps are installed in one of my Teams?
  - id: teams.CreateInstalledApps
    intent: Install an app in a team
    question: How do I add a Teams app to a team?
  - id: teams.GetInstalledApps
    intent: Get an app installed in a team
    question: What app is installed at a given installation ID in a team?
  - id: teams.UpdateInstalledApps
    intent: Change an installed app in a team
    question: Can I update the consented permissions of an app installed in a team?
  - id: teams.DeleteInstalledApps
    intent: Uninstall an app from a team
    question: How do I remove an app from a team?
  - id: teams.team.installedApps.teamsAppInstallation.upgrade
    intent: Upgrade an installed app in a team
    question: How do I upgrade an app that's already installed in a team?
  - id: teams.installedApps.GetTeamsApp
    intent: Get the app installed in a team
    question: Which Teams app is installed at a given installation ID?
  - id: teams.installedApps.GetTeamsAppDefinition
    intent: Get the app version definition
    question: What version details are stored for an installed app?
  phrasing_ops: 9
  slug: microsoft-teams-teams-teamsappinstallation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.teamsAsyncOperation API from Microsoft Teams — 3 operation(s) for teams.teamsasyncoperation.
  name: Microsoft Teams Teams.teams Async Operation API
  phrasing_intents:
  - id: teams.ListOperations
    intent: List async operations on a team
    question: Which long-running operations are in progress on my team?
  - id: teams.CreateOperations
    intent: Start an async operation on a team
    question: How do I queue an asynchronous operation on a team?
  - id: teams.GetOperations
    intent: Get an async operation on a team
    question: Has a particular async operation on my team finished?
  - id: teams.UpdateOperations
    intent: Update an async operation on a team
    question: Can I change the status of an existing team operation?
  - id: teams.DeleteOperations
    intent: Cancel an async operation on a team
    question: Can I cancel a long-running operation on a team?
  - id: teams.operations.GetCount-66af
    intent: Count async operations on a team
    question: How many async operations has my team run?
  phrasing_ops: 6
  slug: microsoft-teams-teams-teamsasyncoperation-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.teamsTemplate API from Microsoft Teams — 1 operation(s) for teams.teamstemplate.
  name: Microsoft Teams Teams.teams Template API
  phrasing_intents:
  - id: teams.GetTemplate
    intent: Get the template a team was created from
    question: Which template was a team created from?
  phrasing_ops: 1
  slug: microsoft-teams-teams-teamstemplate-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teams.teamworkTag API from Microsoft Teams — 6 operation(s) for teams.teamworktag.
  name: Microsoft Teams Teams.teamwork Tag API
  phrasing_intents:
  - id: teams.ListTags
    intent: List tags on a team
    question: What tags have been defined on a team?
  - id: teams.CreateTags
    intent: Create a tag on a team
    question: How do I create a new tag for members of a team?
  - id: teams.GetTags
    intent: Get a team tag
    question: What are the properties of one tag on a team?
  - id: teams.UpdateTags
    intent: Update a team tag
    question: How do I rename or retag an existing team tag?
  - id: teams.DeleteTags
    intent: Delete a team tag
    question: How do I delete a tag from a team permanently?
  - id: teams.tags.ListMembers
    intent: List members of a team tag
    question: Who are the members of a tag on a team?
  - id: teams.tags.CreateMembers
    intent: Add a member to a team tag
    question: How do I add a user to a tag on a team?
  - id: teams.tags.GetMembers
    intent: Get a member of a team tag
    question: Which members belong to a standard tag on my team?
  phrasing_ops: 12
  slug: microsoft-teams-teams-teamworktag-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamsTemplates.teamsTemplate API from Microsoft Teams — 3 operation(s) for teamstemplates.teamstemplate.
  name: Microsoft Teams Teams Templates.teams Template API
  phrasing_intents:
  - id: teamsTemplates.teamsTemplate.ListTeamsTemplate
    intent: List team templates
    question: What team templates are available for creating new teams?
  - id: teamsTemplates.teamsTemplate.CreateTeamsTemplate
    intent: Create a team template
    question: How do I create a reusable template for new Teams?
  - id: teamsTemplates.teamsTemplate.GetTeamsTemplate
    intent: Get a team template
    question: What does a specific team template contain?
  - id: teamsTemplates.teamsTemplate.UpdateTeamsTemplate
    intent: Update a team template
    question: How do I change an existing team template?
  - id: teamsTemplates.teamsTemplate.DeleteTeamsTemplate
    intent: Delete a team template
    question: Can I delete a team template I no longer use?
  - id: teamsTemplates.GetCount-3b4a
    intent: Count team templates
    question: How many team templates exist?
  phrasing_ops: 6
  slug: microsoft-teams-teamstemplates-teamstemplate-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.deletedChat API from Microsoft Teams — 4 operation(s) for teamwork.deletedchat.
  name: Microsoft Teams Teamwork.deleted Chat API
  phrasing_intents:
  - id: teamwork.ListDeletedChats
    intent: List deleted chats
    question: Which Teams chats have been deleted?
  - id: teamwork.CreateDeletedChats
    intent: Create a deleted chat object
    question: Can I create a deleted chat object for teamwork?
  - id: teamwork.GetDeletedChats
    intent: Get a deleted chat
    question: How do I read the details of one deleted chat?
  - id: teamwork.UpdateDeletedChats
    intent: Update a deleted chat object
    question: Can I change a deleted chat object's type?
  - id: teamwork.DeleteDeletedChats
    intent: Delete a deleted chat object
    question: Can I remove a deleted chat object from teamwork?
  - id: teamwork.deletedChats.deletedChat.undoDelete
    intent: Restore a deleted chat
    question: Can I bring back a deleted Teams chat?
  - id: teamwork.deletedChats.GetCount-fc09
    intent: Count deleted chats
    question: How many Teams chats have been deleted?
  phrasing_ops: 7
  slug: microsoft-teams-teamwork-deletedchat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.deletedTeam API from Microsoft Teams — 68 operation(s) for teamwork.deletedteam.
  name: Microsoft Teams Teamwork.deleted Team API
  phrasing_intents:
  - id: teamwork.ListDeletedTeams
    intent: List deleted Teams
    question: Which Teams were deleted from our tenant?
  - id: teamwork.CreateDeletedTeams
    intent: Create a deleted Team entry
    question: Can I create a deleted Team object for a team that was removed?
  - id: teamwork.GetDeletedTeams
    intent: Get a deleted Team
    question: What channels were created in a deleted Team?
  - id: teamwork.UpdateDeletedTeams
    intent: Update a deleted Team entry
    question: Can I rename a deleted Team entry?
  - id: teamwork.DeleteDeletedTeams
    intent: Delete a deleted Team entry
    question: Can I remove a deleted Team entry from the list?
  - id: teamwork.deletedTeams.ListChannels
    intent: List channels in a deleted Team
    question: Which channels were created in a deleted Team?
  - id: teamwork.deletedTeams.CreateChannels
    intent: Create a channel in a deleted Team
    question: Can I create a new channel inside a deleted Team?
  - id: teamwork.deletedTeams.GetChannels
    intent: Get a channel in a deleted Team
    question: What are the details of one channel in a deleted Team?
  phrasing_ops: 104
  slug: microsoft-teams-teamwork-deletedteam-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.teamsAppSettings API from Microsoft Teams — 1 operation(s) for teamwork.teamsappsettings.
  name: Microsoft Teams Teamwork.teams App Settings API
  phrasing_intents:
  - id: teamwork.GetTeamsAppSettings
    intent: Get tenant-wide Teams app settings
    question: What Teams app settings are configured for my tenant?
  - id: teamwork.UpdateTeamsAppSettings
    intent: Update tenant-wide Teams app settings
    question: How do I allow users to request access to unavailable Teams apps?
  - id: teamwork.DeleteTeamsAppSettings
    intent: Reset tenant-wide Teams app settings
    question: How do I reset the tenant-wide Teams app settings to defaults?
  phrasing_ops: 3
  slug: microsoft-teams-teamwork-teamsappsettings-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.teamwork.Actions API from Microsoft Teams — 1 operation(s) for teamwork.teamwork.actions.
  name: Microsoft Teams Teamwork.teamwork.Actions API
  phrasing_intents:
  - id: teamwork.sendActivityNotificationToRecipients
    intent: Send a bulk activity feed notification
    question: How do I send the same Teams activity feed notification to several users at once?
  phrasing_ops: 1
  slug: microsoft-teams-teamwork-teamwork-actions-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.teamwork API from Microsoft Teams — 1 operation(s) for teamwork.teamwork.
  name: Microsoft Teams Teamwork.teamwork API
  phrasing_intents:
  - id: teamwork.teamwork.GetTeamwork
    intent: Get the organization's Teams settings
    question: Is Microsoft Teams enabled for our organization?
  - id: teamwork.teamwork.UpdateTeamwork
    intent: Update the organization's Teams settings
    question: How do I turn Teams on for the whole organization?
  phrasing_ops: 2
  slug: microsoft-teams-teamwork-teamwork-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The teamwork.workforceIntegration API from Microsoft Teams — 3 operation(s) for teamwork.workforceintegration.
  name: Microsoft Teams Teamwork.workforce Integration API
  phrasing_intents:
  - id: teamwork.ListWorkforceIntegrations
    intent: List workforce integrations
    question: Which workforce integrations are registered with Shifts?
  - id: teamwork.CreateWorkforceIntegrations
    intent: Register a workforce integration
    question: How do I register a third-party app as a Shifts workforce integration?
  - id: teamwork.GetWorkforceIntegrations
    intent: Get a workforce integration
    question: What URL and entities does a specific workforce integration use?
  - id: teamwork.UpdateWorkforceIntegrations
    intent: Update a workforce integration
    question: Can I deactivate a workforce integration without deleting it?
  - id: teamwork.DeleteWorkforceIntegrations
    intent: Delete a workforce integration
    question: How do I unregister a workforce integration from Shifts?
  - id: teamwork.workforceIntegrations.GetCount-5b5b
    intent: Count workforce integrations
    question: How many workforce integrations are registered?
  phrasing_ops: 6
  slug: microsoft-teams-teamwork-workforceintegration-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.chat API from Microsoft Teams — 82 operation(s) for users.chat.
  name: Microsoft Teams Users.chat API
  phrasing_intents:
  - id: users.ListChats
    intent: List a user's chats
    question: Which chats is a given user part of?
  - id: users.CreateChats
    intent: Create a chat
    question: How do I start a new chat with a colleague?
  - id: users.GetChats
    intent: Get a chat
    question: What are the details of one chat a user is in?
  - id: users.UpdateChats
    intent: Update a chat
    question: How do I rename a chat or change its topic?
  - id: users.DeleteChats
    intent: Delete a chat
    question: How do I delete a chat a user is in?
  - id: users.chats.ListInstalledApps
    intent: List apps installed in a chat
    question: Which apps are installed in a chat?
  - id: users.chats.CreateInstalledApps
    intent: Install an app in a chat
    question: How do I install a Teams app in a chat?
  - id: users.chats.GetInstalledApps
    intent: Get an app installed in a chat
    question: What are the details of one app installed in a chat?
  phrasing_ops: 134
  slug: microsoft-teams-users-chat-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.team API from Microsoft Teams — 4 operation(s) for users.team.
  name: Microsoft Teams Users.team API
  phrasing_intents:
  - id: users.joinedTeams.channels.tabs.GetTeamsApp
    intent: Get the app behind a channel tab
    question: Which Teams app is linked to a tab in a joined team's channel?
  - id: users.joinedTeams.installedApps.GetTeamsApp
    intent: Get the app installed on a team
    question: Which app is installed on a team I belong to?
  - id: users.joinedTeams.installedApps.GetTeamsAppDefinition
    intent: Get the app definition of an installed app
    question: What version details does an installed app on a joined team have?
  - id: users.joinedTeams.primaryChannel.tabs.GetTeamsApp
    intent: Get the app linked to a channel tab
    question: Which app is a tab in a team channel linked to?
  phrasing_ops: 4
  slug: microsoft-teams-users-team-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The users.userTeamwork API from Microsoft Teams — 15 operation(s) for users.userteamwork.
  name: Microsoft Teams Users.user Teamwork API
  phrasing_intents:
  - id: users.GetTeamwork
    intent: Get a user's Teams region and locale
    question: Which Microsoft Teams region and locale has a user chosen?
  - id: users.UpdateTeamwork
    intent: Set a user's Teams region and locale
    question: How do I change the region a user sees in Teams?
  - id: users.DeleteTeamwork
    intent: Clear a user's Teams region and locale settings
    question: Can I reset a user's Teams region and locale back to default?
  - id: users.teamwork.ListAssociatedTeams
    intent: List teams a user is associated with
    question: Which Teams is a user associated with?
  - id: users.teamwork.CreateAssociatedTeams
    intent: Associate a team with a user
    question: How do I associate a new team with a user?
  - id: users.teamwork.GetAssociatedTeams
    intent: Get one associated team of a user
    question: What are the details of one team a user is associated with?
  - id: users.teamwork.UpdateAssociatedTeams
    intent: Update a user's associated team
    question: Can I edit the details of a team a user is associated with?
  - id: users.teamwork.DeleteAssociatedTeams
    intent: Remove a team from a user's associations
    question: How do I disassociate a team from a user?
  phrasing_ops: 23
  slug: microsoft-teams-users-userteamwork-api
arazzos:
- description: Add a member to a team and post a welcome message to a chosen channel.
  name: Microsoft Teams Add Member and Welcome
  slug: microsoft-teams-add-member-and-welcome-workflow
- description: Confirm a team is active and then archive it, making it read-only.
  name: Microsoft Teams Archive Team
  slug: microsoft-teams-archive-team-workflow
- description: Resolve a team and enumerate its channels for an inventory snapshot.
  name: Microsoft Teams Audit Team Channels
  slug: microsoft-teams-audit-team-channels-workflow
- description: Pick one of the current user's joined teams, find a channel, and post to it.
  name: Microsoft Teams Broadcast to Joined Team Channel
  slug: microsoft-teams-broadcast-to-joined-team-channel-workflow
- description: Create a new Microsoft Teams team and capture the provisioning operation location.
  name: Microsoft Teams Create Team
  slug: microsoft-teams-create-team-workflow
- description: List a team's channels and enumerate the tabs in a chosen channel.
  name: Microsoft Teams Discover Channel Tabs
  slug: microsoft-teams-discover-channel-tabs-workflow
- description: Snapshot a team's members, channels, and installed apps in one pass.
  name: Microsoft Teams Inventory Team Collaboration
  slug: microsoft-teams-inventory-team-collaboration-workflow
- description: Find a member by user id in a team and remove their membership.
  name: Microsoft Teams Offboard Team Member
  slug: microsoft-teams-offboard-team-member-workflow
- description: Add a user to a team and then promote them to owner.
  name: Microsoft Teams Onboard Team Member
  slug: microsoft-teams-onboard-team-member-workflow
- description: Find a channel by name in a team and post an announcement message to it.
  name: Microsoft Teams Post Channel Announcement
  slug: microsoft-teams-post-channel-announcement-workflow
- description: List a team's members and promote an existing membership to owner.
  name: Microsoft Teams Promote Team Member
  slug: microsoft-teams-promote-team-member-workflow
- description: Confirm a team, create a channel in it, and post an opening message.
  name: Microsoft Teams Provision Channel
  slug: microsoft-teams-provision-channel-workflow
- description: Read a team and update its display name and description.
  name: Microsoft Teams Rename Team
  slug: microsoft-teams-rename-team-workflow
- description: List a team's channels and read the recent messages in a chosen channel.
  name: Microsoft Teams Review Channel Conversation
  slug: microsoft-teams-review-channel-conversation-workflow
artifact_total: 205
asyncapis:
- description: 'AsyncAPI 2.6 description of the asynchronous event surface for Microsoft Teams. Two distinct delivery channels are modeled: 1. Microsoft Graph change notifications - HTTPS webhook deliveries that Micr'
  name: Microsoft Teams Event Surface
  slug: microsoft-teams-asyncapi
collections:
- collection_type: postman
  name: Microsoft Graph Teams API
  slug: postman-microsoft-teams-graph-api
- collection_type: open
  name: Microsoft Graph Teams Apps API
  slug: open-microsoft-teams-apps-api
- collection_type: open
  name: Microsoft Graph Teams Apps Calls API
  slug: open-microsoft-teams-calls-api
- collection_type: open
  name: Microsoft Graph Teams Apps Channels API
  slug: open-microsoft-teams-channels-api
- collection_type: open
  name: Microsoft Graph Teams Apps Members API
  slug: open-microsoft-teams-members-api
- collection_type: open
  name: Microsoft Graph Teams Apps Messages API
  slug: open-microsoft-teams-messages-api
- collection_type: open
  name: Microsoft Graph Teams Apps Online Meetings API
  slug: open-microsoft-teams-online-meetings-api
- collection_type: open
  name: Microsoft Graph Teams Apps Tabs API
  slug: open-microsoft-teams-tabs-api
- collection_type: open
  name: Microsoft Graph Apps Teams API
  slug: open-microsoft-teams-teams-api
common:
- group: other
  href: https://artifacts.apis.io/microsoft-teams/capabilities/microsoft-teams-capability-edges.yml
  title: Microsoft Teams Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-teams-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/rules/microsoft-teams-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-teams-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/rules/microsoft-teams-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-teams-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/rules/microsoft-teams-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-teams-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/rules/microsoft-teams-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-teams-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/json-ld/microsoft-teams-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-teams-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-teams/vocabulary/microsoft-teams-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-teams-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support#deprecation
- group: build
  href: https://artifacts.apis.io/microsoft-teams/mcp/microsoft-teams-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-teams-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-teams/mcp/microsoft-teams-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/microsoft-teams-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-teams/hosts/microsoft-teams-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-teams-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-teams/integrations/microsoft-teams-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-teams-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-teams/vendors/microsoft-teams-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-teams-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: commercial
  href: https://artifacts.apis.io/microsoft-teams/plans/microsoft-teams-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-teams-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-teams/rate-limits/microsoft-teams-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-teams-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-teams/finops/microsoft-teams-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-teams-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: agent
  href: https://artifacts.apis.io/microsoft-teams/mcp/microsoft-teams-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/microsoft-teams-mcp.yml
- group: other
  href: https://artifacts.apis.io/microsoft-teams/overlays/microsoft-teams-graph-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/microsoft-teams-graph-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/microsoft-teams/agentic-access/microsoft-teams-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-teams-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-teams/security/microsoft-teams-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-teams-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-teams/security/microsoft-teams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-teams-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-teams/authentication/microsoft-teams-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-teams-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-teams/scopes/microsoft-teams-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-teams-scopes.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-teams/security/microsoft-teams-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-teams-trust-center.yml
- group: build
  href: https://artifacts.apis.io/microsoft-teams/packages/microsoft-teams-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-teams-packages.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-teams/well-known/microsoft-teams-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-teams-well-known.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-teams/llms/microsoft-teams-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-teams-llms.txt
- group: design
  href: https://artifacts.apis.io/microsoft-teams/conformance/microsoft-teams-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-teams-conformance.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/lifecycle/microsoft-teams-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-teams-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/conventions/microsoft-teams-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-teams-conventions.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/data-model/microsoft-teams-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-teams-data-model.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-teams/changelog/microsoft-teams-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/microsoft-teams-changelog.yml
- group: build
  href: https://artifacts.apis.io/microsoft-teams/cli/microsoft-teams-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-teams-cli.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/components/microsoft-teams-components.yml
  title: ''
  type: Components
  url: components/microsoft-teams-components.yml
- group: start
  href: https://artifacts.apis.io/microsoft-teams/sandbox/microsoft-teams-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-teams-sandbox.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft-teams/overview
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-add-member-and-welcome-workflow.yml
  title: Microsoft Teams Add Member and Welcome
  type: Arazzo
  url: arazzo/microsoft-teams-add-member-and-welcome-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-archive-team-workflow.yml
  title: Microsoft Teams Archive Team
  type: Arazzo
  url: arazzo/microsoft-teams-archive-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-audit-team-channels-workflow.yml
  title: Microsoft Teams Audit Team Channels
  type: Arazzo
  url: arazzo/microsoft-teams-audit-team-channels-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-broadcast-to-joined-team-channel-workflow.yml
  title: Microsoft Teams Broadcast to Joined Team Channel
  type: Arazzo
  url: arazzo/microsoft-teams-broadcast-to-joined-team-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-create-team-workflow.yml
  title: Microsoft Teams Create Team
  type: Arazzo
  url: arazzo/microsoft-teams-create-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-discover-channel-tabs-workflow.yml
  title: Microsoft Teams Discover Channel Tabs
  type: Arazzo
  url: arazzo/microsoft-teams-discover-channel-tabs-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-inventory-team-collaboration-workflow.yml
  title: Microsoft Teams Inventory Team Collaboration
  type: Arazzo
  url: arazzo/microsoft-teams-inventory-team-collaboration-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-offboard-team-member-workflow.yml
  title: Microsoft Teams Offboard Team Member
  type: Arazzo
  url: arazzo/microsoft-teams-offboard-team-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-onboard-team-member-workflow.yml
  title: Microsoft Teams Onboard Team Member
  type: Arazzo
  url: arazzo/microsoft-teams-onboard-team-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-post-channel-announcement-workflow.yml
  title: Microsoft Teams Post Channel Announcement
  type: Arazzo
  url: arazzo/microsoft-teams-post-channel-announcement-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-promote-team-member-workflow.yml
  title: Microsoft Teams Promote Team Member
  type: Arazzo
  url: arazzo/microsoft-teams-promote-team-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-provision-channel-workflow.yml
  title: Microsoft Teams Provision Channel
  type: Arazzo
  url: arazzo/microsoft-teams-provision-channel-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-rename-team-workflow.yml
  title: Microsoft Teams Rename Team
  type: Arazzo
  url: arazzo/microsoft-teams-rename-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/arazzo/microsoft-teams-review-channel-conversation-workflow.yml
  title: Microsoft Teams Review Channel Conversation
  type: Arazzo
  url: arazzo/microsoft-teams-review-channel-conversation-workflow.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/en-us/microsoft-teams
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/microsoftteams/platform/get-started/get-started-overview
- group: build
  title: Teams Toolkit
  type: SDKs
  url: https://learn.microsoft.com/en-us/microsoftteams/platform/toolkit/teams-toolkit-fundamentals
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/t5/microsoft-teams-blog/bg-p/MicrosoftTeamsBlog
- group: operate
  title: ''
  type: Support
  url: https://learn.microsoft.com/en-us/answers/products/office-teams
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OfficeDev/Microsoft-Teams-Samples
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teams.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: design
  href: https://artifacts.apis.io/microsoft-teams/rules/microsoft-teams-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/microsoft-teams-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-teams/vocabulary/microsoft-teams-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-teams-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-teams/terms/microsoft-teams-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-teams-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-teams/privacy/microsoft-teams-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-teams-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-teams/deprecation/microsoft-teams-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-teams-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-teams/eligibility/microsoft-teams-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-teams-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-teams/ai-preferences/microsoft-teams-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-teams-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-teams/data-license/microsoft-teams-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-teams-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/teams-sdk
created: '2024'
description: Microsoft Teams is a collaboration platform that combines workplace chat, meetings, file storage, and application integration. It provides APIs for building custom integrations, managing teams and channels, sending messages, scheduling meetings, and initiating calls through Microsoft Graph.
examples:
- key_count: 6
  name: Microsoft Teams Addteammember Example
  slug: microsoft-teams-addteammember-example
- key_count: 6
  name: Microsoft Teams Createcall Example
  slug: microsoft-teams-createcall-example
- key_count: 6
  name: Microsoft Teams Createchannel Example
  slug: microsoft-teams-createchannel-example
- key_count: 6
  name: Microsoft Teams Createonlinemeeting Example
  slug: microsoft-teams-createonlinemeeting-example
- key_count: 6
  name: Microsoft Teams Createteam Example
  slug: microsoft-teams-createteam-example
- key_count: 6
  name: Microsoft Teams Getteam Example
  slug: microsoft-teams-getteam-example
- key_count: 6
  name: Microsoft Teams Listchannelmessages Example
  slug: microsoft-teams-listchannelmessages-example
- key_count: 6
  name: Microsoft Teams Listchannels Example
  slug: microsoft-teams-listchannels-example
- key_count: 6
  name: Microsoft Teams Listchanneltabs Example
  slug: microsoft-teams-listchanneltabs-example
- key_count: 6
  name: Microsoft Teams Listjoinedteams Example
  slug: microsoft-teams-listjoinedteams-example
- key_count: 6
  name: Microsoft Teams Listteammembers Example
  slug: microsoft-teams-listteammembers-example
- key_count: 6
  name: Microsoft Teams Sendchannelmessage Example
  slug: microsoft-teams-sendchannelmessage-example
- key_count: 6
  name: Microsoft Teams Updateteam Example
  slug: microsoft-teams-updateteam-example
- key_count: 6
  name: Microsoft Teams Updateteammember Example
  slug: microsoft-teams-updateteammember-example
- key_count: 6
  name: Teams Graph Api Call Example
  slug: teams-graph-api-call-example
- key_count: 6
  name: Teams Graph Api Channel Example
  slug: teams-graph-api-channel-example
- key_count: 8
  name: Teams Graph Api Chat Message Example
  slug: teams-graph-api-chat-message-example
- key_count: 5
  name: Teams Graph Api Conversation Member Example
  slug: teams-graph-api-conversation-member-example
- key_count: 5
  name: Teams Graph Api Online Meeting Example
  slug: teams-graph-api-online-meeting-example
- key_count: 7
  name: Teams Graph Api Team Example
  slug: teams-graph-api-team-example
features:
- 'Microsoft Teams: hundreds of services across Collaboration'
- 'Detailed pricing: see https://www.microsoft.com/en-us/microsoft-teams/compare-microsoft-teams-options'
- 'Service: Microsoft Graph - Teams API'
- 'Service: Bot Framework'
- 'Service: Adaptive Cards'
- 'Service: Teams Toolkit'
- 'Service: Teams Meeting API'
- 'Service: Teams Webhook API'
- 'Service: Teams Communication Services'
- 'Service: PSTN Calling'
- 'Service: Teams Phone'
finops:
- has_sources: true
  method: generated
  name: Microsoft Teams Finops
  primary_unit: ''
  service_category: Collaboration
  slug: microsoft-teams-finops
  template: false
image: https://learn.microsoft.com/en-us/graph/images/teams-logo.png
integrations:
- description: Automate Teams workflows with Power Automate connectors.
  name: Microsoft Power Automate
- description: Teams channels with SharePoint document libraries.
  name: SharePoint
- description: Share and collaborate on files in Teams via OneDrive.
  name: OneDrive
- description: Build and deploy bots using Azure Bot Service.
  name: Azure Bot Service
- description: Rich interactive cards for messaging and notifications.
  name: Adaptive Cards
json_schemas:
- name: AppInstallationCollection
  property_count: 1
  slug: microsoft-teams-app-installation-collection
- name: AppInstallationCollection
  property_count: 1
  slug: microsoft-teams-appinstallationcollection
- name: Base collection pagination and count responses
  property_count: 2
  slug: microsoft-teams-base-collection-pagination-count-response
- name: Base delta function response
  property_count: 2
  slug: microsoft-teams-base-delta-function-response
- name: Call
  property_count: 6
  slug: microsoft-teams-call
- name: Channel
  property_count: 6
  slug: microsoft-teams-channel
- name: ChannelCollection
  property_count: 1
  slug: microsoft-teams-channelcollection
- name: ChatMessage
  property_count: 8
  slug: microsoft-teams-chatmessage
- name: ChatMessageCollection
  property_count: 1
  slug: microsoft-teams-chatmessagecollection
- name: ConversationMember
  property_count: 5
  slug: microsoft-teams-conversationmember
- name: ErrorResponse
  property_count: 1
  slug: microsoft-teams-errorresponse
- name: MemberCollection
  property_count: 1
  slug: microsoft-teams-membercollection
- name: actionResultPart
  property_count: 2
  slug: microsoft-teams-microsoft-graph-action-result-part
- name: microsoft.graph.channel
  property_count: 22
  slug: microsoft-teams-microsoft-graph-channel
- name: microsoft.graph.chatMessageHostedContent
  property_count: 4
  slug: microsoft-teams-microsoft-graph-chat-message-hosted-content
- name: microsoft.graph.chatMessageInfo
  property_count: 8
  slug: microsoft-teams-microsoft-graph-chat-message-info
- name: microsoft.graph.chatMessage
  property_count: 26
  slug: microsoft-teams-microsoft-graph-chat-message
- name: microsoft.graph.chat
  property_count: 21
  slug: microsoft-teams-microsoft-graph-chat
- name: clonableTeamParts
  property_count: 0
  slug: microsoft-teams-microsoft-graph-clonable-team-parts
- name: microsoft.graph.conversationMember
  property_count: 5
  slug: microsoft-teams-microsoft-graph-conversation-member
- name: microsoft.graph.deletedChat
  property_count: 2
  slug: microsoft-teams-microsoft-graph-deleted-chat
- name: microsoft.graph.driveItem
  property_count: 46
  slug: microsoft-teams-microsoft-graph-drive-item
- name: microsoft.graph.group
  property_count: 82
  slug: microsoft-teams-microsoft-graph-group
- name: itemBody
  property_count: 3
  slug: microsoft-teams-microsoft-graph-item-body
- name: keyValuePair
  property_count: 3
  slug: microsoft-teams-microsoft-graph-key-value-pair
- name: mailboxSettings
  property_count: 10
  slug: microsoft-teams-microsoft-graph-mailbox-settings
- name: microsoft.graph.offerShiftRequest
  property_count: 18
  slug: microsoft-teams-microsoft-graph-offer-shift-request
- name: microsoft.graph.pinnedChatMessageInfo
  property_count: 3
  slug: microsoft-teams-microsoft-graph-pinned-chat-message-info
- name: microsoft.graph.profilePhoto
  property_count: 4
  slug: microsoft-teams-microsoft-graph-profile-photo
- name: microsoft.graph.resourceSpecificPermissionGrant
  property_count: 8
  slug: microsoft-teams-microsoft-graph-resource-specific-permission-grant
- name: microsoft.graph.schedule
  property_count: 26
  slug: microsoft-teams-microsoft-graph-schedule
- name: microsoft.graph.shift
  property_count: 11
  slug: microsoft-teams-microsoft-graph-shift
- name: microsoft.graph.targetedChatMessage
  property_count: 27
  slug: microsoft-teams-microsoft-graph-targeted-chat-message
- name: microsoft.graph.team
  property_count: 31
  slug: microsoft-teams-microsoft-graph-team
- name: teamVisibilityType
  property_count: 0
  slug: microsoft-teams-microsoft-graph-team-visibility-type
- name: microsoft.graph.teamsAdministration.numberAssignment
  property_count: 19
  slug: microsoft-teams-microsoft-graph-teams-administration-number-assignment
- name: microsoft.graph.teamsAdministration.teamsAdminRoot
  property_count: 5
  slug: microsoft-teams-microsoft-graph-teams-administration-teams-admin-root
- name: microsoft.graph.teamsAdministration.teamsUserConfiguration
  property_count: 12
  slug: microsoft-teams-microsoft-graph-teams-administration-teams-user-configuration
- name: microsoft.graph.teamsAdministration.telephoneNumberManagementRoot
  property_count: 4
  slug: microsoft-teams-microsoft-graph-teams-administration-telephone-number-management-root
- name: microsoft.graph.teamsAppDefinition
  property_count: 12
  slug: microsoft-teams-microsoft-graph-teams-app-definition
- name: microsoft.graph.teamsAppInstallation
  property_count: 5
  slug: microsoft-teams-microsoft-graph-teams-app-installation
- name: teamsAppPermissionSet
  property_count: 2
  slug: microsoft-teams-microsoft-graph-teams-app-permission-set
- name: microsoft.graph.teamsApp
  property_count: 6
  slug: microsoft-teams-microsoft-graph-teams-app
- name: microsoft.graph.teamsAppSettings
  property_count: 4
  slug: microsoft-teams-microsoft-graph-teams-app-settings
- name: microsoft.graph.teamsAsyncOperation
  property_count: 10
  slug: microsoft-teams-microsoft-graph-teams-async-operation
- name: microsoft.graph.teamsTab
  property_count: 6
  slug: microsoft-teams-microsoft-graph-teams-tab
- name: microsoft.graph.teamsTemplate
  property_count: 2
  slug: microsoft-teams-microsoft-graph-teams-template
- name: teamworkActivityTopic
  property_count: 4
  slug: microsoft-teams-microsoft-graph-teamwork-activity-topic
- name: microsoft.graph.teamworkBot
  property_count: 2
  slug: microsoft-teams-microsoft-graph-teamwork-bot
- name: teamworkNotificationRecipient
  property_count: 1
  slug: microsoft-teams-microsoft-graph-teamwork-notification-recipient
- name: microsoft.graph.teamwork
  property_count: 8
  slug: microsoft-teams-microsoft-graph-teamwork
- name: microsoft.graph.teamworkTagMember
  property_count: 5
  slug: microsoft-teams-microsoft-graph-teamwork-tag-member
- name: microsoft.graph.teamworkTag
  property_count: 8
  slug: microsoft-teams-microsoft-graph-teamwork-tag
- name: microsoft.graph.teamworkUserIdentity
  property_count: 4
  slug: microsoft-teams-microsoft-graph-teamwork-user-identity
- name: microsoft.graph.timeCard
  property_count: 14
  slug: microsoft-teams-microsoft-graph-time-card
- name: microsoft.graph.timeOffReason
  property_count: 10
  slug: microsoft-teams-microsoft-graph-time-off-reason
- name: microsoft.graph.timeOff
  property_count: 10
  slug: microsoft-teams-microsoft-graph-time-off
- name: microsoft.graph.user
  property_count: 139
  slug: microsoft-teams-microsoft-graph-user
- name: microsoft.graph.userTeamwork
  property_count: 6
  slug: microsoft-teams-microsoft-graph-user-teamwork
- name: microsoft.graph.workforceIntegration
  property_count: 13
  slug: microsoft-teams-microsoft-graph-workforce-integration
- name: OnlineMeeting
  property_count: 6
  slug: microsoft-teams-onlinemeeting
- name: TabCollection
  property_count: 1
  slug: microsoft-teams-tab-collection
- name: TabCollection
  property_count: 1
  slug: microsoft-teams-tabcollection
- name: Team
  property_count: 7
  slug: microsoft-teams-team
- name: TeamCollection
  property_count: 1
  slug: microsoft-teams-teamcollection
- name: TeamsAppInstallation
  property_count: 2
  slug: microsoft-teams-teamsappinstallation
- name: TeamsTab
  property_count: 4
  slug: microsoft-teams-teamstab
- name: Call
  property_count: 6
  slug: teams-graph-api-call
- name: Channel
  property_count: 6
  slug: teams-graph-api-channel
- name: ChatMessage
  property_count: 8
  slug: teams-graph-api-chat-message
- name: ConversationMember
  property_count: 5
  slug: teams-graph-api-conversation-member
- name: OnlineMeeting
  property_count: 5
  slug: teams-graph-api-online-meeting
- name: Team
  property_count: 7
  slug: teams-graph-api-team
json_structures:
- name: Microsoft Teams Structure
  property_count: 0
  slug: microsoft-teams-structure
- name: Teams Graph Api Call Structure
  property_count: 6
  slug: teams-graph-api-call-structure
- name: Teams Graph Api Channel Structure
  property_count: 6
  slug: teams-graph-api-channel-structure
- name: Teams Graph Api Chat Message Structure
  property_count: 8
  slug: teams-graph-api-chat-message-structure
- name: Teams Graph Api Conversation Member Structure
  property_count: 5
  slug: teams-graph-api-conversation-member-structure
- name: Teams Graph Api Online Meeting Structure
  property_count: 5
  slug: teams-graph-api-online-meeting-structure
- name: Teams Graph Api Team Structure
  property_count: 7
  slug: teams-graph-api-team-structure
jsonld:
- class_count: 14
  name: Microsoft Teams Context
  property_count: 28
  slug: microsoft-teams-context
- class_count: 9
  name: Microsoft Teams Graph Api Context
  property_count: 22
  slug: microsoft-teams-graph-api-context
layout: provider
mcp_servers:
- description: Microsoft documents a hosted Teams MCP server (Server ID mcp_TeamsServer) in the Microsoft Agent 365 MCP server reference, tenant-scoped and requiring scope McpServers.Teams.All. The page marks the Ag
  name: mcp_TeamsServer
  slug: mcp-teamsserver
modified: '2026-09-16'
name: Microsoft Teams
nav: Providers
network: true
overview: 'Microsoft Teams publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Bot Framework API, Admin.teams Admin Root API, App Catalogs.teams App API, and 41 more. Tagged areas include Microsoft Teams, Chat, Collaboration, Communications, and Microsoft 365.


  The Microsoft Teams catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 4 Spectral governance rulesets.


  Microsoft Teams'' developer surface includes documentation, authentication, changelog, CLI, sandbox, getting-started guide, engineering blog, and 67 more developer resources.'
plans:
- name: Microsoft Teams Plans Pricing
  plan_count: 3
  slug: microsoft-teams-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 2
  name: Microsoft Teams Rate Limits
  slug: microsoft-teams-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Microsoft Teams — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 5
  slug: microsoft-teams-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Microsoft Teams — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: microsoft-teams-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Microsoft Teams API Rules
  rule_count: 44
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 6
  slug: microsoft-teams-rules
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Microsoft Teams API Rules
  rule_count: 28
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 11
  slug: microsoft-teams-spectral-rules
scopes:
- name: Microsoft Teams Scopes
  scope_count: 10
  slug: microsoft-teams-scopes
  summary_line: 10 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.43
  coverage:
    artifact_dirs: 52
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 70.2
    developer_ergonomics: 89.5
    discoverability: 70.0
    operational_transparency: 52.4
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft-teams/microsoft-teams-2026-08-07T172844.png
security:
- kind: authentication
  name: Microsoft Teams Authentication
  slug: microsoft-teams-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Microsoft Teams Domain Security
  slug: microsoft-teams-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Teams Vulnerability Disclosure
  slug: microsoft-teams-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Teams Trust Center
  slug: microsoft-teams-trust-center
  summary_line: GDPR
slug: microsoft-teams
tags:
- Microsoft Teams
- Chat
- Collaboration
- Communications
- Microsoft 365
- Productivity
- Video Conferencing
use_cases:
- description: Automate creation and configuration of teams for projects.
  name: Team Provisioning
- description: Send automated notifications and updates to channels.
  name: Messaging Automation
- description: Programmatically create and manage online meetings.
  name: Meeting Scheduling
- description: Build conversational bots for customer support in Teams.
  name: Customer Service Bots
- description: Manage shifts and schedules for frontline workers.
  name: Workforce Management
website: https://www.microsoft.com/
---
