---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: quarter
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2047
  human_in_the_loop: 4
  name: Microsoft 365 Agentic Access
  operation_count: 4150
  slug: microsoft-365-agentic-access
  summary_line: 4150 operations · 2047 acting · 4 human-in-the-loop
api_count: 7
apis:
- description: Unified REST API providing a single endpoint to access data and intelligence across Microsoft 365, Microsoft Entra ID, Windows, and Enterprise Mobility + Security. Supports OAuth 2.0 authentication an
  name: Microsoft Graph API
  slug: graph-api
- description: Beta endpoint of the Microsoft Graph API offering preview features and resources before they are promoted to v1.0, including additional insights, reporting, and management capabilities.
  name: Microsoft Graph Beta API
  slug: graph-beta-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Calendar workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Calendar API
  phrasing_intents:
  - id: getMeEvents
    intent: List my calendar events
    question: What appointments are on my calendar today?
  phrasing_ops: 1
  slug: microsoft-365-calendar-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Files workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Files API
  phrasing_intents:
  - id: getMeDriveRootChildren
    intent: List items in my OneDrive root
    question: What files and folders are in my OneDrive root?
  phrasing_ops: 1
  slug: microsoft-365-files-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Groups workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Groups API
  phrasing_intents:
  - id: getGroups
    intent: List Microsoft 365 groups
    question: Which Microsoft 365 groups exist in my tenant?
  - id: postGroups
    intent: Create a Microsoft 365 group
    question: How do I create a new Microsoft 365 group?
  - id: getGroupsById
    intent: Get a Microsoft 365 group
    question: What are the details of one Microsoft 365 group?
  - id: getGroupsByIdMembers
    intent: List members of a Microsoft 365 group
    question: Who are the members of a Microsoft 365 group?
  phrasing_ops: 4
  slug: microsoft-365-groups-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Mail workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Mail API
  phrasing_intents:
  - id: getMeMessages
    intent: List my signed-in user's messages
    question: How do I see all the emails in my inbox?
  phrasing_ops: 1
  slug: microsoft-365-mail-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Me API from Microsoft 365 — 3 operation(s) for me.
  name: Microsoft 365 Me API
  phrasing_intents:
  - id: getMe
    intent: Get the signed-in user's profile
    question: What profile information is available for the user I'm authenticated as?
  - id: getMeManager
    intent: Get the signed-in user's manager
    question: Who is my manager according to the directory?
  - id: getMeMemberOf
    intent: List groups and roles the signed-in user belongs to
    question: Which groups and directory roles is the signed-in user a member of?
  phrasing_ops: 3
  slug: microsoft-365-me-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Teams workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Teams API
  phrasing_intents:
  - id: getTeamsByTeamIdChannels
    intent: List the channels of a team
    question: What channels exist in a Teams team?
  - id: getTeamsByTeamIdChannelsByChannelIdMessages
    intent: List messages in a channel
    question: What messages have been posted in a channel?
  - id: postTeamsByTeamIdChannelsByChannelIdMessages
    intent: Send a message to a channel
    question: How do I post a message to a Teams channel?
  phrasing_ops: 3
  slug: microsoft-365-teams-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Microsoft Graph v1.0 Users workload, from the first-party OpenAPI module Microsoft publishes in microsoftgraph/msgraph-sdk-powershell (servers https://graph.microsoft.com/v1.0).
  name: Microsoft 365 Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the organization
    question: Who are the users in my Microsoft 365 tenant?
  - id: postUsers
    intent: Create a user account
    question: How do I add a new user to my tenant?
  - id: getUsersById
    intent: Get a user by id or user principal name
    question: How do I look up a user by their user principal name?
  - id: patchUsersById
    intent: Update a user
    question: How do I change a user's job title or email?
  - id: deleteUsersById
    intent: Delete a user
    question: How do I remove a user from the tenant?
  phrasing_ops: 5
  slug: microsoft-365-users-api
- description: 'Remote Model Context Protocol server (public preview) that lets AI agents query Microsoft Entra tenant data with natural language, translated into read-only Microsoft Graph calls; OAuth via Microsoft '
  name: Microsoft MCP Server for Enterprise
  slug: mcp-server-enterprise
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The appCatalogs.teamsApp API from Microsoft 365 — 7 operation(s) for appcatalogs.teamsapp.
  name: Microsoft 365 App Catalogs.teams App API
  phrasing_intents:
  - id: appCatalog_ListTeamsApp
    intent: List apps in the Teams app catalog
    question: Which apps are available in our organization's Teams app catalog?
  - id: appCatalog_CreateTeamsApp
    intent: Publish an app to the app catalog
    question: How do I publish a custom Teams app to our organization's app catalog?
  - id: appCatalog_GetTeamsApp
    intent: Get an app from the app catalog
    question: What are the details of one app in our app catalog?
  - id: appCatalog_UpdateTeamsApp
    intent: Rename an app in the app catalog
    question: Can I rename an app already in our app catalog?
  - id: appCatalog_DeleteTeamsApp
    intent: Remove an app from the app catalog
    question: How do I remove a custom app from our organization's app catalog?
  - id: appCatalog.teamsApp_ListAppDefinition
    intent: List app versions in the catalog
    question: What versions of an app are published in our app catalog?
  - id: appCatalog.teamsApp_CreateAppDefinition
    intent: Add a version to a catalog app
    question: How do I publish a new version of an app to our app catalog?
  - id: appCatalog.teamsApp_GetAppDefinition
    intent: Get one app version from the catalog
    question: What are the details of a specific version of an app in our catalog?
  phrasing_ops: 15
  slug: microsoft-365-appcatalogs-teamsapp-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.chat.Actions API from Microsoft 365 — 8 operation(s) for chats.chat.actions.
  name: Microsoft 365 Chats.chat.Actions API
  phrasing_intents:
  - id: chat_completeMigration
    intent: Complete a chat migration
    question: How do I finish migrating external messages into a chat?
  - id: chat_hideGraphFPreUser
    intent: Hide a chat for a user
    question: How do I hide a chat from a user?
  - id: chat_markChatReadGraphFPreUser
    intent: Mark a chat as read for a user
    question: How do I mark a chat as read for a user?
  - id: chat_markChatUnreadGraphFPreUser
    intent: Mark a chat as unread for a user
    question: How do I mark a chat as unread for a user?
  - id: chat_removeAllAccessGraphFPreUser
    intent: Remove a user's access to a chat
    question: How do I revoke a user's access to a chat?
  - id: chat_sendActivityNotification
    intent: Send an activity notification in a chat
    question: How do I send a notification to the activity feed of a chat?
  - id: chat_startMigration
    intent: Start a chat migration
    question: How do I start importing external messages into a chat?
  - id: chat_unhideGraphFPreUser
    intent: Unhide a chat for a user
    question: How do I unhide a chat for a user?
  phrasing_ops: 8
  slug: microsoft-365-chats-chat-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.chat API from Microsoft 365 — 3 operation(s) for chats.chat.
  name: Microsoft 365 Chats.chat API
  phrasing_intents:
  - id: chat_ListChat
    intent: List the chats I'm in
    question: Which Teams chats am I a member of?
  - id: chat_CreateChat
    intent: Start a new chat
    question: How do I start a new chat with a few people?
  - id: chat_GetChat
    intent: Get a chat's details
    question: What members are in a particular chat?
  - id: chat_UpdateChat
    intent: Rename or change a chat
    question: Can I rename an existing chat?
  - id: chat_DeleteChat
    intent: Delete a chat
    question: How do I delete a Teams chat?
  - id: chat_GetCount
    intent: Count my chats
    question: How many chats do I have?
  phrasing_ops: 6
  slug: microsoft-365-chats-chat-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.chat.Functions API from Microsoft 365 — 2 operation(s) for chats.chat.functions.
  name: Microsoft 365 Chats.chat.Functions API
  phrasing_intents:
  - id: chat_getAllMessage
    intent: Get all chat messages a user participates in
    question: How do I pull every message from every chat I'm in, including one-on-ones and meeting chats?
  - id: chat_getAllRetainedMessage
    intent: Get all retained messages from chats
    question: Which chats contain messages that are retained for compliance or eDiscovery?
  phrasing_ops: 2
  slug: microsoft-365-chats-chat-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.chatMessage API from Microsoft 365 — 26 operation(s) for chats.chatmessage.
  name: Microsoft 365 Chats.chat Message API
  phrasing_intents:
  - id: chat_ListMessage
    intent: List messages in a chat
    question: What messages have been sent in a Teams chat?
  - id: chat_CreateMessage
    intent: Send a message to a chat
    question: How do I post a message in a Teams chat?
  - id: chat_GetMessage
    intent: Get one message from a chat
    question: How do I read a single message from a chat?
  - id: chat_UpdateMessage
    intent: Edit a message in a chat
    question: How do I edit a message I already sent in a chat?
  - id: chat_DeleteMessage
    intent: Delete a message from a chat
    question: How do I delete a message from a Teams chat?
  - id: chat.message_ListHostedContent
    intent: List hosted content in a chat message
    question: What files or images are attached to a chat message?
  - id: chat.message_CreateHostedContent
    intent: Upload hosted content to a chat message
    question: How do I attach a file to a message in a Teams chat?
  - id: chat.message_GetHostedContent
    intent: Get hosted content from a chat message
    question: How do I fetch one hosted content object inside a chat message?
  phrasing_ops: 42
  slug: microsoft-365-chats-chatmessage-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.chatMessageInfo API from Microsoft 365 — 1 operation(s) for chats.chatmessageinfo.
  name: Microsoft 365 Chats.chat Message Info API
  phrasing_intents:
  - id: chat_GetLastMessagePreview
    intent: Get the last message preview of a chat
    question: What was the last message sent in a Teams chat?
  - id: chat_UpdateLastMessagePreview
    intent: Update a chat's last message preview
    question: Can I change the preview shown for the last message in a chat?
  - id: chat_DeleteLastMessagePreview
    intent: Clear a chat's last message preview
    question: How do I clear the last message preview from a chat?
  phrasing_ops: 3
  slug: microsoft-365-chats-chatmessageinfo-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.conversationMember API from Microsoft 365 — 5 operation(s) for chats.conversationmember.
  name: Microsoft 365 Chats.conversation Member API
  phrasing_intents:
  - id: chat_ListMember
    intent: List members of a chat
    question: Who is in a Teams chat?
  - id: chat_CreateMember
    intent: Add a member to a chat
    question: How do I invite someone to a Teams chat?
  - id: chat_GetMember
    intent: Get a chat member
    question: What roles does a specific chat member have?
  - id: chat_UpdateMember
    intent: Update a chat member's roles or history
    question: Can I change a member's roles in a chat?
  - id: chat_DeleteMember
    intent: Remove a member from a chat
    question: How do I remove someone from a Teams chat?
  - id: chat.member_GetCount
    intent: Count members of a chat
    question: How many members does a chat have?
  - id: chat.member_add
    intent: Add several members to a chat at once
    question: Can I invite multiple people to a chat in one request?
  - id: chat.member_remove
    intent: Remove several members from a chat at once
    question: Can I kick multiple people out of a chat in one request?
  phrasing_ops: 8
  slug: microsoft-365-chats-conversationmember-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.pinnedChatMessageInfo API from Microsoft 365 — 4 operation(s) for chats.pinnedchatmessageinfo.
  name: Microsoft 365 Chats.pinned Chat Message Info API
  phrasing_intents:
  - id: chat_ListPinnedMessage
    intent: List pinned messages in a chat
    question: Which messages are pinned in a Teams chat?
  - id: chat_CreatePinnedMessage
    intent: Pin a message in a chat
    question: How do I pin a message to the top of a Teams chat?
  - id: chat_GetPinnedMessage
    intent: Get a pinned message in a chat
    question: What does a specific pinned message in a chat say?
  - id: chat_UpdatePinnedMessage
    intent: Update a pinned message in a chat
    question: Can I edit the text of a pinned message in a chat?
  - id: chat_DeletePinnedMessage
    intent: Unpin a message from a chat
    question: How do I unpin a message from a Teams chat?
  - id: chat.pinnedMessage_GetMessage
    intent: Get the message behind a pinned message
    question: What message is behind a pinned message in a chat?
  - id: chat.pinnedMessage_GetCount
    intent: Count pinned messages in a chat
    question: How many messages are pinned in a chat?
  phrasing_ops: 7
  slug: microsoft-365-chats-pinnedchatmessageinfo-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.resourceSpecificPermissionGrant API from Microsoft 365 — 3 operation(s) for chats.resourcespecificpermissiongrant.
  name: Microsoft 365 Chats.resource Specific Permission Grant API
  phrasing_intents:
  - id: chat_ListPermissionGrant
    intent: List apps with access to a chat
    question: Which Microsoft Entra apps have been granted access to a Teams chat?
  - id: chat_CreatePermissionGrant
    intent: Grant an app access to a chat
    question: How do I give an app permission to read a Teams chat?
  - id: chat_GetPermissionGrant
    intent: Get one chat permission grant
    question: What permission grant exists for a specific app on a chat?
  - id: chat_UpdatePermissionGrant
    intent: Change an app's chat permission
    question: Can I change the permission type an app has on a chat?
  - id: chat_DeletePermissionGrant
    intent: Revoke an app's access to a chat
    question: How do I revoke an app's access to a Teams chat?
  - id: chat.permissionGrant_GetCount
    intent: Count apps with access to a chat
    question: How many apps have been granted access to a Teams chat?
  phrasing_ops: 6
  slug: microsoft-365-chats-resourcespecificpermissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.targetedChatMessage API from Microsoft 365 — 20 operation(s) for chats.targetedchatmessage.
  name: Microsoft 365 Chats.targeted Chat Message API
  phrasing_intents:
  - id: chat_ListTargetedMessage
    intent: List targeted messages in a chat
    question: Which targeted messages are visible to specific users in a chat?
  - id: chat_CreateTargetedMessage
    intent: Send a targeted message to a recipient
    question: How do I send a message to one person in a chat?
  - id: chat_GetTargetedMessage
    intent: Get a targeted message in a chat
    question: What does a targeted message in a chat say?
  - id: chat_UpdateTargetedMessage
    intent: Update a targeted message
    question: Can I edit a targeted message I already sent?
  - id: chat_DeleteTargetedMessage
    intent: Delete a targeted message
    question: How do I remove a targeted message from a chat?
  - id: chat.targetedMessage_ListHostedContent
    intent: List hosted content in a targeted message
    question: What images or files are hosted in a targeted message?
  - id: chat.targetedMessage_CreateHostedContent
    intent: Host a file in a targeted message
    question: How do I attach a file to a targeted message?
  - id: chat.targetedMessage_GetHostedContent
    intent: Get hosted content in a targeted message
    question: What is the content of one hosted item in a targeted message?
  phrasing_ops: 36
  slug: microsoft-365-chats-targetedchatmessage-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.teamsAppInstallation API from Microsoft 365 — 6 operation(s) for chats.teamsappinstallation.
  name: Microsoft 365 Chats.teams App Installation API
  phrasing_intents:
  - id: chat_ListInstalledApp
    intent: List apps installed in a chat
    question: Which apps are installed in a Teams chat?
  - id: chat_CreateInstalledApp
    intent: Install an app in a chat
    question: How do I install a Teams app in a chat?
  - id: chat_GetInstalledApp
    intent: Get an app installed in a chat
    question: What app is installed at a given installation ID in a chat?
  - id: chat_UpdateInstalledApp
    intent: Update an app installation in a chat
    question: Can I change the consented permissions of an app in a chat?
  - id: chat_DeleteInstalledApp
    intent: Uninstall an app from a chat
    question: How do I remove an app from a Teams chat?
  - id: chat.installedApp_upgrade
    intent: Upgrade an app in a chat
    question: How do I upgrade a Teams app version installed in a chat?
  - id: chat.installedApp_GetTeamsApp
    intent: Get the app installed in a chat
    question: Which Teams app is installed in a chat?
  - id: chat.installedApp_GetTeamsAppDefinition
    intent: Get an app version definition in a chat
    question: What version details are stored for an app installed in a chat?
  phrasing_ops: 9
  slug: microsoft-365-chats-teamsappinstallation-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The chats.teamsTab API from Microsoft 365 — 4 operation(s) for chats.teamstab.
  name: Microsoft 365 Chats.teams Tab API
  phrasing_intents:
  - id: chat_ListTab
    intent: List tabs in a chat
    question: Which tabs are pinned in a Teams chat?
  - id: chat_CreateTab
    intent: Pin a tab to a chat
    question: How do I pin an app tab to a Teams chat?
  - id: chat_GetTab
    intent: Get a tab in a chat
    question: What are the properties of a tab in a chat?
  - id: chat_UpdateTab
    intent: Update a tab's properties in a chat
    question: Can I rename a tab already pinned in a chat?
  - id: chat_DeleteTab
    intent: Unpin a tab from a chat
    question: How do I remove a pinned tab from a Teams chat?
  - id: chat.tab_GetTeamsApp
    intent: Get the app behind a chat tab
    question: Which Teams app is linked to a tab in a chat?
  - id: chat.tab_GetCount
    intent: Count tabs in a chat
    question: How many tabs are pinned in a chat?
  phrasing_ops: 7
  slug: microsoft-365-chats-teamstab-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The drives.drive API from Microsoft 365 — 2 operation(s) for drives.drive.
  name: Microsoft 365 Drives.drive API
  phrasing_intents:
  - id: drive_ListDrive
    intent: List drives
    question: Which OneDrive and SharePoint drives do I have access to?
  - id: drive_CreateDrive
    intent: Create a new drive
    question: How do I create a new SharePoint document library as a drive?
  - id: drive_GetDrive
    intent: Get a drive
    question: What type and owner does a particular drive have?
  - id: drive_UpdateDrive
    intent: Update a drive
    question: Can I change the owner of an existing drive?
  - id: drive_DeleteDrive
    intent: Delete a drive
    question: How do I delete a SharePoint document library drive?
  phrasing_ops: 5
  slug: microsoft-365-drives-drive-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The drives.drive.Functions API from Microsoft 365 — 3 operation(s) for drives.drive.functions.
  name: Microsoft 365 Drives.drive.Functions API
  phrasing_intents:
  - id: drive_recent
    intent: List items recently used in a drive
    question: Which files and folders have I used most recently in this OneDrive?
  - id: drive_search
    intent: Search a drive for items
    question: How do I find files in a drive by keyword?
  - id: drive_sharedGraphWPreMe
    intent: List items shared with me
    question: What files and folders have been shared with me?
  phrasing_ops: 3
  slug: microsoft-365-drives-drive-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The drives.driveItem API from Microsoft 365 — 198 operation(s) for drives.driveitem.
  name: Microsoft 365 Drives.drive Item API
  phrasing_intents:
  - id: drive_ListBundle
    intent: List bundles in a personal OneDrive
    question: What albums and multi-select shared sets are in my personal OneDrive?
  - id: drive_CreateBundle
    intent: Create a bundle in a personal OneDrive
    question: How do I group files into an album in my personal OneDrive?
  - id: drive_GetBundle
    intent: Get a bundle in a personal OneDrive
    question: What files are in a specific album in my personal OneDrive?
  - id: drive_GetBundlesContent
    intent: Download the content of a bundle
    question: How do I download the files inside an album in my personal OneDrive?
  - id: drive_SetBundlesContent
    intent: Replace the content of a bundle
    question: How do I replace the files in an album?
  - id: drive_DeleteBundlesContent
    intent: Delete the content of a bundle
    question: How do I clear the files out of an album?
  - id: drive.bundle_GetCount
    intent: Count bundles in a personal OneDrive
    question: How many albums and multi-select shared sets are in my personal OneDrive?
  - id: drive_ListFollowing
    intent: List items I'm following in OneDrive for Business
    question: Which files am I following in my OneDrive for Business?
  phrasing_ops: 318
  slug: microsoft-365-drives-driveitem-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The drives.list API from Microsoft 365 — 84 operation(s) for drives.list.
  name: Microsoft 365 Drives.list API
  phrasing_intents:
  - id: drive_GetList
    intent: Get the list behind a SharePoint drive
    question: What document library list sits behind a SharePoint drive?
  - id: drive_UpdateList
    intent: Rename or update a SharePoint drive's list
    question: How do I rename the document library list behind a SharePoint drive?
  - id: drive_DeleteList
    intent: Delete the list behind a SharePoint drive
    question: Can I delete the document library list from a SharePoint drive?
  - id: drive.list_ListColumn
    intent: List columns of a SharePoint drive's list
    question: Which columns are in the document library list behind a SharePoint drive?
  - id: drive.list_CreateColumn
    intent: Add a column to a SharePoint drive's list
    question: How do I add a new column to a SharePoint document library list?
  - id: drive.list_GetColumn
    intent: Get one column of a SharePoint drive's list
    question: What type and settings does a specific column on a SharePoint drive's list have?
  - id: drive.list_UpdateColumn
    intent: Update a column on a SharePoint drive's list
    question: How do I change the display name or description of a column on a SharePoint drive's list?
  - id: drive.list_DeleteColumn
    intent: Delete a column from a SharePoint drive's list
    question: Can I delete a column from a SharePoint document library list?
  phrasing_ops: 131
  slug: microsoft-365-drives-list-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The drives.user API from Microsoft 365 — 8 operation(s) for drives.user.
  name: Microsoft 365 Drives.user API
  phrasing_intents:
  - id: drive_GetCreatedGraphBPreUser
    intent: Get who created a drive
    question: Who created a particular SharePoint drive?
  - id: drive.createdGraphBPreUser_GetMailboxSetting
    intent: Get mailbox settings of a drive's creator
    question: What mailbox settings does the user who created a drive have?
  - id: drive.createdGraphBPreUser_UpdateMailboxSetting
    intent: Update mailbox settings of a drive's creator
    question: Can I change the time zone on the user who created a drive?
  - id: drive.createdGraphBPreUser_ListServiceProvisioningError
    intent: List provisioning errors of a drive's creator
    question: What provisioning errors exist for the user who created a drive?
  - id: drive.createdGraphBPreUser.ServiceProvisioningError_GetCount
    intent: Count provisioning errors of a drive's creator
    question: How many provisioning errors does the creator of a drive have?
  - id: drive_GetLastModifiedGraphBPreUser
    intent: Get who last modified a drive
    question: Who was the last person to modify a SharePoint drive?
  - id: drive.lastModifiedGraphBPreUser_GetMailboxSetting
    intent: Get mailbox settings of a drive's last modifier
    question: What mailbox settings does the user who last modified a drive have?
  - id: drive.lastModifiedGraphBPreUser_UpdateMailboxSetting
    intent: Update mailbox settings of a drive's last modifier
    question: Can I change the time zone on the user who last modified a drive?
  phrasing_ops: 10
  slug: microsoft-365-drives-user-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupLifecyclePolicies.groupLifecyclePolicy.Actions API from Microsoft 365 — 2 operation(s) for grouplifecyclepolicies.grouplifecyclepolicy.actions.
  name: Microsoft 365 Group Lifecycle Policies.group Lifecycle Policy.Actions API
  phrasing_intents:
  - id: groupLifecyclePolicy_addGroup
    intent: Add a group to a lifecycle policy
    question: How do I put a group under a group lifecycle policy?
  - id: groupLifecyclePolicy_removeGroup
    intent: Remove a group from a lifecycle policy
    question: How do I take a group out of a lifecycle policy?
  phrasing_ops: 2
  slug: microsoft-365-grouplifecyclepolicies-grouplifecyclepolicy-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupLifecyclePolicies.groupLifecyclePolicy API from Microsoft 365 — 3 operation(s) for grouplifecyclepolicies.grouplifecyclepolicy.
  name: Microsoft 365 Group Lifecycle Policies.group Lifecycle Policy API
  phrasing_intents:
  - id: groupLifecyclePolicy_ListGroupLifecyclePolicy
    intent: List group lifecycle policies
    question: What group lifecycle policies are configured in my tenant?
  - id: groupLifecyclePolicy_CreateGroupLifecyclePolicy
    intent: Create a group lifecycle policy
    question: How do I set a default lifetime for groups that expire automatically?
  - id: groupLifecyclePolicy_GetGroupLifecyclePolicy
    intent: Get a group lifecycle policy
    question: What lifetime and notification settings does the group lifecycle policy have?
  - id: groupLifecyclePolicy_UpdateGroupLifecyclePolicy
    intent: Update a group lifecycle policy
    question: Can I change the group lifetime of the existing lifecycle policy?
  - id: groupLifecyclePolicy_DeleteGroupLifecyclePolicy
    intent: Delete a group lifecycle policy
    question: How do I remove the group lifecycle policy from my tenant?
  - id: groupLifecyclePolicy_GetCount
    intent: Count group lifecycle policies
    question: How many group lifecycle policies exist in the tenant?
  phrasing_ops: 6
  slug: microsoft-365-grouplifecyclepolicies-grouplifecyclepolicy-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.calendar API from Microsoft 365 — 31 operation(s) for groups.calendar.
  name: Microsoft 365 Groups.calendar API
  phrasing_intents:
  - id: group_GetCalendar
    intent: Get a group's shared calendar
    question: What are the details of a shared calendar in a Microsoft 365 group?
  - id: group.calendar_ListCalendarPermission
    intent: List who has permissions on a group calendar
    question: Who has been given access to a group's shared calendar?
  - id: group.calendar_CreateCalendarPermission
    intent: Share a group calendar with someone
    question: How do I give a colleague access to a group's shared calendar?
  - id: group.calendar_GetCalendarPermission
    intent: Get one calendar permission entry
    question: What role does a specific person have on a group calendar?
  - id: group.calendar_UpdateCalendarPermission
    intent: Change a calendar permission
    question: Can I change the role of someone who already has access to a group calendar?
  - id: group.calendar_DeleteCalendarPermission
    intent: Revoke someone's access to a group calendar
    question: How do I stop a colleague from viewing a group's shared calendar?
  - id: group.calendar.calendarPermission_GetCount
    intent: Count calendar permissions on a group calendar
    question: How many people have access to a group's shared calendar?
  - id: group.calendar_ListCalendarView
    intent: Get events in a date range on a group calendar
    question: What meetings are scheduled on a group calendar between two dates?
  phrasing_ops: 42
  slug: microsoft-365-groups-calendar-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.conversation API from Microsoft 365 — 29 operation(s) for groups.conversation.
  name: Microsoft 365 Groups.conversation API
  phrasing_intents:
  - id: group_ListConversation
    intent: List conversations in a group
    question: What conversations exist in a Microsoft 365 group?
  - id: group_CreateConversation
    intent: Start a conversation in a group
    question: How do I start a new conversation in a Microsoft 365 group?
  - id: group_GetConversation
    intent: Get a conversation in a group
    question: What are the details of one conversation in a group?
  - id: group_DeleteConversation
    intent: Delete a conversation from a group
    question: How do I delete a conversation from a Microsoft 365 group?
  - id: group.conversation_ListThread
    intent: List threads in a conversation
    question: What discussion threads are in a group conversation?
  - id: group.conversation_CreateThread
    intent: Start a thread in a conversation
    question: How do I start a new discussion thread in a group conversation?
  - id: group.conversation_GetThread
    intent: Get a thread in a conversation
    question: What are the details of one thread in a group conversation?
  - id: group.conversation_UpdateThread
    intent: Lock or unlock a thread
    question: How do I lock a discussion thread so nobody can reply?
  phrasing_ops: 44
  slug: microsoft-365-groups-conversation-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.conversationThread API from Microsoft 365 — 26 operation(s) for groups.conversationthread.
  name: Microsoft 365 Groups.conversation Thread API
  phrasing_intents:
  - id: group_ListThread
    intent: List threads in a group
    question: What conversation threads exist in a Microsoft 365 group?
  - id: group_CreateThread
    intent: Start a new group conversation thread
    question: How do I start a new conversation thread in a group?
  - id: group_GetThread
    intent: Get a group conversation thread
    question: How do I read one thread in a group?
  - id: group_UpdateThread
    intent: Update a group conversation thread
    question: How do I change the topic of an existing group thread?
  - id: group_DeleteThread
    intent: Delete a group conversation thread
    question: How do I delete a conversation thread from a group?
  - id: group.thread_reply
    intent: Reply to a group conversation thread
    question: How do I reply to a thread in a group?
  - id: group.thread_ListPost
    intent: List posts in a group conversation thread
    question: What messages are in a specific group thread?
  - id: group.thread_GetPost
    intent: Get a post in a group thread
    question: How do I read one message in a group conversation thread?
  phrasing_ops: 39
  slug: microsoft-365-groups-conversationthread-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.directoryObject API from Microsoft 365 — 113 operation(s) for groups.directoryobject.
  name: Microsoft 365 Groups.directory Object API
  phrasing_intents:
  - id: group_ListAcceptedSender
    intent: List who can post to a group
    question: Who is allowed to post to a group's conversations?
  - id: group.acceptedSender_DeleteDirectoryObjectGraphBPreRef
    intent: Remove an accepted sender from a group
    question: How do I stop a user from posting to a group?
  - id: group.acceptedSender_GetCount
    intent: Count a group's accepted senders
    question: How many users are allowed to post to a group?
  - id: group_ListAcceptedSenderGraphBPreRef
    intent: List accepted sender references for a group
    question: Which users are in a group's accepted senders list?
  - id: group_CreateAcceptedSenderGraphBPreRef
    intent: Add an accepted sender to a group
    question: How do I let a user post to a group's conversations?
  - id: group_DeleteAcceptedSenderGraphBPreRef
    intent: Remove an accepted sender by reference
    question: Can I remove an accepted sender from a group by its reference?
  - id: group_GetCreatedOnBehalfGraphOPre
    intent: See who created a group
    question: Who created a group, and was it an admin?
  - id: group_ListMemberGraphOPre
    intent: List a group's direct members
    question: Who are the direct members of a group?
  phrasing_ops: 121
  slug: microsoft-365-groups-directoryobject-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.drive API from Microsoft 365 — 296 operation(s) for groups.drive.
  name: Microsoft 365 Groups.drive API
  slug: microsoft-365-groups-drive-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.event API from Microsoft 365 — 24 operation(s) for groups.event.
  name: Microsoft 365 Groups.event API
  phrasing_intents:
  - id: group_ListCalendarView
    intent: List events in a group calendar view
    question: What events fall within a given date range in a group calendar?
  - id: group.calendarView_delta
    intent: Get incremental changes to a group calendar view
    question: How do I sync only the events that changed in a group calendar since my last sync?
  - id: group_ListEvent
    intent: List events in a group calendar
    question: Which events are scheduled in a group's calendar?
  - id: group_CreateEvent
    intent: Create an event in a group calendar
    question: How do I add a new meeting to a group calendar?
  - id: group_GetEvent
    intent: Get an event in a group calendar
    question: What are the details of one event in a group calendar?
  - id: group_UpdateEvent
    intent: Update an event in a group calendar
    question: How do I change the time or attendees of a meeting in a group calendar?
  - id: group_DeleteEvent
    intent: Delete an event from a group calendar
    question: How do I remove a meeting from a group calendar?
  - id: group.event_ListAttachment
    intent: List attachments on a group event
    question: Which files are attached to a meeting in a group calendar?
  phrasing_ops: 32
  slug: microsoft-365-groups-event-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.extension API from Microsoft 365 — 3 operation(s) for groups.extension.
  name: Microsoft 365 Groups.extension API
  phrasing_intents:
  - id: group_ListExtension
    intent: List a group's open extensions
    question: What custom data is stored on a group as open extensions?
  - id: group_CreateExtension
    intent: Add an open extension to a group
    question: How do I attach custom data to a group?
  - id: group_GetExtension
    intent: Get one extension on a group
    question: How do I read a single extension on a group?
  - id: group_UpdateExtension
    intent: Update an extension on a group
    question: How do I change the custom data on a group?
  - id: group_DeleteExtension
    intent: Delete an extension from a group
    question: How do I remove custom data from a group?
  - id: group.extension_GetCount
    intent: Count a group's open extensions
    question: How many extensions does a group have?
  phrasing_ops: 6
  slug: microsoft-365-groups-extension-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.group.Actions API from Microsoft 365 — 18 operation(s) for groups.group.actions.
  name: Microsoft 365 Groups.group.Actions API
  phrasing_intents:
  - id: group_addFavorite
    intent: Add a group to my favorites
    question: How do I pin a group to my favorites so it shows up in Outlook and Teams?
  - id: group_assignLicense
    intent: Assign licenses to a group
    question: How do I give everyone in a group a license?
  - id: group_checkGrantedPermissionsGraphFPreApp
    intent: Check which permissions an app has on a group
    question: Which permissions has a given app granted on a group?
  - id: group_checkMemberGroup
    intent: Check if a user is a member of group IDs
    question: Is a user a member of any of a list of group IDs?
  - id: group_checkMemberObject
    intent: Check if a user is a member of group objects
    question: Is a user a member of specific groups by their IDs?
  - id: group_getMemberGroup
    intent: List groups a user belongs to
    question: Which groups is a user a member of?
  - id: group_getMemberObject
    intent: List groups, units and roles an object belongs to
    question: Which groups, administrative units and directory roles is a user a member of?
  - id: group_removeFavorite
    intent: Remove a group from my favorites
    question: How do I unpin a group from my favorites?
  phrasing_ops: 18
  slug: microsoft-365-groups-group-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.group API from Microsoft 365 — 4 operation(s) for groups.group.
  name: Microsoft 365 Groups.group API
  phrasing_intents:
  - id: group_ListGroup
    intent: List Microsoft 365 groups
    question: Which Microsoft 365 groups exist in my organization?
  - id: group_CreateGroup
    intent: Create a Microsoft 365 group
    question: How do I create a new Microsoft 365 group?
  - id: group_GetGroup
    intent: Get a Microsoft 365 group
    question: What are the properties of a specific Microsoft 365 group?
  - id: group_UpdateGroup
    intent: Update a Microsoft 365 group
    question: How do I change a group's description or visibility?
  - id: group_DeleteGroup
    intent: Delete a Microsoft 365 group
    question: How do I delete a Microsoft 365 group?
  - id: group_GetGroupGraphBPreUniqueName
    intent: Get a Microsoft 365 group by unique name
    question: How do I look up a Microsoft 365 group when I only have its unique name?
  - id: group_UpdateGroupGraphBPreUniqueName
    intent: Create or update a Microsoft 365 group by unique name
    question: How do I create a new Microsoft 365 group when it doesn't exist yet?
  - id: group_DeleteGroupGraphBPreUniqueName
    intent: Delete a Microsoft 365 group by unique name
    question: What happens to a Microsoft 365 group when I delete it by unique name?
  phrasing_ops: 9
  slug: microsoft-365-groups-group-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.group.Functions API from Microsoft 365 — 4 operation(s) for groups.group.functions.
  name: Microsoft 365 Groups.group.Functions API
  phrasing_intents:
  - id: group.site.getGraphBPrePath_getActivitiesGraphBPreInterval
    intent: Get activity for a site path
    question: How do I see file activity for a specific path within a group site?
  - id: getGroupsByGroupIdSitesBySiteIdMicrosoftGraphGetByPath(path='{path}')MicrosoftGraphGetActivitiesByInterval(startDateTime='{startDateTime}',endDateTime='{endDateTime}',interval='{interval}')
    intent: Get site activity for a path over a range
    question: How do I get site activity for a path over a specific date range?
  - id: group.site.getGraphBPrePath_getApplicableContentTypesGraphFPreList
    intent: List content types a list can accept
    question: Which content types can be added to a list in a group site?
  - id: group_delta
    intent: Track changes to groups
    question: How do I get only the groups that were created, updated or deleted since my last sync?
  phrasing_ops: 4
  slug: microsoft-365-groups-group-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.groupLifecyclePolicy API from Microsoft 365 — 5 operation(s) for groups.grouplifecyclepolicy.
  name: Microsoft 365 Groups.group Lifecycle Policy API
  phrasing_intents:
  - id: group_ListGroupLifecyclePolicy
    intent: List lifecycle policies on a group
    question: Which group lifecycle policies apply to a particular group?
  - id: group_CreateGroupLifecyclePolicy
    intent: Create a lifecycle policy for a group
    question: How do I set a group lifetime for a group?
  - id: group_GetGroupLifecyclePolicy
    intent: Get a lifecycle policy on a group
    question: What lifetime and notification settings does a group lifecycle policy have?
  - id: group_UpdateGroupLifecyclePolicy
    intent: Update a lifecycle policy on a group
    question: Can I change the lifetime of a lifecycle policy on a group?
  - id: group_DeleteGroupLifecyclePolicy
    intent: Remove a lifecycle policy from a group
    question: How do I stop a lifecycle policy from applying to a group?
  - id: group.groupLifecyclePolicy_addGroup
    intent: Add a group to a lifecycle policy
    question: How do I apply a lifecycle policy to an existing group?
  - id: group.groupLifecyclePolicy_removeGroup
    intent: Remove a group from a lifecycle policy
    question: Can I take a group out of a lifecycle policy?
  - id: group.groupLifecyclePolicy_GetCount
    intent: Count lifecycle policies on a group
    question: How many lifecycle policies apply to a group?
  phrasing_ops: 8
  slug: microsoft-365-groups-grouplifecyclepolicy-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.groupSetting API from Microsoft 365 — 3 operation(s) for groups.groupsetting.
  name: Microsoft 365 Groups.group Setting API
  phrasing_intents:
  - id: group_ListSetting
    intent: List a group's settings
    question: What settings are applied to a Microsoft 365 group?
  - id: group_CreateSetting
    intent: Create a group setting
    question: How do I apply a new group setting to a group?
  - id: group_GetSetting
    intent: Get a group setting
    question: What values does a specific group setting hold?
  - id: group_UpdateSetting
    intent: Update a group setting
    question: How do I change the values of an existing group setting?
  - id: group_DeleteSetting
    intent: Delete a group setting
    question: How do I remove a group setting?
  - id: group.setting_GetCount
    intent: Count a group's settings
    question: How many settings does a group have?
  phrasing_ops: 6
  slug: microsoft-365-groups-groupsetting-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.onPremisesSyncBehavior API from Microsoft 365 — 1 operation(s) for groups.onpremisessyncbehavior.
  name: Microsoft 365 Groups.on Premises Sync Behavior API
  phrasing_intents:
  - id: group_GetOnPremisesSyncBehavior
    intent: Get a group's on-premises sync behavior
    question: How do I check whether a group is synced from on-premises?
  - id: group_UpdateOnPremisesSyncBehavior
    intent: Set a group's on-premises sync behavior
    question: How do I mark a group as cloud managed for on-premises sync?
  - id: group_DeleteOnPremisesSyncBehavior
    intent: Clear a group's on-premises sync behavior
    question: How do I stop a group from syncing from on-premises?
  phrasing_ops: 3
  slug: microsoft-365-groups-onpremisessyncbehavior-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.profilePhoto API from Microsoft 365 — 5 operation(s) for groups.profilephoto.
  name: Microsoft 365 Groups.profile Photo API
  phrasing_intents:
  - id: group_GetPhoto
    intent: Get a group's profile photo
    question: How do I fetch the current profile photo of a Microsoft 365 group?
  - id: group_UpdatePhoto
    intent: Update a group's profile photo
    question: How do I change the profile photo of a Microsoft 365 group?
  - id: group_DeletePhoto
    intent: Delete a group's profile photo
    question: How do I remove the profile photo from a Microsoft 365 group?
  - id: group_GetPhotoContent
    intent: Download a group's profile photo
    question: How do I download the actual image of a group's profile photo?
  - id: group_SetPhotoContent
    intent: Upload a group's profile photo
    question: How do I upload a new image as a group's profile photo?
  - id: group_DeletePhotoContent
    intent: Delete a group's photo media content
    question: Is there a way to wipe the photo media off a Microsoft 365 group without touching anything else?
  - id: group_ListPhoto
    intent: List a group's profile photos
    question: What profile photos has a Microsoft 365 group uploaded?
  - id: getGroupsByGroupIdPhotosByProfilePhotoId
    intent: Get one profile photo of a group
    question: How do I read a single profile photo owned by a group?
  phrasing_ops: 11
  slug: microsoft-365-groups-profilephoto-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.resourceSpecificPermissionGrant API from Microsoft 365 — 3 operation(s) for groups.resourcespecificpermissiongrant.
  name: Microsoft 365 Groups.resource Specific Permission Grant API
  phrasing_intents:
  - id: group_ListPermissionGrant
    intent: List apps with access to a group
    question: Which Microsoft Entra apps have been granted access to a group?
  - id: group_CreatePermissionGrant
    intent: Grant an app access to a group
    question: How do I let an app access a group?
  - id: group_GetPermissionGrant
    intent: Get a resource-specific permission grant on a group
    question: How do I see the permission grant that lets users access group resources?
  - id: group_UpdatePermissionGrant
    intent: Change a group permission grant
    question: Can I change the permission type on an existing grant?
  - id: group_DeletePermissionGrant
    intent: Revoke an app's access to a group
    question: How do I revoke an app's access to a group?
  - id: group.permissionGrant_GetCount
    intent: Count a group's permission grants
    question: How many apps have access to a group?
  phrasing_ops: 6
  slug: microsoft-365-groups-resourcespecificpermissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.team API from Microsoft 365 — 205 operation(s) for groups.team.
  name: Microsoft 365 Groups.team API
  phrasing_intents:
  - id: group_GetTeam
    intent: Get the team behind a group
    question: What is the team object for a given group?
  - id: group_SetTeam
    intent: Create a team from a group
    question: How do I turn a group into a team?
  - id: group_DeleteTeam
    intent: Delete a team from a group
    question: How do I delete the team from a group?
  - id: group.team_ListAllChannel
    intent: List incoming channels of a team
    question: Which channels are incoming to a team?
  - id: group.team_GetAllChannel
    intent: Get an incoming channel of a team
    question: What are the details of one incoming channel?
  - id: group.team.allChannel_GetCount
    intent: Count incoming channels of a team
    question: How many incoming channels does a team have?
  - id: group.team_ListChannel
    intent: List a team's channels
    question: What channels exist in a team?
  - id: group.team_CreateChannel
    intent: Create a channel in a team
    question: How do I add a new channel to a team?
  phrasing_ops: 328
  slug: microsoft-365-groups-team-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupSettings.groupSetting API from Microsoft 365 — 3 operation(s) for groupsettings.groupsetting.
  name: Microsoft 365 Group Settings.group Setting API
  phrasing_intents:
  - id: groupSetting_ListGroupSetting
    intent: List group settings
    question: What tenant-level group settings are configured for our Microsoft 365 tenant?
  - id: groupSetting_CreateGroupSetting
    intent: Create a group setting from a template
    question: How do I create a new group setting based on a template?
  - id: groupSetting_GetGroupSetting
    intent: Get a group setting
    question: What values does a particular group setting have?
  - id: groupSetting_UpdateGroupSetting
    intent: Update a group setting
    question: Can I change the values of an existing group setting?
  - id: groupSetting_DeleteGroupSetting
    intent: Delete a group setting
    question: How do I delete a tenant-level group setting?
  - id: groupSetting_GetCount
    intent: Count group settings
    question: How many group settings exist in the tenant?
  phrasing_ops: 6
  slug: microsoft-365-groupsettings-groupsetting-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupSettingTemplates.groupSettingTemplate.Actions API from Microsoft 365 — 8 operation(s) for groupsettingtemplates.groupsettingtemplate.actions.
  name: Microsoft 365 Group Setting Templates.group Setting Template.Actions API
  phrasing_intents:
  - id: groupSettingTemplate_checkMemberGroup
    intent: Check which groups a template is a member of
    question: Is a group setting template a member of any of these groups?
  - id: groupSettingTemplate_checkMemberObject
    intent: Check if an object is a member of a template
    question: Can I check whether a user or group is a member of a setting template?
  - id: groupSettingTemplate_getMemberGroup
    intent: List groups a template belongs to
    question: Which groups does a setting template belong to?
  - id: groupSettingTemplate_getMemberObject
    intent: List groups, units and roles an object belongs to
    question: What groups, administrative units and directory roles is an object a member of?
  - id: groupSettingTemplate_restore
    intent: Restore a deleted setting template
    question: Can I restore a recently deleted group setting template?
  - id: groupSettingTemplate_getAvailableExtensionProperty
    intent: List extension properties available for groups
    question: Which directory extension properties can I attach to a group?
  - id: groupSettingTemplate_getGraphBPreId
    intent: Get directory objects by ID
    question: Can I fetch several directory objects at once by their IDs?
  - id: groupSettingTemplate_validateProperty
    intent: Validate a group's display name or mail nickname
    question: Is a display name or mail nickname valid for a new Microsoft 365 group?
  phrasing_ops: 8
  slug: microsoft-365-groupsettingtemplates-groupsettingtemplate-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupSettingTemplates.groupSettingTemplate API from Microsoft 365 — 3 operation(s) for groupsettingtemplates.groupsettingtemplate.
  name: Microsoft 365 Group Setting Templates.group Setting Template API
  phrasing_intents:
  - id: groupSettingTemplate_ListGroupSettingTemplate
    intent: List group setting templates
    question: What group setting templates are available to configure Microsoft 365 groups?
  - id: groupSettingTemplate_CreateGroupSettingTemplate
    intent: Create a group setting template
    question: How do I define a new template of group settings for my tenant?
  - id: groupSettingTemplate_GetGroupSettingTemplate
    intent: Get a group setting template
    question: What settings does a particular group setting template define?
  - id: groupSettingTemplate_UpdateGroupSettingTemplate
    intent: Update a group setting template
    question: How do I change the settings in an existing group setting template?
  - id: groupSettingTemplate_DeleteGroupSettingTemplate
    intent: Delete a group setting template
    question: Can I delete a custom group setting template?
  - id: groupSettingTemplate_GetCount
    intent: Count group setting templates
    question: How many group setting templates exist in my tenant?
  phrasing_ops: 6
  slug: microsoft-365-groupsettingtemplates-groupsettingtemplate-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groupSettingTemplates.groupSettingTemplate.Functions API from Microsoft 365 — 1 operation(s) for groupsettingtemplates.groupsettingtemplate.functions.
  name: Microsoft 365 Group Setting Templates.group Setting Template.Functions API
  phrasing_intents:
  - id: groupSettingTemplate_delta
    intent: Track changes to group setting templates
    question: How do I get only the group setting templates that were created, updated or deleted since my last sync?
  phrasing_ops: 1
  slug: microsoft-365-groupsettingtemplates-groupsettingtemplate-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.buildingMap API from Microsoft 365 — 16 operation(s) for places.buildingmap.
  name: Microsoft 365 Places.building Map API
  phrasing_intents:
  - id: placeAsBuilding_GetMap
    intent: Get a building's map
    question: How do I download the map of a building?
  - id: placeAsBuilding_UpdateMap
    intent: Update a building's map
    question: Can I change the footprint or levels on a building's map?
  - id: placeAsBuilding_DeleteMap
    intent: Delete a building's map
    question: How do I remove a building's map?
  - id: placeAsBuilding.map_ListFootprint
    intent: List a building's footprints
    question: Which footprints are defined for a building?
  - id: placeAsBuilding.map_CreateFootprint
    intent: Create a building footprint
    question: How do I add a footprint to a building?
  - id: placeAsBuilding.map_GetFootprint
    intent: Get a building footprint
    question: How do I read one footprint of a building?
  - id: placeAsBuilding.map_UpdateFootprint
    intent: Update a building footprint
    question: Can I edit an existing footprint on a building?
  - id: placeAsBuilding.map_DeleteFootprint
    intent: Delete a building footprint
    question: How do I remove a footprint from a building?
  phrasing_ops: 33
  slug: microsoft-365-places-buildingmap-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.checkInClaim API from Microsoft 365 — 24 operation(s) for places.checkinclaim.
  name: Microsoft 365 Places.check In Claim API
  phrasing_intents:
  - id: place_ListCheckIn
    intent: List check-ins for a place
    question: Which calendar events have people checked in to a desk or room?
  - id: place_CreateCheckIn
    intent: Check in to a place
    question: How do I record that I've checked into a desk I reserved?
  - id: place_GetCheckIn
    intent: Get a place check-in claim
    question: What check-in claim exists for a specific calendar event on a place?
  - id: place_UpdateCheckIn
    intent: Update a place check-in claim
    question: Can I change the calendar event a place check-in claim refers to?
  - id: place_DeleteCheckIn
    intent: Delete a place check-in claim
    question: How do I remove a check-in claim from a place?
  - id: place.checkIn_GetCount
    intent: Count check-ins for a place
    question: How many check-in claims exist for a place?
  - id: placeAsBuilding_ListCheckIn
    intent: List check-ins for a building place
    question: Which calendar events have people checked in to a building?
  - id: placeAsBuilding_CreateCheckIn
    intent: Check in to a building place
    question: How do I record that I've checked into a building?
  phrasing_ops: 48
  slug: microsoft-365-places-checkinclaim-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.place API from Microsoft 365 — 24 operation(s) for places.place.
  name: Microsoft 365 Places.place API
  phrasing_intents:
  - id: place_CreatePlace
    intent: Create a place object
    question: How do I add a new room or desk to the Places directory?
  - id: place_UpdatePlace
    intent: Update a place object
    question: How do I change a room's phone number or wheelchair accessibility?
  - id: place_DeletePlace
    intent: Delete a place object
    question: How do I remove a desk or room from Places?
  - id: place_GetPlaceAsBuilding
    intent: Get a building place
    question: How do I look up a building place by its ID?
  - id: place_GetPlaceAsDesk
    intent: Get a desk place
    question: How do I look up a desk place by its ID?
  - id: place_GetPlaceAsFloor
    intent: Get a floor place
    question: How do I look up a floor place by its ID?
  - id: place_GetPlaceAsRoom
    intent: Get a room place
    question: How do I look up a room place by its ID?
  - id: place_GetPlaceAsRoomList
    intent: Get a room list place
    question: How do I look up a room list place by its ID?
  phrasing_ops: 25
  slug: microsoft-365-places-place-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.place.Functions API from Microsoft 365 — 1 operation(s) for places.place.functions.
  name: Microsoft 365 Places.place.Functions API
  phrasing_intents:
  - id: place_descendant
    intent: List a place's descendant places
    question: Which sub-locations sit under a given place?
  phrasing_ops: 1
  slug: microsoft-365-places-place-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.room API from Microsoft 365 — 6 operation(s) for places.room.
  name: Microsoft 365 Places.room API
  phrasing_intents:
  - id: placeAsRoomList_ListRoom
    intent: List the meeting rooms in a place
    question: Which meeting rooms are set up in a given place?
  - id: placeAsRoomList_CreateRoom
    intent: Add a meeting room to a place
    question: How do I add a new conference room to a building?
  - id: placeAsRoomList_GetRoom
    intent: Get a meeting room in a place
    question: What capacity and Teams state does a specific room have?
  - id: placeAsRoomList_UpdateRoom
    intent: Update a meeting room in a place
    question: Can I change the nickname or capacity of an existing room?
  - id: placeAsRoomList_DeleteRoom
    intent: Delete a meeting room from a place
    question: How do I remove a conference room I no longer use?
  - id: placeAsRoomList.room_ListCheckIn
    intent: List check-ins for a room
    question: Which calendar events has a room been checked into?
  - id: placeAsRoomList.room_CreateCheckIn
    intent: Record a check-in for a room event
    question: How do I record that a meeting started in a room?
  - id: placeAsRoomList.room_GetCheckIn
    intent: Get a room check-in
    question: Did a particular meeting event get checked into a room?
  phrasing_ops: 12
  slug: microsoft-365-places-room-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The places.workspace API from Microsoft 365 — 6 operation(s) for places.workspace.
  name: Microsoft 365 Places.workspace API
  phrasing_intents:
  - id: placeAsRoomList_ListWorkspace
    intent: List workspaces in a room list
    question: Which workspaces are available in a room list place?
  - id: placeAsRoomList_CreateWorkspace
    intent: Create a workspace in a room list
    question: How do I add a workspace to a room list?
  - id: placeAsRoomList_GetWorkspace
    intent: Get a workspace in a room list
    question: What capacity and display device does a room list workspace have?
  - id: placeAsRoomList_UpdateWorkspace
    intent: Update a workspace in a room list
    question: Can I change the nickname of a room list workspace?
  - id: placeAsRoomList_DeleteWorkspace
    intent: Delete a workspace from a room list
    question: How do I remove a workspace from a room list?
  - id: placeAsRoomList.workspace_ListCheckIn
    intent: List check-ins for a workspace
    question: Which calendar events have checked in to a workspace?
  - id: placeAsRoomList.workspace_CreateCheckIn
    intent: Check in a calendar event to a workspace
    question: How do I record that a calendar event checked in to a workspace?
  - id: placeAsRoomList.workspace_GetCheckIn
    intent: Get a check-in for a workspace
    question: Has a particular calendar event checked in to a workspace?
  phrasing_ops: 12
  slug: microsoft-365-places-workspace-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.driveItem API from Microsoft 365 — 8 operation(s) for shares.driveitem.
  name: Microsoft 365 Shares.drive Item API
  phrasing_intents:
  - id: share_GetDriveItem
    intent: Get a file from a sharing link
    question: Can I fetch the file behind a sharing link using its sharedDriveItem id?
  - id: share_GetDriveItemContent
    intent: Download a file from a sharing link
    question: How do I download the file a sharing link points to?
  - id: share_SetDriveItemContent
    intent: Replace a file on a sharing link
    question: Can I overwrite the file a sharing link points to?
  - id: share_DeleteDriveItemContent
    intent: Delete a file on a sharing link
    question: Can I delete the file a sharing link points to?
  - id: share_ListItem
    intent: List files in a sharing link
    question: What files are in a sharing link?
  - id: share_GetItem
    intent: Get one file from a sharing link
    question: Can I fetch a single file inside a sharing link?
  - id: share_GetItemsContent
    intent: Download one file from a sharing link
    question: How do I download a specific file inside a sharing link?
  - id: share_SetItemsContent
    intent: Replace one file in a sharing link
    question: Can I overwrite a single file inside a sharing link?
  phrasing_ops: 14
  slug: microsoft-365-shares-driveitem-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.list API from Microsoft 365 — 83 operation(s) for shares.list.
  name: Microsoft 365 Shares.list API
  phrasing_intents:
  - id: share_GetList
    intent: Get the list behind a shared item
    question: How do I read the SharePoint list that a shared item points to?
  - id: share_UpdateList
    intent: Rename or change a shared item's list
    question: How do I rename the list behind a shared item?
  - id: share_DeleteList
    intent: Delete the list behind a shared item
    question: How do I remove the list from a shared item?
  - id: share.list_ListColumn
    intent: List columns of a shared item's list
    question: What columns exist in the list behind a shared item?
  - id: share.list_CreateColumn
    intent: Add a column to a shared item's list
    question: How do I add a new column to a list behind a shared item?
  - id: share.list_GetColumn
    intent: Get one column of a shared item's list
    question: How do I read a single column definition from a shared item's list?
  - id: share.list_UpdateColumn
    intent: Rename or change a column in a shared item's list
    question: How do I rename a column in a list behind a shared item?
  - id: share.list_DeleteColumn
    intent: Delete a column from a shared item's list
    question: How do I remove a column from a list behind a shared item?
  phrasing_ops: 130
  slug: microsoft-365-shares-list-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.listItem API from Microsoft 365 — 30 operation(s) for shares.listitem.
  name: Microsoft 365 Shares.list Item API
  phrasing_intents:
  - id: share_GetListItem
    intent: Get the list item behind a shared link
    question: How do I read the SharePoint list item behind a shared link?
  - id: share_UpdateListItem
    intent: Update a list item behind a shared link
    question: How do I change the fields of a list item in a shared link?
  - id: share_DeleteListItem
    intent: Delete a list item behind a shared link
    question: How do I remove the list item from a shared link?
  - id: share.listItem_GetAnalytic
    intent: Get view analytics for a shared list item
    question: How many times has a shared list item been viewed?
  - id: share.listItem_GetCreatedGraphBPreUser
    intent: Get who created a shared list item
    question: Who created the list item behind a shared link?
  - id: share.listItem.createdGraphBPreUser_GetMailboxSetting
    intent: Get mailbox settings of the creator of a shared item
    question: What mailbox settings does the creator of a shared item have?
  - id: share.listItem.createdGraphBPreUser_UpdateMailboxSetting
    intent: Update mailbox settings of the creator of a shared item
    question: How do I change the sender's automatic replies setting?
  - id: share.listItem.createdGraphBPreUser_ListServiceProvisioningError
    intent: List provisioning errors for the creator of a shared item
    question: Did the user who made a shared item have a provisioning error?
  phrasing_ops: 51
  slug: microsoft-365-shares-listitem-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.permission API from Microsoft 365 — 2 operation(s) for shares.permission.
  name: Microsoft 365 Shares.permission API
  phrasing_intents:
  - id: share_GetPermission
    intent: Get the sharing link permission
    question: How do I read the permission on a sharing link?
  - id: share_UpdatePermission
    intent: Change a sharing link's roles or expiry
    question: How do I change who has access to a sharing link?
  - id: share_DeletePermission
    intent: Revoke a sharing link permission
    question: How do I revoke a sharing link so it stops working?
  - id: share.permission_grant
    intent: Grant access to a sharing link
    question: How do I give someone access to a sharing link?
  phrasing_ops: 4
  slug: microsoft-365-shares-permission-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.sharedDriveItem API from Microsoft 365 — 3 operation(s) for shares.shareddriveitem.
  name: Microsoft 365 Shares.shared Drive Item API
  phrasing_intents:
  - id: share.sharedDriveItem_ListSharedDriveItem
    intent: List items shared by a sharing link
    question: What files are included in a shared drive item link?
  - id: share.sharedDriveItem_CreateSharedDriveItem
    intent: Share a drive item by link
    question: How do I generate a sharing link for a file?
  - id: share.sharedDriveItem_GetSharedDriveItem
    intent: Get a shared drive item by link
    question: What is the drive item behind a sharing link?
  - id: share.sharedDriveItem_UpdateSharedDriveItem
    intent: Update a shared drive item link
    question: Can I change the permission on an existing sharing link?
  - id: share.sharedDriveItem_DeleteSharedDriveItem
    intent: Remove a shared drive item link
    question: How do I revoke a sharing link to a drive item?
  - id: share_GetCount
    intent: Count items shared by a link
    question: How many items does a sharing link cover?
  phrasing_ops: 6
  slug: microsoft-365-shares-shareddriveitem-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.site API from Microsoft 365 — 1 operation(s) for shares.site.
  name: Microsoft 365 Shares.site API
  phrasing_intents:
  - id: share_GetSite
    intent: Get the site behind a shared item
    question: How do I find the SharePoint site a shared file or folder lives on?
  phrasing_ops: 1
  slug: microsoft-365-shares-site-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The shares.user API from Microsoft 365 — 8 operation(s) for shares.user.
  name: Microsoft 365 Shares.user API
  phrasing_intents:
  - id: share_GetCreatedGraphBPreUser
    intent: Get who created a shared item
    question: Who created the file I was given a link to?
  - id: share.createdGraphBPreUser_GetMailboxSetting
    intent: Get mailbox settings of an item's creator
    question: What locale and time zone does the file's creator use?
  - id: share.createdGraphBPreUser_UpdateMailboxSetting
    intent: Update mailbox settings of an item's creator
    question: Can I change the time zone settings of the person who shared this file?
  - id: share.createdGraphBPreUser_ListServiceProvisioningError
    intent: List provisioning errors for an item's creator
    question: Did the person who shared this file have a provisioning error?
  - id: share.createdGraphBPreUser.ServiceProvisioningError_GetCount
    intent: Count provisioning errors on a shared item
    question: How many service provisioning errors have happened on a shared drive item?
  - id: share_GetLastModifiedGraphBPreUser
    intent: Get who last modified a shared item
    question: Who was the last person to edit the file I was given a link to?
  - id: share.lastModifiedGraphBPreUser_GetMailboxSetting
    intent: Get mailbox settings of an item's last modifier
    question: What locale and time zone does the last editor of the file use?
  - id: share.lastModifiedGraphBPreUser_UpdateMailboxSetting
    intent: Update the mailbox settings of a shared item's owner
    question: How do I change the time zone on the mailbox of the person who last modified a shared item?
  phrasing_ops: 10
  slug: microsoft-365-shares-user-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.channel API from Microsoft 365 — 130 operation(s) for teams.channel.
  name: Microsoft 365 Teams.channel API
  phrasing_intents:
  - id: team_ListAllChannel
    intent: List channels shared with a team
    question: Which channels are shared with a team, not just hosted in it?
  - id: team_GetAllChannel
    intent: Get a channel shared with a team
    question: How do I look up one incoming channel of a team?
  - id: team.allChannel_GetCount
    intent: Count channels shared with a team
    question: How many channels are shared with a team?
  - id: team_ListChannel
    intent: List channels hosted in a team
    question: What channels are hosted in a team?
  - id: team_CreateChannel
    intent: Create a channel in a team
    question: How do I create a new channel in a team?
  - id: team_GetChannel
    intent: Get a channel's properties
    question: What members and settings does a specific channel have?
  - id: team_UpdateChannel
    intent: Rename or update a channel
    question: How do I rename a channel in a team?
  - id: team_DeleteChannel
    intent: Delete a channel from a team
    question: How do I delete a channel from a team?
  phrasing_ops: 195
  slug: microsoft-365-teams-channel-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.conversationMember API from Microsoft 365 — 5 operation(s) for teams.conversationmember.
  name: Microsoft 365 Teams.conversation Member API
  phrasing_intents:
  - id: team_ListMember
    intent: List members of a team
    question: Who are the members of a Teams team?
  - id: team_CreateMember
    intent: Add a member to a team
    question: How do I add a person to a Teams team?
  - id: team_GetMember
    intent: Get a member of a team
    question: What roles does a specific team member have?
  - id: team_UpdateMember
    intent: Change a team member's roles
    question: Can I change a team member's role?
  - id: team_DeleteMember
    intent: Remove a member from a team
    question: How do I remove someone from a Teams team?
  - id: team.member_GetCount
    intent: Count members of a team
    question: How many members does a team have?
  - id: team.member_add
    intent: Add several members to a team at once
    question: Can I add multiple people to a team in one request?
  - id: team.member_remove
    intent: Remove several members from a team at once
    question: Can I remove several people from a team in one request?
  phrasing_ops: 8
  slug: microsoft-365-teams-conversationmember-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.group API from Microsoft 365 — 3 operation(s) for teams.group.
  name: Microsoft 365 Teams.group API
  phrasing_intents:
  - id: team_GetGroup
    intent: Get a team's group object
    question: How do I get the group object behind a Teams team?
  - id: team.group_ListServiceProvisioningError
    intent: List provisioning errors on a team's group
    question: What provisioning errors has a team's group object hit?
  - id: team.group.ServiceProvisioningError_GetCount
    intent: Count a team's group provisioning errors
    question: How many provisioning errors does a team's group object have?
  phrasing_ops: 3
  slug: microsoft-365-teams-group-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.profilePhoto API from Microsoft 365 — 2 operation(s) for teams.profilephoto.
  name: Microsoft 365 Teams.profile Photo API
  phrasing_intents:
  - id: team_GetPhoto
    intent: Get a team's profile photo metadata
    question: What sizes are available for a team's profile photo?
  - id: team_UpdatePhoto
    intent: Update a team's profile photo
    question: How do I change a team's profile photo?
  - id: team_GetPhotoContent
    intent: Download a team's profile photo
    question: How do I download the actual image of a team's profile photo?
  - id: team_SetPhotoContent
    intent: Set a team's profile photo
    question: How do I upload a new profile photo for a team?
  - id: team_DeletePhotoContent
    intent: Remove a team's profile photo
    question: How do I remove a team's profile photo?
  phrasing_ops: 5
  slug: microsoft-365-teams-profilephoto-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.resourceSpecificPermissionGrant API from Microsoft 365 — 3 operation(s) for teams.resourcespecificpermissiongrant.
  name: Microsoft 365 Teams.resource Specific Permission Grant API
  phrasing_intents:
  - id: team_ListPermissionGrant
    intent: List apps with resource-specific access to a team
    question: Which Microsoft Entra apps have been granted resource-specific access to my team?
  - id: team_CreatePermissionGrant
    intent: Grant an app resource-specific access to a team
    question: How do I give a Microsoft Entra app resource-specific access to a team?
  - id: team_GetPermissionGrant
    intent: Get a team's resource-specific permission grant
    question: What permission grant exists for a specific app on my team?
  - id: team_UpdatePermissionGrant
    intent: Change an app's resource-specific access on a team
    question: Can I change the type of resource-specific permission an app has on a team?
  - id: team_DeletePermissionGrant
    intent: Revoke an app's resource-specific access to a team
    question: How do I revoke an app's resource-specific access to a team?
  - id: team.permissionGrant_GetCount
    intent: Count resource-specific permission grants on a team
    question: How many resource-specific permission grants does a team have?
  phrasing_ops: 6
  slug: microsoft-365-teams-resourcespecificpermissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.schedule API from Microsoft 365 — 40 operation(s) for teams.schedule.
  name: Microsoft 365 Teams.schedule API
  slug: microsoft-365-teams-schedule-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.team.Actions API from Microsoft 365 — 5 operation(s) for teams.team.actions.
  name: Microsoft 365 Teams.team.Actions API
  phrasing_intents:
  - id: team_archive
    intent: Archive a team
    question: How do I archive a team so members can no longer edit it?
  - id: team_clone
    intent: Clone a team
    question: How do I make a copy of a team with its tabs?
  - id: team_completeMigration
    intent: Complete a team message migration
    question: How do I finish a team message migration and stop importing more messages?
  - id: team_sendActivityNotification
    intent: Send an activity feed notification
    question: How do I post a notification to a team's activity feed?
  - id: team_unarchive
    intent: Restore an archived team
    question: How do I restore a team that was archived?
  phrasing_ops: 5
  slug: microsoft-365-teams-team-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.team API from Microsoft 365 — 3 operation(s) for teams.team.
  name: Microsoft 365 Teams.team API
  phrasing_intents:
  - id: team_ListTeam
    intent: List Teams in the organization
    question: Which Teams exist in our organization?
  - id: team_CreateTeam
    intent: Create a new Team
    question: How do I create a new Team in Teams?
  - id: team_GetTeam
    intent: Get a Team's details
    question: What are the properties of a specific Team?
  - id: team_UpdateTeam
    intent: Update a Team's properties
    question: How do I rename an existing Team?
  - id: team_DeleteTeam
    intent: Delete a Team
    question: How do I delete a Team?
  - id: team_GetCount
    intent: Count Teams in the organization
    question: How many Teams exist in our organization?
  phrasing_ops: 6
  slug: microsoft-365-teams-team-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.team.Functions API from Microsoft 365 — 1 operation(s) for teams.team.functions.
  name: Microsoft 365 Teams.team.Functions API
  phrasing_intents:
  - id: team_getAllMessage
    intent: List all messages in a team
    question: How do I pull every message from a Teams team?
  phrasing_ops: 1
  slug: microsoft-365-teams-team-functions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.teamsAppInstallation API from Microsoft 365 — 6 operation(s) for teams.teamsappinstallation.
  name: Microsoft 365 Teams.teams App Installation API
  phrasing_intents:
  - id: team_ListInstalledApp
    intent: List apps installed in a team
    question: Which apps are installed in a given team?
  - id: team_CreateInstalledApp
    intent: Install an app in a team
    question: How do I add an app to a team so members can use it?
  - id: team_GetInstalledApp
    intent: Get an app installed in a team
    question: What app is installed in a team at a given installation ID?
  - id: team_UpdateInstalledApp
    intent: Update an app installed in a team
    question: How do I change the permissions of an app already in a team?
  - id: team_DeleteInstalledApp
    intent: Uninstall an app from a team
    question: How do I remove an app from a team?
  - id: team.installedApp_upgrade
    intent: Upgrade an app in a team
    question: How do I upgrade an app that's already installed in a team?
  - id: team.installedApp_GetTeamsApp
    intent: Get the app behind an installation
    question: Which Teams app is installed behind a given installation?
  - id: team.installedApp_GetTeamsAppDefinition
    intent: Get an app's definition behind an installation
    question: What version details does the app behind an installation have?
  phrasing_ops: 9
  slug: microsoft-365-teams-teamsappinstallation-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.teamsAsyncOperation API from Microsoft 365 — 3 operation(s) for teams.teamsasyncoperation.
  name: Microsoft 365 Teams.teams Async Operation API
  phrasing_intents:
  - id: team_ListOperation
    intent: List async operations on a team
    question: What long-running operations are in progress on a team?
  - id: team_CreateOperation
    intent: Start an async operation on a team
    question: How do I start a long-running operation on a team?
  - id: team_GetOperation
    intent: Get an async operation on a team
    question: What status does a specific async operation on a team have?
  - id: team_UpdateOperation
    intent: Update an async operation on a team
    question: Can I change the status of an async operation on a team?
  - id: team_DeleteOperation
    intent: Delete an async operation on a team
    question: Can I remove an async operation from a team?
  - id: team.operation_GetCount
    intent: Count async operations on a team
    question: How many async operations has a team run?
  phrasing_ops: 6
  slug: microsoft-365-teams-teamsasyncoperation-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.teamsTemplate API from Microsoft 365 — 1 operation(s) for teams.teamstemplate.
  name: Microsoft 365 Teams.teams Template API
  phrasing_intents:
  - id: team_GetTemplate
    intent: Get the template a team was created from
    question: Which template was a team created from?
  phrasing_ops: 1
  slug: microsoft-365-teams-teamstemplate-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teams.teamworkTag API from Microsoft 365 — 6 operation(s) for teams.teamworktag.
  name: Microsoft 365 Teams.teamwork Tag API
  phrasing_intents:
  - id: team_ListTag
    intent: List a team's standard tags
    question: What standard tags are defined in my team?
  - id: team_CreateTag
    intent: Create a standard tag in a team
    question: How do I create a standard tag for members of a team?
  - id: team_GetTag
    intent: Get a team's standard tag
    question: What are the properties of one standard tag in a team?
  - id: team_UpdateTag
    intent: Update a team's standard tag
    question: Can I rename a standard tag in a team?
  - id: team_DeleteTag
    intent: Delete a team's standard tag
    question: How do I permanently delete a standard tag from a team?
  - id: team.tag_ListMember
    intent: List members of a team tag
    question: Who are the members of a standard tag in a team?
  - id: team.tag_CreateMember
    intent: Add a member to a team tag
    question: How do I add a user to a standard tag in a team?
  - id: team.tag_GetMember
    intent: Get a member of a team tag
    question: What are the properties of one member of a standard tag?
  phrasing_ops: 12
  slug: microsoft-365-teams-teamworktag-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.deletedChat API from Microsoft 365 — 4 operation(s) for teamwork.deletedchat.
  name: Microsoft 365 Teamwork.deleted Chat API
  phrasing_intents:
  - id: teamwork_ListDeletedChat
    intent: List deleted Teams chats
    question: Which Teams chats were deleted recently?
  - id: teamwork_CreateDeletedChat
    intent: Create a deleted chat record
    question: Can I add a new deleted chat record to the list?
  - id: teamwork_GetDeletedChat
    intent: Get a deleted chat
    question: What are the properties of one deleted chat?
  - id: teamwork_UpdateDeletedChat
    intent: Update a deleted chat record
    question: Can I change the properties of a deleted chat record?
  - id: teamwork_DeleteDeletedChat
    intent: Delete a deleted chat record
    question: Can I remove a deleted chat record from the list?
  - id: teamwork.deletedChat_undoDelete
    intent: Restore a deleted chat
    question: Can I bring a deleted Teams chat back?
  - id: teamwork.deletedChat_GetCount
    intent: Count deleted chats
    question: How many Teams chats have been deleted?
  phrasing_ops: 7
  slug: microsoft-365-teamwork-deletedchat-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.deletedTeam API from Microsoft 365 — 68 operation(s) for teamwork.deletedteam.
  name: Microsoft 365 Teamwork.deleted Team API
  slug: microsoft-365-teamwork-deletedteam-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.teamsAppSettings API from Microsoft 365 — 1 operation(s) for teamwork.teamsappsettings.
  name: Microsoft 365 Teamwork.teams App Settings API
  phrasing_intents:
  - id: teamwork_GetTeamsAppSetting
    intent: Get tenant-wide Teams app settings
    question: What Teams app settings are configured tenant-wide?
  - id: teamwork_UpdateTeamsAppSetting
    intent: Update Teams app settings
    question: How do I allow users to request access to Teams apps?
  - id: teamwork_DeleteTeamsAppSetting
    intent: Reset Teams app settings to defaults
    question: How do I reset Teams app settings to their defaults?
  phrasing_ops: 3
  slug: microsoft-365-teamwork-teamsappsettings-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.teamwork.Actions API from Microsoft 365 — 1 operation(s) for teamwork.teamwork.actions.
  name: Microsoft 365 Teamwork.teamwork.Actions API
  phrasing_intents:
  - id: teamwork_sendActivityNotificationToRecipient
    intent: Send a bulk activity feed notification
    question: How do I notify several users of an activity in Teams at once?
  phrasing_ops: 1
  slug: microsoft-365-teamwork-teamwork-actions-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.teamwork API from Microsoft 365 — 1 operation(s) for teamwork.teamwork.
  name: Microsoft 365 Teamwork.teamwork API
  phrasing_intents:
  - id: teamwork_GetTeamwork
    intent: Get organization teamwork settings
    question: Is Microsoft Teams enabled for our organization?
  - id: teamwork_UpdateTeamwork
    intent: Update organization teamwork settings
    question: How do I turn Teams on for our organization?
  phrasing_ops: 2
  slug: microsoft-365-teamwork-teamwork-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The teamwork.workforceIntegration API from Microsoft 365 — 3 operation(s) for teamwork.workforceintegration.
  name: Microsoft 365 Teamwork.workforce Integration API
  phrasing_intents:
  - id: teamwork_ListWorkforceIntegration
    intent: List workforce integrations
    question: Which workforce integrations are registered for Shifts?
  - id: teamwork_CreateWorkforceIntegration
    intent: Register a workforce integration
    question: How do I register my app as a workforce integration for Shifts?
  - id: teamwork_GetWorkforceIntegration
    intent: Get a workforce integration
    question: What URL and entities does a specific workforce integration use?
  - id: teamwork_UpdateWorkforceIntegration
    intent: Update a workforce integration
    question: Can I change the URL of an existing workforce integration?
  - id: teamwork_DeleteWorkforceIntegration
    intent: Delete a workforce integration
    question: How do I unregister a workforce integration?
  - id: teamwork.workforceIntegration_GetCount
    intent: Count workforce integrations
    question: How many workforce integrations are registered?
  phrasing_ops: 6
  slug: microsoft-365-teamwork-workforceintegration-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.calendar API from Microsoft 365 — 64 operation(s) for users.calendar.
  name: Microsoft 365 Users.calendar API
  slug: microsoft-365-users-calendar-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.calendarGroup API from Microsoft 365 — 36 operation(s) for users.calendargroup.
  name: Microsoft 365 Users.calendar Group API
  phrasing_intents:
  - id: user_ListCalendarGroup
    intent: List a user's calendar groups
    question: What calendar groups does a user have?
  - id: user_CreateCalendarGroup
    intent: Create a calendar group
    question: How do I group calendars together for a user?
  - id: user_GetCalendarGroup
    intent: Get a calendar group
    question: What calendars are in a particular calendar group?
  - id: user_UpdateCalendarGroup
    intent: Rename a calendar group
    question: Can I rename an existing calendar group?
  - id: user_DeleteCalendarGroup
    intent: Delete a calendar group
    question: How do I remove a calendar group?
  - id: user.calendarGroup_ListCalendar
    intent: List calendars in a calendar group
    question: Which calendars are in a calendar group?
  - id: user.calendarGroup_CreateCalendar
    intent: Create a calendar in a calendar group
    question: How do I create a new calendar inside a user's calendar group?
  - id: user.calendarGroup_GetCalendar
    intent: Get a calendar in a group
    question: What are the details of one calendar in a group?
  phrasing_ops: 53
  slug: microsoft-365-users-calendargroup-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.chat API from Microsoft 365 — 82 operation(s) for users.chat.
  name: Microsoft 365 Users.chat API
  phrasing_intents:
  - id: user_ListChat
    intent: List chats a user belongs to
    question: Which Teams chats is a given user a member of?
  - id: user_CreateChat
    intent: Create a new chat
    question: How do I start a new chat between several people?
  - id: user_GetChat
    intent: Get a chat
    question: What are the details of one specific chat?
  - id: user_UpdateChat
    intent: Update a chat
    question: How do I rename an existing chat?
  - id: user_DeleteChat
    intent: Delete a chat
    question: How do I delete a Teams chat?
  - id: user.chat_ListInstalledApp
    intent: List apps installed in a chat
    question: Which apps are installed in a chat?
  - id: user.chat_CreateInstalledApp
    intent: Install an app in a chat
    question: How do I add an app to a chat?
  - id: user.chat_GetInstalledApp
    intent: Get an installed app in a chat
    question: What app is installed at a given installation ID in a chat?
  phrasing_ops: 134
  slug: microsoft-365-users-chat-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.directoryObject API from Microsoft 365 — 84 operation(s) for users.directoryobject.
  name: Microsoft 365 Users.directory Object API
  phrasing_intents:
  - id: user_ListCreatedObject
    intent: List directory objects a user created
    question: Which service principals and other directory objects has a given user created?
  - id: user_GetCreatedObject
    intent: Get one directory object a user created
    question: How do I look up a single directory object a user created?
  - id: user_GetCreatedObjectAsServicePrincipal
    intent: Get a created object as a service principal
    question: Can I read a directory object a user created as a service principal?
  - id: user.createdObject_GetCount
    intent: Count directory objects a user created
    question: How many directory objects has a user created?
  - id: user_ListCreatedObjectAsServicePrincipal
    intent: List service principals a user created
    question: Which service principals has a given user created?
  - id: user.CreatedObject_GetCountAsServicePrincipal
    intent: Count service principals a user created
    question: How many service principals has a user created?
  - id: user_ListDirectReport
    intent: List a user's direct reports
    question: Who reports directly to a given user?
  - id: user_GetDirectReport
    intent: Get one direct report
    question: How do I look up a single direct report of a user?
  phrasing_ops: 88
  slug: microsoft-365-users-directoryobject-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.drive API from Microsoft 365 — 296 operation(s) for users.drive.
  name: Microsoft 365 Users.drive API
  slug: microsoft-365-users-drive-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.event API from Microsoft 365 — 24 operation(s) for users.event.
  name: Microsoft 365 Users.event API
  phrasing_intents:
  - id: user_ListCalendarView
    intent: List a user's calendar events in a time range
    question: How do I get all the events in a user's calendar for a given date range?
  - id: user.calendarView_delta
    intent: Sync a user's calendar events incrementally
    question: How do I sync a user's calendar events incrementally instead of downloading them all again?
  - id: user_ListEvent
    intent: List a user's events
    question: What events are on a user's calendar?
  - id: user_CreateEvent
    intent: Create an event on a user's calendar
    question: How do I add a meeting to a user's calendar?
  - id: user_GetEvent
    intent: Get an event on a user's calendar
    question: How do I read one event from a user's calendar?
  - id: user_UpdateEvent
    intent: Update an event on a user's calendar
    question: How do I change the time or attendees of an existing event?
  - id: user_DeleteEvent
    intent: Delete an event from a user's calendar
    question: How do I remove an event from a user's calendar?
  - id: user.event_ListAttachment
    intent: List attachments on an event
    question: What attachments are attached to an event?
  phrasing_ops: 32
  slug: microsoft-365-users-event-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.extension API from Microsoft 365 — 3 operation(s) for users.extension.
  name: Microsoft 365 Users.extension API
  phrasing_intents:
  - id: user_ListExtension
    intent: List a user's open extensions
    question: Which custom open extensions are defined on a user?
  - id: user_CreateExtension
    intent: Create an open extension on a user
    question: How do I add a custom extension to a user?
  - id: user_GetExtension
    intent: Get one extension on a user
    question: What does a specific extension on a user contain?
  - id: user_UpdateExtension
    intent: Update an extension on a user
    question: Can I change the values of an existing extension on a user?
  - id: user_DeleteExtension
    intent: Delete an extension from a user
    question: How do I remove a custom extension from a user?
  - id: user.extension_GetCount
    intent: Count a user's extensions
    question: How many open extensions does a user have?
  phrasing_ops: 6
  slug: microsoft-365-users-extension-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.inferenceClassification API from Microsoft 365 — 4 operation(s) for users.inferenceclassification.
  name: Microsoft 365 Users.inference Classification API
  phrasing_intents:
  - id: user_GetInferenceClassification
    intent: Get a user's inbox relevance classification
    question: How does Outlook decide which messages are focused versus other?
  - id: user_UpdateInferenceClassification
    intent: Set a user's inbox relevance classification
    question: Can I change how a user's inbox relevance classification is computed?
  - id: user.inferenceClassification_ListOverride
    intent: List a user's sender overrides
    question: Which senders are always classified as focused or other for a user?
  - id: user.inferenceClassification_CreateOverride
    intent: Add a sender override
    question: How do I make messages from a specific sender always go to focused?
  - id: user.inferenceClassification_GetOverride
    intent: Get one sender override
    question: What sender and classification does a single override have?
  - id: user.inferenceClassification_UpdateOverride
    intent: Change a sender override
    question: Can I change the sender or classification of an existing override?
  - id: user.inferenceClassification_DeleteOverride
    intent: Delete an inference classification override
    question: How do I remove a mail classification override for a user?
  - id: user.inferenceClassification.override_GetCount
    intent: Count a user's sender overrides
    question: How many sender overrides does a user have?
  phrasing_ops: 8
  slug: microsoft-365-users-inferenceclassification-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.itemInsights API from Microsoft 365 — 14 operation(s) for users.iteminsights.
  name: Microsoft 365 Users.item Insights API
  phrasing_intents:
  - id: user_GetInsight
    intent: List a user's insights
    question: What insights does the platform have about a user's activity?
  - id: user_UpdateInsight
    intent: Update a user's insights
    question: Can I update the insights calculated for a user?
  - id: user_DeleteInsight
    intent: Delete a user's insights
    question: Can I clear the insights calculated for a user?
  - id: user.insight_ListShared
    intent: List documents shared with or by a user
    question: Which documents has a user shared with others?
  - id: user.insight_CreateShared
    intent: Record a document shared by a user
    question: Can I add a document a user shared to their insights?
  - id: user.insight_GetShared
    intent: Get one shared document insight
    question: Can I look up a single shared document insight for a user?
  - id: user.insight_UpdateShared
    intent: Update a shared document insight
    question: Can I change the sharing method recorded for a shared item?
  - id: user.insight_DeleteShared
    intent: Delete a shared document insight
    question: Can I remove a shared document insight from a user?
  phrasing_ops: 25
  slug: microsoft-365-users-iteminsights-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.licenseDetails API from Microsoft 365 — 4 operation(s) for users.licensedetails.
  name: Microsoft 365 Users.license Details API
  phrasing_intents:
  - id: user_ListLicenseDetail
    intent: List a user's license details
    question: Which Microsoft 365 licenses are assigned to a given user?
  - id: user_CreateLicenseDetail
    intent: Assign a license to a user
    question: How do I assign a new license to a user?
  - id: user_GetLicenseDetail
    intent: Get one license detail of a user
    question: What service plans are included in a specific license detail of a user?
  - id: user_UpdateLicenseDetail
    intent: Update a user's license detail
    question: Can I change the service plans on an existing license detail?
  - id: user_DeleteLicenseDetail
    intent: Remove a license detail from a user
    question: How do I remove a license detail from a user?
  - id: user.licenseDetail_GetCount
    intent: Count a user's license details
    question: How many license details does a user have?
  - id: user.licenseDetail_getTeamsLicensingDetail
    intent: Check a user's Teams license status
    question: Is a user licensed for Microsoft Teams?
  phrasing_ops: 7
  slug: microsoft-365-users-licensedetails-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.mailboxSettings API from Microsoft 365 — 1 operation(s) for users.mailboxsettings.
  name: Microsoft 365 Users.mailbox Settings API
  phrasing_intents:
  - id: user_GetMailboxSetting
    intent: Get a user's mailbox settings
    question: What time zone and language are set on a user's mailbox?
  - id: user_UpdateMailboxSetting
    intent: Update a user's mailbox settings
    question: How do I change a user's mailbox time zone?
  phrasing_ops: 2
  slug: microsoft-365-users-mailboxsettings-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.mailFolder API from Microsoft 365 — 64 operation(s) for users.mailfolder.
  name: Microsoft 365 Users.mail Folder API
  slug: microsoft-365-users-mailfolder-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.message API from Microsoft 365 — 22 operation(s) for users.message.
  name: Microsoft 365 Users.message API
  phrasing_intents:
  - id: user_ListMessage
    intent: List a user's messages
    question: How do I read all the emails in a user's mailbox?
  - id: user_CreateMessage
    intent: Send an email to a user
    question: How do I send an email to a specific user's mailbox?
  - id: user_GetMessage
    intent: Get one message from a user's mailbox
    question: How do I read a single email from a user's mailbox?
  - id: user_UpdateMessage
    intent: Update a message in a user's mailbox
    question: How do I mark an email as read or unread for a user?
  - id: user_DeleteMessage
    intent: Delete a message from a user's mailbox
    question: How do I delete an email from a user's mailbox?
  - id: user_GetMessagesContent
    intent: Download a message's content
    question: How do I download the raw content of an email?
  - id: user_SetMessagesContent
    intent: Replace a message's content
    question: How do I replace the content of an email in a user's mailbox?
  - id: user_DeleteMessagesContent
    intent: Delete a message's content
    question: How do I clear the content of an email without deleting the message?
  phrasing_ops: 32
  slug: microsoft-365-users-message-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.oAuth2PermissionGrant API from Microsoft 365 — 3 operation(s) for users.oauth2permissiongrant.
  name: Microsoft 365 Users.o Auth2 Permission Grant API
  phrasing_intents:
  - id: user_ListOauth2PermissionGrant
    intent: List a user's delegated permission grants
    question: Which client apps has a user granted delegated permissions to?
  - id: user_GetOauth2PermissionGrant
    intent: Get one of a user's permission grants
    question: What permissions does a specific grant give a client app for a user?
  - id: user.oauth2PermissionGrant_GetCount
    intent: Count a user's permission grants
    question: How many delegated permission grants does a user have?
  phrasing_ops: 3
  slug: microsoft-365-users-oauth2permissiongrant-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.onPremisesSyncBehavior API from Microsoft 365 — 1 operation(s) for users.onpremisessyncbehavior.
  name: Microsoft 365 Users.on Premises Sync Behavior API
  phrasing_intents:
  - id: user_GetOnPremisesSyncBehavior
    intent: Get a user's on-premises sync behavior
    question: What is the on-premises sync behavior of a user?
  - id: user_UpdateOnPremisesSyncBehavior
    intent: Set whether a user is cloud-managed
    question: Can I mark a user as cloud-managed so on-premises changes stop syncing?
  - id: user_DeleteOnPremisesSyncBehavior
    intent: Reset a user's on-premises sync behavior
    question: How do I reset a user's on-premises sync behavior to default?
  phrasing_ops: 3
  slug: microsoft-365-users-onpremisessyncbehavior-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.outlookUser API from Microsoft 365 — 7 operation(s) for users.outlookuser.
  name: Microsoft 365 Users.outlook User API
  phrasing_intents:
  - id: user_GetOutlook
    intent: Get a user's Outlook profile
    question: How do I get the Outlook profile for a user?
  - id: user.outlook_ListMasterCategory
    intent: List a user's Outlook categories
    question: What categories are defined in a user's mailbox?
  - id: user.outlook_CreateMasterCategory
    intent: Create an Outlook category
    question: How do I create a new category in a user's mailbox?
  - id: user.outlook_GetMasterCategory
    intent: Get one Outlook category
    question: What color and name does a specific Outlook category have?
  - id: user.outlook_UpdateMasterCategory
    intent: Rename or recolor an Outlook category
    question: Can I change the name of an existing Outlook category?
  - id: user.outlook_DeleteMasterCategory
    intent: Delete an Outlook category
    question: How do I remove a category from a user's mailbox?
  - id: user.outlook.masterCategory_GetCount
    intent: Count a user's Outlook categories
    question: How many categories does a user have in their mailbox?
  - id: user.outlook_supportedLanguage
    intent: List languages supported by a user's mailbox
    question: Which languages can a user's mailbox server support?
  phrasing_ops: 10
  slug: microsoft-365-users-outlookuser-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.profilePhoto API from Microsoft 365 — 5 operation(s) for users.profilephoto.
  name: Microsoft 365 Users.profile Photo API
  phrasing_intents:
  - id: user_GetPhoto
    intent: Get a user's profile photo
    question: How do I fetch a user's profile photo?
  - id: user_UpdatePhoto
    intent: Update a user's profile photo
    question: How do I update a user's profile photo?
  - id: user_DeletePhoto
    intent: Remove a user's profile photo
    question: How do I remove a user's profile photo?
  - id: user_GetPhotoContent
    intent: Download a user's profile photo
    question: How do I download the raw image of a user's profile photo?
  - id: user_SetPhotoContent
    intent: Upload a user's profile photo
    question: How do I upload a new profile photo for a user?
  - id: user_DeletePhotoContent
    intent: Clear a user's profile photo media
    question: How do I clear the media content of a user's profile photo?
  - id: user_ListPhoto
    intent: List a user's profile photos
    question: What profile photos exist for a user?
  - id: getUsersByUserIdPhotosByProfilePhotoId
    intent: Get one of a user's profile photos
    question: How do I fetch a specific profile photo of a user?
  phrasing_ops: 11
  slug: microsoft-365-users-profilephoto-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.team API from Microsoft 365 — 208 operation(s) for users.team.
  name: Microsoft 365 Users.team API
  phrasing_intents:
  - id: user_ListJoinedTeam
    intent: List the Teams a user belongs to
    question: Which Teams has a given user joined?
  - id: user_CreateJoinedTeam
    intent: Join a user to a Team
    question: How do I add a user to a Team they aren't in yet?
  - id: user_GetJoinedTeam
    intent: Get a Team a user belongs to
    question: What are the details of one Team a user belongs to?
  - id: user_UpdateJoinedTeam
    intent: Update a user's joined Team
    question: Can I rename a Team a user belongs to?
  - id: user_DeleteJoinedTeam
    intent: Leave a Team a user belongs to
    question: How do I remove a user from a Team they belong to?
  - id: user.joinedTeam_ListAllChannel
    intent: List incoming channels of a joined Team
    question: Which incoming channels does a joined Team have?
  - id: user.joinedTeam_GetAllChannel
    intent: Get an incoming channel of a joined Team
    question: What are the details of one incoming channel in a joined Team?
  - id: user.joinedTeam.allChannel_GetCount
    intent: Count incoming channels of a joined Team
    question: How many incoming channels does a joined Team have?
  phrasing_ops: 332
  slug: microsoft-365-users-team-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.todo API from Microsoft 365 — 30 operation(s) for users.todo.
  name: Microsoft 365 Users.todo API
  slug: microsoft-365-users-todo-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.user API from Microsoft 365 — 4 operation(s) for users.user.
  name: Microsoft 365 Users.user API
  phrasing_intents:
  - id: user_ListUser
    intent: List users in the directory
    question: How do I list all users in my Microsoft Entra tenant?
  - id: user_CreateUser
    intent: Create a new user
    question: How do I add a new employee user to the directory?
  - id: user_GetUser
    intent: Get a user's profile
    question: How do I look up one user's profile by ID?
  - id: user_UpdateUser
    intent: Update a user's profile
    question: How do I change a user's job title or department?
  - id: user_DeleteUser
    intent: Delete a user
    question: How do I remove a user from the directory?
  - id: user_GetUserGraphBPreUserPrincipalName
    intent: Get a user by user principal name
    question: How do I look up a user when I only have their email address?
  - id: user_UpdateUserGraphBPreUserPrincipalName
    intent: Update a user identified by user principal name
    question: How do I change a user's display name or job title when I only know their sign-in name?
  - id: user_DeleteUserGraphBPreUserPrincipalName
    intent: Delete a user account
    question: Can I remove a user from my tenant and recover them within 30 days?
  phrasing_ops: 9
  slug: microsoft-365-users-user-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.userSettings API from Microsoft 365 — 24 operation(s) for users.usersettings.
  name: Microsoft 365 Users.user Settings API
  phrasing_intents:
  - id: user_GetSetting
    intent: Get a user's settings
    question: What settings are stored for a user in Microsoft 365?
  - id: user_UpdateSetting
    intent: Update a user's settings
    question: How do I change a user's settings?
  - id: user_DeleteSetting
    intent: Delete a user's settings
    question: How do I clear all settings for a user?
  - id: user.setting_GetExchange
    intent: List a user's Exchange mailboxes
    question: Which Exchange mailboxes belong to a user?
  - id: user.setting_GetItemInsight
    intent: Get a user's item insights settings
    question: How do I see a user's meeting hour insights settings?
  - id: user.setting_UpdateItemInsight
    intent: Update a user's item insights settings
    question: How do I turn on item insights for a user?
  - id: user.setting_DeleteItemInsight
    intent: Delete a user's item insights settings
    question: How do I reset a user's item insights settings?
  - id: user.setting_GetShiftPreference
    intent: Get a user's shift preferences
    question: What shift preferences does a user have?
  phrasing_ops: 50
  slug: microsoft-365-users-usersettings-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.userTeamwork API from Microsoft 365 — 15 operation(s) for users.userteamwork.
  name: Microsoft 365 Users.user Teamwork API
  phrasing_intents:
  - id: user_GetTeamwork
    intent: Get a user's Teams region and locale
    question: Which Microsoft Teams region and locale is set for a user?
  - id: user_UpdateTeamwork
    intent: Set a user's Teams region and locale
    question: How do I change the Teams region a user is in?
  - id: user_DeleteTeamwork
    intent: Reset a user's Teams region and locale
    question: How do I clear a user's Teams region and locale settings?
  - id: user.teamwork_ListAssociatedTeam
    intent: List a user's associated Teams
    question: Which Teams is a user associated with?
  - id: user.teamwork_CreateAssociatedTeam
    intent: Associate a user with a Teams team
    question: How do I associate a user with a Teams team?
  - id: user.teamwork_GetAssociatedTeam
    intent: Get one associated team of a user
    question: What are the details of one Teams team a user is associated with?
  - id: user.teamwork_UpdateAssociatedTeam
    intent: Update a user's associated team
    question: Can I edit the details of a Teams team a user is associated with?
  - id: user.teamwork_DeleteAssociatedTeam
    intent: Remove a user from a Teams team
    question: How do I remove a user from a Teams team?
  phrasing_ops: 23
  slug: microsoft-365-users-userteamwork-api
artifact_total: 215
collections:
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar API
  slug: open-microsoft-365-calendar-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Files API
  slug: open-microsoft-365-files-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Groups API
  slug: open-microsoft-365-groups-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Mail API
  slug: open-microsoft-365-mail-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Me API
  slug: open-microsoft-365-me-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Teams API
  slug: open-microsoft-365-teams-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API) Calendar Users API
  slug: open-microsoft-365-users-api
- collection_type: open
  name: Microsoft 365 (Microsoft Graph API)
  slug: open-microsoft-365
common:
- group: build
  href: https://artifacts.apis.io/microsoft-365/cli/microsoft-365-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-365-cli.yml
- group: start
  href: https://artifacts.apis.io/microsoft-365/sandbox/microsoft-365-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/microsoft-365-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-365/rate-limits/microsoft-365-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-365-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/rules/microsoft-365-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-365-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/json-ld/microsoft-365-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-365-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-365/vocabulary/microsoft-365-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-365-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-365/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/data-model/microsoft-365-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-365-data-model.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/conventions/microsoft-365-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-365-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-365/lifecycle/microsoft-365-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-365-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/errors/microsoft-365-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-365-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-365/conformance/microsoft-365-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-365-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-365/llms/microsoft-365-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-365-llms.txt
- group: build
  href: https://artifacts.apis.io/microsoft-365/mcp/microsoft-365-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/microsoft-365-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/well-known/microsoft-365-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-365-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-365/well-known/microsoft-365-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-365-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365/hosts/microsoft-365-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-365-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-365/integrations/microsoft-365-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-365-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365/vendors/microsoft-365-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-365-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-365/packages/microsoft-365-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-365-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://techcommunity.microsoft.com/category/azure/blog/analyticsonazure
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: commercial
  href: https://artifacts.apis.io/microsoft-365/plans/microsoft-365-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-365-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365/capabilities/microsoft-365-capability-edges.yml
  title: Microsoft 365 Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-365-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-365/agentic-access/microsoft-365-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-365-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/security/microsoft-365-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-365-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/security/microsoft-365-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-365-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/security/microsoft-365-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-365-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/authentication/microsoft-365-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-365-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-365/scopes/microsoft-365-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-365-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/microsoft-365
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/microsoft-365
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/microsoft-365
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/graph
- group: start
  title: ''
  type: Signup
  url: https://www.microsoft.com/microsoft-365/business/compare-all-plans
- group: commercial
  title: ''
  type: Pricing
  url: https://www.microsoft.com/microsoft-365/business/compare-all-plans
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/auth-concepts
- group: operate
  title: ''
  type: StatusPage
  url: https://admin.microsoft.com/servicestatus
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://learn.microsoft.com/en-us/graph/api/overview
- group: operate
  title: ''
  type: Roadmap
  url: https://www.microsoft.com/en-us/microsoft-365/roadmap
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  href: https://artifacts.apis.io/microsoft-365/terms/microsoft-365-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-365-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-365/deprecation/microsoft-365-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-365-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365/compliance/microsoft-365-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-365-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft-365/eligibility/microsoft-365-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-365-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-365/ai-preferences/microsoft-365-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-365-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-365/data-license/microsoft-365-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-365-data-license.yml
created: '2026-05-11'
description: Microsoft 365 is Microsoft's productivity and collaboration suite, including Word, Excel, PowerPoint, Outlook, Teams, OneDrive, SharePoint, and OneNote, along with identity, security, and device management services. Developers access Microsoft 365 data and intelligence programmatically through Microsoft Graph, a unified REST API that exposes users, mail, calendar, files, Teams messages, sites, devices, and more across the Microsoft cloud.
finops:
- has_sources: true
  method: derived
  name: Microsoft 365 Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-365-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-365.png
json_schemas:
- name: actionResultPart
  property_count: 1
  slug: microsoft-365-microsoft-graph-action-result-part
- name: microsoft.graph.application
  property_count: 53
  slug: microsoft-365-microsoft-graph-application
- name: assignedLicense
  property_count: 2
  slug: microsoft-365-microsoft-graph-assigned-license
- name: attachmentItem
  property_count: 6
  slug: microsoft-365-microsoft-graph-attachment-item
- name: microsoft.graph.attachment
  property_count: 6
  slug: microsoft-365-microsoft-graph-attachment
- name: microsoft.graph.building
  property_count: 14
  slug: microsoft-365-microsoft-graph-building
- name: microsoft.graph.calendarPermission
  property_count: 6
  slug: microsoft-365-microsoft-graph-calendar-permission
- name: microsoft.graph.calendar
  property_count: 19
  slug: microsoft-365-microsoft-graph-calendar
- name: microsoft.graph.channel
  property_count: 21
  slug: microsoft-365-microsoft-graph-channel
- name: microsoft.graph.chatMessageHostedContent
  property_count: 3
  slug: microsoft-365-microsoft-graph-chat-message-hosted-content
- name: microsoft.graph.chatMessageInfo
  property_count: 7
  slug: microsoft-365-microsoft-graph-chat-message-info
- name: microsoft.graph.chatMessage
  property_count: 25
  slug: microsoft-365-microsoft-graph-chat-message
- name: microsoft.graph.chat
  property_count: 20
  slug: microsoft-365-microsoft-graph-chat
- name: checkInClaim
  property_count: 3
  slug: microsoft-365-microsoft-graph-check-in-claim
- name: clonableTeamParts
  property_count: 0
  slug: microsoft-365-microsoft-graph-clonable-team-parts
- name: microsoft.graph.columnDefinition
  property_count: 33
  slug: microsoft-365-microsoft-graph-column-definition
- name: microsoft.graph.contentType
  property_count: 20
  slug: microsoft-365-microsoft-graph-content-type
- name: microsoft.graph.conversationMember
  property_count: 4
  slug: microsoft-365-microsoft-graph-conversation-member
- name: microsoft.graph.conversation
  property_count: 7
  slug: microsoft-365-microsoft-graph-conversation
- name: microsoft.graph.conversationThread
  property_count: 10
  slug: microsoft-365-microsoft-graph-conversation-thread
- name: dateTimeTimeZone
  property_count: 2
  slug: microsoft-365-microsoft-graph-date-time-time-zone
- name: microsoft.graph.deletedChat
  property_count: 1
  slug: microsoft-365-microsoft-graph-deleted-chat
- name: microsoft.graph.desk
  property_count: 16
  slug: microsoft-365-microsoft-graph-desk
- name: microsoft.graph.device
  property_count: 37
  slug: microsoft-365-microsoft-graph-device
- name: microsoft.graph.directoryObject
  property_count: 2
  slug: microsoft-365-microsoft-graph-directory-object
- name: microsoft.graph.documentSetVersion
  property_count: 10
  slug: microsoft-365-microsoft-graph-document-set-version
- name: microsoft.graph.driveItem
  property_count: 45
  slug: microsoft-365-microsoft-graph-drive-item
- name: driveRecipient
  property_count: 3
  slug: microsoft-365-microsoft-graph-drive-recipient
- name: microsoft.graph.drive
  property_count: 23
  slug: microsoft-365-microsoft-graph-drive
- name: microsoft.graph.event
  property_count: 49
  slug: microsoft-365-microsoft-graph-event
- name: microsoft.graph.extensionProperty
  property_count: 8
  slug: microsoft-365-microsoft-graph-extension-property
- name: microsoft.graph.extension
  property_count: 1
  slug: microsoft-365-microsoft-graph-extension
- name: microsoft.graph.groupLifecyclePolicy
  property_count: 4
  slug: microsoft-365-microsoft-graph-group-lifecycle-policy
- name: microsoft.graph.group
  property_count: 81
  slug: microsoft-365-microsoft-graph-group
- name: microsoft.graph.groupSetting
  property_count: 4
  slug: microsoft-365-microsoft-graph-group-setting
- name: microsoft.graph.groupSettingTemplate
  property_count: 5
  slug: microsoft-365-microsoft-graph-group-setting-template
- name: microsoft.graph.itemActivityStat
  property_count: 11
  slug: microsoft-365-microsoft-graph-item-activity-stat
- name: itemBody
  property_count: 2
  slug: microsoft-365-microsoft-graph-item-body
- name: itemReference
  property_count: 8
  slug: microsoft-365-microsoft-graph-item-reference
- name: keyValuePair
  property_count: 2
  slug: microsoft-365-microsoft-graph-key-value-pair
- name: microsoft.graph.levelMap
  property_count: 6
  slug: microsoft-365-microsoft-graph-level-map
- name: microsoft.graph.listItem
  property_count: 21
  slug: microsoft-365-microsoft-graph-list-item
- name: microsoft.graph.mailFolder
  property_count: 12
  slug: microsoft-365-microsoft-graph-mail-folder
- name: mailboxSettings
  property_count: 9
  slug: microsoft-365-microsoft-graph-mailbox-settings
- name: microsoft.graph.messageRule
  property_count: 9
  slug: microsoft-365-microsoft-graph-message-rule
- name: microsoft.graph.message
  property_count: 35
  slug: microsoft-365-microsoft-graph-message
- name: microsoft.graph.offerShiftRequest
  property_count: 17
  slug: microsoft-365-microsoft-graph-offer-shift-request
- name: microsoft.graph.onPremisesSyncBehavior
  property_count: 2
  slug: microsoft-365-microsoft-graph-on-premises-sync-behavior
- name: microsoft.graph.orgContact
  property_count: 22
  slug: microsoft-365-microsoft-graph-org-contact
- name: microsoft.graph.permission
  property_count: 12
  slug: microsoft-365-microsoft-graph-permission
- name: microsoft.graph.pinnedChatMessageInfo
  property_count: 2
  slug: microsoft-365-microsoft-graph-pinned-chat-message-info
- name: microsoft.graph.place
  property_count: 11
  slug: microsoft-365-microsoft-graph-place
- name: microsoft.graph.post
  property_count: 18
  slug: microsoft-365-microsoft-graph-post
- name: microsoft.graph.profilePhoto
  property_count: 3
  slug: microsoft-365-microsoft-graph-profile-photo
- name: recipient
  property_count: 1
  slug: microsoft-365-microsoft-graph-recipient
- name: microsoft.graph.resourceSpecificPermissionGrant
  property_count: 7
  slug: microsoft-365-microsoft-graph-resource-specific-permission-grant
- name: microsoft.graph.roomList
  property_count: 14
  slug: microsoft-365-microsoft-graph-room-list
- name: microsoft.graph.room
  property_count: 22
  slug: microsoft-365-microsoft-graph-room
- name: scheduleInformation
  property_count: 5
  slug: microsoft-365-microsoft-graph-schedule-information
- name: microsoft.graph.schedule
  property_count: 25
  slug: microsoft-365-microsoft-graph-schedule
- name: microsoft.graph.schedulingGroup
  property_count: 9
  slug: microsoft-365-microsoft-graph-scheduling-group
- name: microsoft.graph.servicePrincipal
  property_count: 56
  slug: microsoft-365-microsoft-graph-service-principal
- name: microsoft.graph.sharedDriveItem
  property_count: 20
  slug: microsoft-365-microsoft-graph-shared-drive-item
- name: microsoft.graph.site
  property_count: 33
  slug: microsoft-365-microsoft-graph-site
- name: microsoft.graph.subscription
  property_count: 15
  slug: microsoft-365-microsoft-graph-subscription
- name: microsoft.graph.targetedChatMessage
  property_count: 26
  slug: microsoft-365-microsoft-graph-targeted-chat-message
- name: microsoft.graph.team
  property_count: 30
  slug: microsoft-365-microsoft-graph-team
- name: teamVisibilityType
  property_count: 0
  slug: microsoft-365-microsoft-graph-team-visibility-type
- name: microsoft.graph.teamsAppDefinition
  property_count: 11
  slug: microsoft-365-microsoft-graph-teams-app-definition
- name: microsoft.graph.teamsAppInstallation
  property_count: 4
  slug: microsoft-365-microsoft-graph-teams-app-installation
- name: teamsAppPermissionSet
  property_count: 1
  slug: microsoft-365-microsoft-graph-teams-app-permission-set
- name: microsoft.graph.teamsApp
  property_count: 5
  slug: microsoft-365-microsoft-graph-teams-app
- name: microsoft.graph.teamsAppSettings
  property_count: 3
  slug: microsoft-365-microsoft-graph-teams-app-settings
- name: microsoft.graph.teamsAsyncOperation
  property_count: 9
  slug: microsoft-365-microsoft-graph-teams-async-operation
- name: microsoft.graph.teamsTab
  property_count: 5
  slug: microsoft-365-microsoft-graph-teams-tab
- name: microsoft.graph.teamsTemplate
  property_count: 1
  slug: microsoft-365-microsoft-graph-teams-template
- name: teamworkActivityTopic
  property_count: 3
  slug: microsoft-365-microsoft-graph-teamwork-activity-topic
- name: microsoft.graph.teamworkBot
  property_count: 1
  slug: microsoft-365-microsoft-graph-teamwork-bot
- name: teamworkNotificationRecipient
  property_count: 0
  slug: microsoft-365-microsoft-graph-teamwork-notification-recipient
- name: microsoft.graph.teamwork
  property_count: 7
  slug: microsoft-365-microsoft-graph-teamwork
- name: microsoft.graph.teamworkTagMember
  property_count: 4
  slug: microsoft-365-microsoft-graph-teamwork-tag-member
- name: microsoft.graph.teamworkTag
  property_count: 7
  slug: microsoft-365-microsoft-graph-teamwork-tag
- name: microsoft.graph.teamworkUserIdentity
  property_count: 3
  slug: microsoft-365-microsoft-graph-teamwork-user-identity
- name: microsoft.graph.timeCard
  property_count: 13
  slug: microsoft-365-microsoft-graph-time-card
- name: microsoft.graph.timeOffReason
  property_count: 9
  slug: microsoft-365-microsoft-graph-time-off-reason
- name: microsoft.graph.timeOffRequest
  property_count: 16
  slug: microsoft-365-microsoft-graph-time-off-request
- name: uploadSession
  property_count: 3
  slug: microsoft-365-microsoft-graph-upload-session
- name: microsoft.graph.user
  property_count: 138
  slug: microsoft-365-microsoft-graph-user
- name: microsoft.graph.workforceIntegration
  property_count: 12
  slug: microsoft-365-microsoft-graph-workforce-integration
- name: microsoft.graph.workspace
  property_count: 16
  slug: microsoft-365-microsoft-graph-workspace
- name: User
  property_count: 7
  slug: microsoft-365-user
jsonld:
- class_count: 120
  name: Microsoft 365 Context
  property_count: 236
  slug: microsoft-365-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.svc.cloud.microsoft requiring OAuth; 3 tools listed.
  name: Microsoft MCP Server for Enterprise
  slug: microsoft-mcp-server-for-enterprise
modified: '2026-11-04'
name: Microsoft 365
nav: Providers
network: true
overview: 'Microsoft 365 publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 103 APIs, including Calendar API, Files API, Groups API, and 100 more. Tagged areas include Productivity, Collaboration, Email, Calendar, and File.


  The Microsoft 365 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft 365''s developer surface includes CLI, sandbox, engineering blog, getting-started guide, authentication, documentation, signup flow, and 48 more developer resources.'
plans:
- name: Microsoft 365 Plans Pricing
  plan_count: 0
  slug: microsoft-365-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Microsoft 365 Rate Limits
  slug: microsoft-365-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Microsoft 365 API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 11
  slug: microsoft-365-rules
scopes:
- name: Microsoft 365 Scopes
  scope_count: 8
  slug: microsoft-365-scopes
  summary_line: 8 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 75.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 68.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.5
  coverage:
    artifact_dirs: 45
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 80.8
    discoverability: 91.7
    operational_transparency: 78.6
  previous_composite: 75.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 100
    mcp: first-party
    skills: derived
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
    score: 33.3
screenshot: https://apis.io/screenshots/microsoft-365/microsoft-365-2026-06-20T185401.png
security:
- kind: authentication
  name: Microsoft 365 Authentication
  slug: microsoft-365-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft 365 Domain Security
  slug: microsoft-365-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft 365 Vulnerability Disclosure
  slug: microsoft-365-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft 365 Trust Center
  slug: microsoft-365-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: read-mailbox
  slug: microsoft-365-read-mailbox
  url: https://artifacts.apis.io/microsoft-365/skills/microsoft-365-read-mailbox.md
slug: microsoft-365
tags:
- Productivity
- Collaboration
- Email
- Calendar
- File
- Identity
- Microsoft
- Microsoft Graph
website: https://www.microsoft.com/microsoft-365
---
