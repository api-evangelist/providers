---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 113
  human_in_the_loop: 0
  name: Zoho Cliq Agentic Access
  operation_count: 155
  slug: zoho-cliq-agentic-access
  summary_line: 155 operations · 113 acting
api_count: 52
apis:
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: The Bots API from Zoho Cliq — 9 operation(s) for bots.
  name: Zoho Cliq Bots API
  phrasing_intents:
  - id: TriggerBotCalls
    intent: Call users with a bot voice alert
    question: How do I send a voice alert to specific users through a bot?
  - id: create_a_new_bot
    intent: Create a bot
    question: How do I create a bot that runs on my own server?
  - id: list_all_bots
    intent: List the bots a user can install
    question: Which bots can I install across my organisation?
  - id: update_an_existing_bot
    intent: Update a bot
    question: How do I change a bot's description or logo?
  - id: get_details_of_a_specific_bot
    intent: Get a bot's details
    question: What is the unique name of a bot?
  - id: delete_a_specific_bot
    intent: Delete a bot
    question: How do I permanently delete a bot?
  - id: send_a_bot_message
    intent: Send a message from a bot
    question: How do I send a message from a bot to a channel?
  - id: send_an_incoming_webhook_message
    intent: Send a message to a bot via its webhook
    question: How do I push a notification into a bot through its incoming webhook URL?
  phrasing_ops: 14
  slug: zoho-cliq-bots-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Chats Module
  name: Zoho Cliq Chats API
  phrasing_intents:
  - id: RetrieveAllDirectChats
    intent: List direct chats
    question: Which direct chats do I have open?
  - id: createChatV3
    intent: Start a direct or group chat
    question: How do I start a one-on-one chat with a colleague?
  - id: bulkUpdateChatsV3
    intent: Mark or clear unread counts across chats
    question: How do I mark several chats as read in one request?
  - id: searchChatsV3
    intent: Search chats by keyword or date
    question: Which chats mention a project name?
  - id: getChatV3
    intent: Get a chat's details
    question: What are the details of a specific chat?
  - id: updateChatV3
    intent: Rename a chat or toggle its history
    question: How do I rename a chat?
  - id: markChatAsUnreadV3
    intent: Mark a chat as unread
    question: How do I mark a chat as unread from a specific message?
  - id: clearChatMessagesV3
    intent: Clear my local chat history
    question: How do I clear the local message history of a chat?
  phrasing_ops: 19
  slug: zoho-cliq-chats-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: DND Settings Module
  name: Zoho Cliq Dndsettings API
  phrasing_intents:
  - id: getDNDPreferences
    intent: Get my Do Not Disturb settings
    question: What quiet hours and days am I currently on?
  - id: updateDNDPreferences
    intent: Set Do Not Disturb quiet hours and days
    question: How do I silence notifications during the night?
  phrasing_ops: 2
  slug: zoho-cliq-dndsettings-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Extensions Module
  name: Zoho Cliq Extensions API
  phrasing_intents:
  - id: install_an_extension
    intent: Install a Cliq extension into an org or teams
    question: How do I install an app extension into my whole organisation?
  - id: update_extension
    intent: Upgrade an installed extension
    question: How do I upgrade a Cliq extension to a newer version?
  - id: add_or_update_extension_proper
    intent: Set or change extension properties
    question: How do I store an API key or setting for an extension?
  - id: get_extension_properties
    intent: Get several extension properties
    question: What configuration properties are set on an installed extension?
  - id: get_extension_property
    intent: Get one extension property
    question: What value does a single extension property hold?
  - id: delete_extension_property
    intent: Delete an extension property
    question: How do I remove a secret or setting from an extension?
  phrasing_ops: 6
  slug: zoho-cliq-extensions-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Functions Module
  name: Zoho Cliq Functions API
  phrasing_intents:
  - id: create_a_new_function
    intent: Create a new function
    question: How do I create a function that runs a Deluge script when a button is clicked?
  - id: list_all_functions
    intent: List my functions
    question: Which functions have I defined in Cliq?
  - id: update_an_existing_function
    intent: Update a function's name or description
    question: Can I rename a function I already created?
  - id: get_details_of_a_specific_func
    intent: Get a function's details
    question: What is the configuration of one function?
  - id: delete_a_specific_function
    intent: Delete a function
    question: How do I permanently delete a function and all its handlers?
  - id: createFunctionHandler
    intent: Add a handler to a function
    question: How do I make a button click on a message run a Deluge script?
  - id: updateFunctionHandler
    intent: Update a function handler
    question: Can I change the Deluge script a button handler runs?
  - id: getFunctionHandler
    intent: Get a function handler's details
    question: What Deluge code is in a function's handler?
  phrasing_ops: 9
  slug: zoho-cliq-functions-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Keyboard Shortcuts Module
  name: Zoho Cliq Keyboardshortcuts API
  phrasing_intents:
  - id: fetchKeyboardShortcuts
    intent: List keyboard shortcuts
    question: What keyboard shortcuts are set for my account?
  - id: updateKeyboardShortcuts
    intent: Update my keyboard shortcuts
    question: How do I change a default keyboard shortcut in Zoho Cliq, like the one for starring a message?
  - id: deleteKeyboardShortcuts
    intent: Reset or delete keyboard shortcuts
    question: How do I reset all my custom shortcuts to defaults?
  phrasing_ops: 3
  slug: zoho-cliq-keyboardshortcuts-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Mentions Module
  name: Zoho Cliq Mentions API
  phrasing_intents:
  - id: getMentions
    intent: List messages that mention or reply to me
    question: Which messages have mentioned me or replied to me in Cliq?
  - id: mentioningUser
    intent: Mention a user in a chat
    question: How do I notify a specific person in a channel by mentioning them?
  - id: silentMentions
    intent: Mention someone without notifying them
    question: Is there a way to reference a user in a message without sending them a notification?
  - id: mentioningChannel
    intent: Mention a channel
    question: How do I notify everyone in a team or organization channel?
  - id: mentioningAllUsers
    intent: Mention everyone in a channel
    question: How do I notify every member of a channel at once?
  - id: mentioningTeam
    intent: Mention a team
    question: How do I notify every member of a team?
  phrasing_ops: 6
  slug: zoho-cliq-mentions-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Message Actions Module
  name: Zoho Cliq Messageactions API
  phrasing_intents:
  - id: create_a_new_message_action
    intent: Create a message action
    question: How do I add a right-click action to messages?
  - id: list_all_message_actions
    intent: List message actions
    question: Which message actions are available to me in Cliq?
  - id: update_an_existing_message_act
    intent: Update a message action
    question: Can I rename an existing message action?
  - id: get_details_of_a_specific_mess
    intent: Get a message action
    question: What are the settings of one message action?
  - id: delete_a_specific_message_acti
    intent: Delete a message action
    question: How do I remove a message action from the context menu?
  - id: updateMessageActionHandler
    intent: Update a message action's handler
    question: How do I change the Deluge script behind a message action?
  - id: getMessageActionHandler
    intent: Get a message action's handler
    question: What Deluge script runs when a message action is triggered?
  phrasing_ops: 7
  slug: zoho-cliq-messageactions-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: APIs for sending structured interactive message cards (Poll, Modern Inline, and Prompt) inside Zoho Cliq conversations.
  name: Zoho Cliq Messagecards API
  phrasing_intents:
  - id: postMessageCardToChannel
    intent: Post a message card to a channel
    question: How do I send a poll or approval prompt into a channel conversation?
  - id: postMessageCardToChat
    intent: Post a message card to a chat
    question: Can I deliver a message card into a direct message or group chat?
  phrasing_ops: 2
  slug: zoho-cliq-messagecards-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Message Format Module
  name: Zoho Cliq Messageformat API
  phrasing_intents:
  - id: textmessageformat
    intent: Send plain text to a chat
    question: How do I send a plain text message to a Cliq chat?
  - id: table
    intent: Send a table to a chat
    question: Can I send a table of data as a message in a chat?
  - id: list
    intent: Send a list to a chat
    question: How do I send a bulleted or numbered list in a chat?
  - id: label
    intent: Send a label to a chat
    question: Can I send a message with a label or tag in it?
  - id: image
    intent: Send an image to a chat
    question: How do I send an image in a chat message?
  - id: charts
    intent: Send a chart to a chat
    question: Can I send a chart as a message in a chat?
  - id: graphs
    intent: Send a graph to a chat
    question: How do I send a graph in a chat message?
  phrasing_ops: 7
  slug: zoho-cliq-messageformat-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Messages Module
  name: Zoho Cliq Messages API
  phrasing_intents:
  - id: deleteMultipleMessagesV3
    intent: Delete up to 25 messages in a chat
    question: How do I delete several messages from a chat at once?
  - id: postMessageInChannelByChannelUniqueName
    intent: Post a message in a channel by unique name
    question: How do I post a message in a channel using its unique name?
  - id: postMessageInChannelByChannelId
    intent: Post a message in a channel by its ID
    question: How do I send a message to a channel when I have its channel ID?
  - id: PostMessageInChat
    intent: Post a message in a chat or thread
    question: How do I post a message in a chat or thread?
  - id: ForwardMessages
    intent: Forward messages to chats or users
    question: How do I forward messages from one chat to other chats or users?
  - id: searchMessagesV3
    intent: Search messages across chats
    question: How do I find messages sent by a particular user?
  phrasing_ops: 6
  slug: zoho-cliq-messages-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Mobile Settings Module
  name: Zoho Cliq Mobilesettings API
  phrasing_intents:
  - id: getMobileSettings
    intent: Get my mobile settings
    question: What notification and media settings are saved on my mobile app?
  - id: updateMobileSettings
    intent: Update my mobile settings
    question: How do I turn on noise cancellation for calls?
  phrasing_ops: 2
  slug: zoho-cliq-mobilesettings-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: My Pins and Chat Folders Module
  name: Zoho Cliq Mypins API
  phrasing_intents:
  - id: getPinCategories
    intent: List my pinned chats and folders
    question: Which chats are pinned across my chat folders?
  - id: createPinCategory
    intent: Create a chat folder
    question: How do I create a chat folder under My Pins?
  - id: removeChatsAcrossCategories
    intent: Unpin chats from all folders at once
    question: Can I unpin a chat from every folder it's in in one request?
  - id: updatePinCategory
    intent: Rename or restyle a chat folder
    question: How do I rename a chat folder?
  - id: deletePinCategory
    intent: Delete a chat folder
    question: How do I delete a chat folder?
  - id: reorderChatInCategory
    intent: Move a chat within a folder
    question: How do I move a chat to the top of a folder?
  - id: reorderCategory
    intent: Reorder a chat folder
    question: How do I move a chat folder above another one?
  - id: bulkUpdateChatsInCategory
    intent: Replace the chats in a folder
    question: How do I replace every chat in a folder with a new list?
  phrasing_ops: 10
  slug: zoho-cliq-mypins-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Pin Messages Module
  name: Zoho Cliq Pinmessages API
  phrasing_intents:
  - id: getPinnedMessages
    intent: List pinned messages in a chat
    question: Which messages are pinned in a chat right now?
  - id: addPinnedMessage
    intent: Pin a message in a chat
    question: How do I pin a message so it stays at the top of a chat?
  - id: reorderPinnedMessages
    intent: Reorder pinned messages
    question: How do I move a pinned message above another one?
  - id: deletePinnedMessages
    intent: Unpin messages from a chat
    question: How do I remove pinned messages from a chat?
  - id: getPrimaryPinnedMessage
    intent: Get the primary pinned message
    question: What is the topmost pinned message in a chat?
  phrasing_ops: 5
  slug: zoho-cliq-pinmessages-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: 'Manage Cliq Datastores - structured, schema-defined storage tables scoped to an organisation or extension. Datastores allow platform components to persist and query structured data across executions. '
  name: Zoho Cliq Platform_storage API
  phrasing_intents:
  - id: creating_datastores_for_an_org
    intent: Create a datastore
    question: How do I create a structured datastore for my organisation's data?
  - id: get_list_of_datastores
    intent: List datastores
    question: Which datastores exist in my organisation?
  - id: edit_datastores
    intent: Rename or redescribe a datastore
    question: Can I rename a datastore or change its description?
  - id: get_a_datastores
    intent: Get a datastore's metadata and schema
    question: What fields and unique keys does a datastore have?
  - id: delete_a_datastore
    intent: Delete a datastore and its records
    question: How do I permanently delete a datastore and everything in it?
  - id: edit_datastore_fields
    intent: Update existing datastore fields
    question: Can I change the type or required flag of an existing field?
  - id: add_datastore_fields
    intent: Add fields to a datastore
    question: How do I add new columns to an existing datastore?
  - id: delete_datastore_fields
    intent: Delete fields from a datastore
    question: Can I remove columns from a datastore?
  phrasing_ops: 16
  slug: zoho-cliq-platform-storage-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Reminders Module
  name: Zoho Cliq Reminders API
  phrasing_intents:
  - id: getRemindersInChatV3
    intent: List reminders set on chat messages
    question: Which reminders have been set on messages in a chat?
  - id: updateReminderStatusV3
    intent: Mark a recurring reminder as completed
    question: How do I mark a recurring reminder as done?
  - id: triggerReminderNotificationV3
    intent: Notify assignees of a reminder now
    question: Can I send a reminder notification to its assignees right away?
  - id: batchEditRemindersV3
    intent: Reschedule several reminders at once
    question: Can I reschedule multiple reminders in one request?
  phrasing_ops: 4
  slug: zoho-cliq-reminders-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Slash Commands Module
  name: Zoho Cliq Slashcommands API
  phrasing_intents:
  - id: creating_extension_command
    intent: Create a slash command
    question: How do I create a slash command that users type after a forward slash?
  - id: get_list_of_commands
    intent: List all slash commands
    question: Which slash commands have I created in Cliq?
  - id: editing_extension_command
    intent: Update a slash command
    question: Can I change the hint or description of an existing slash command?
  - id: get_a_command
    intent: Get a slash command
    question: What are the details of one of my slash commands?
  - id: deleting_extension_command
    intent: Delete a slash command
    question: How do I permanently remove a slash command I no longer use?
  - id: createCommandHandler
    intent: Add a handler to a slash command
    question: How do I add an execution handler to a slash command?
  - id: updateCommandHandler
    intent: Update a slash command handler
    question: Can I change the Deluge script behind an execution handler?
  - id: get_details_of_a_specific_comm
    intent: Get a slash command handler
    question: What script does a slash command's execution handler contain?
  phrasing_ops: 9
  slug: zoho-cliq-slashcommands-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: The Stars API from Zoho Cliq — 2 operation(s) for stars.
  name: Zoho Cliq Stars API
  phrasing_intents:
  - id: star_a_message
    intent: Star a message
    question: How do I mark a message as important or urgent?
  - id: list_starred_messages
    intent: List my starred messages
    question: Which messages have I starred in a chat?
  - id: unstar_a_message
    intent: Unstar a message
    question: How do I remove the star from a message?
  phrasing_ops: 3
  slug: zoho-cliq-stars-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Threads Module
  name: Zoho Cliq Threads API
  phrasing_intents:
  - id: createThreadMessageByChannelId
    intent: Create a thread from a message in a channel
    question: How do I start a thread conversation from a message in a channel?
  - id: createThreadMessageByChatId
    intent: Create a thread from a message in a chat
    question: Can I create a thread using a chat ID instead of a channel ID?
  - id: createThreadMessageByChannelUniqueName
    intent: Start a thread from a channel message
    question: How do I start a thread from a specific message in a channel by its unique name?
  - id: SendAMessageToAnExistingThread
    intent: Reply to an existing thread
    question: How do I reply to a thread conversation that already exists?
  - id: UpdateTheStateOfAThread
    intent: Close or reopen a thread
    question: How do I close a thread so no one else can reply?
  - id: GetMainMessageOfAThread
    intent: Get the original message of a thread
    question: What was the original message that started a thread?
  - id: GetThreadFollowers
    intent: List who is following a thread
    question: Who is following a particular thread?
  - id: AddFollowersToAThread
    intent: Add users as thread followers
    question: How do I add several people as followers of a thread?
  phrasing_ops: 16
  slug: zoho-cliq-threads-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Attachments Module
  name: Zoho Cliq Attachments API
  slug: zoho-cliq-attachments-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Auto Responses Module
  name: Zoho Cliq Autoresponses API
  slug: zoho-cliq-autoresponses-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Buttons Module
  name: Zoho Cliq Buttons API
  slug: zoho-cliq-buttons-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Channels Module
  name: Zoho Cliq Channels API
  slug: zoho-cliq-channels-api
- baseURL: https://cliq.zoho.com/adminapi/v3
  baseurl_source: declared
  description: Custom Domain Module
  name: Zoho Cliq Customdomain API
  slug: zoho-cliq-customdomain-api
- baseURL: https://cliq.zoho.com/adminapi/v3
  baseurl_source: declared
  description: Custom Email Module
  name: Zoho Cliq Customemail API
  slug: zoho-cliq-customemail-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Schedulers Module
  name: Zoho Cliq Schedulers API
  slug: zoho-cliq-schedulers-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Hashtags Module
  name: Zoho Cliq Tags API
  slug: zoho-cliq-tags-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Teams Module
  name: Zoho Cliq Teams API
  slug: zoho-cliq-teams-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: Scheduled Messages Module
  name: Zoho Cliq Scheduled Messages API
  phrasing_intents:
  - id: listAllScheduledMessagesV3
    intent: List all scheduled messages across chats
    question: Which scheduled messages are pending across all my chats?
  - id: listScheduledMessagesInChatV3
    intent: List scheduled messages in one chat
    question: What messages are scheduled in a single chat?
  - id: sendScheduledMessagesNowV3
    intent: Send scheduled messages immediately
    question: How do I deliver a scheduled message right now?
  - id: bulkRescheduleScheduledMessagesV3
    intent: Reschedule all scheduled messages in a chat
    question: How do I move every scheduled message in a chat to a new time?
  - id: deleteAllScheduledMessagesInChatV3
    intent: Delete all scheduled messages in a chat
    question: How do I clear every scheduled message from a chat?
  - id: editScheduledMessageV3
    intent: Edit a scheduled message
    question: How do I change the text of a scheduled message?
  - id: deleteScheduledMessageV3
    intent: Delete a scheduled message
    question: How do I remove one pending scheduled message from a chat?
  phrasing_ops: 7
  slug: zoho-cliq-scheduled-messages-api
- baseURL: https://cliq.zoho.com/api/v3
  baseurl_source: declared
  description: User Preferences Module
  name: Zoho Cliq User Preferences API
  phrasing_intents:
  - id: getUserPreferences
    intent: Get my personal Cliq preferences
    question: What interface and notification preferences are set for me?
  - id: updateUserPreferences
    intent: Update my personal Cliq preferences
    question: How do I turn on dark mode for the interface?
  phrasing_ops: 2
  slug: zoho-cliq-user-preferences-api
artifact_total: 114
asyncapis:
- description: ''
  name: Zoho Cliq Webhooks
  slug: zoho-cliq-webhooks
collections:
- collection_type: open
  name: Bots API
  slug: open-zoho-cliq-bots-api
- collection_type: open
  name: Bots buttons API
  slug: open-zoho-cliq-buttons-api
- collection_type: open
  name: Bots chats API
  slug: open-zoho-cliq-chats-api
- collection_type: open
  name: Bots dndsettings API
  slug: open-zoho-cliq-dndsettings-api
- collection_type: open
  name: Bots Extensions API
  slug: open-zoho-cliq-extensions-api
- collection_type: open
  name: Bots Functions API
  slug: open-zoho-cliq-functions-api
- collection_type: open
  name: Bots keyboardshortcuts API
  slug: open-zoho-cliq-keyboardshortcuts-api
- collection_type: open
  name: Bots mentions API
  slug: open-zoho-cliq-mentions-api
- collection_type: open
  name: Bots messageactions API
  slug: open-zoho-cliq-messageactions-api
- collection_type: open
  name: Bots messagecards API
  slug: open-zoho-cliq-messagecards-api
- collection_type: open
  name: Bots messageformat API
  slug: open-zoho-cliq-messageformat-api
- collection_type: open
  name: Bots messages API
  slug: open-zoho-cliq-messages-api
- collection_type: open
  name: Bots mobilesettings API
  slug: open-zoho-cliq-mobilesettings-api
- collection_type: open
  name: Bots mypins API
  slug: open-zoho-cliq-mypins-api
- collection_type: open
  name: Bots pinmessages API
  slug: open-zoho-cliq-pinmessages-api
- collection_type: open
  name: Bots Platform_storage API
  slug: open-zoho-cliq-platform-storage-api
- collection_type: open
  name: Bots reminders API
  slug: open-zoho-cliq-reminders-api
- collection_type: open
  name: Bots scheduledmessages API
  slug: open-zoho-cliq-scheduledmessages-api
- collection_type: open
  name: Bots slashcommands API
  slug: open-zoho-cliq-slashcommands-api
- collection_type: open
  name: Bots Stars API
  slug: open-zoho-cliq-stars-api
- collection_type: open
  name: Bots threads API
  slug: open-zoho-cliq-threads-api
- collection_type: open
  name: Bots userpreferences API
  slug: open-zoho-cliq-userpreferences-api
common:
- group: agent
  href: https://artifacts.apis.io/zoho-cliq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/asyncapi/zoho-cliq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zoho-cliq-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zoho.com/portal/en/kb/mail/getting-started-with-zoho-mail/articles/zoho-mail-as-imap-in-iphone-ipad-apple-client
- group: design
  href: https://artifacts.apis.io/zoho-cliq/rules/zoho-cliq-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-cliq-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/rules/zoho-cliq-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-cliq-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/json-ld/zoho-cliq-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-cliq-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-cliq/vocabulary/zoho-cliq-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-cliq-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/data-model/zoho-cliq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-cliq-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: design
  href: https://artifacts.apis.io/zoho-cliq/lifecycle/zoho-cliq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-cliq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/errors/zoho-cliq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zoho-cliq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zoho-cliq/conformance/zoho-cliq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-cliq-conformance.yml
- group: other
  href: https://artifacts.apis.io/zoho-cliq/overlays/zoho-cliq-bots-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zoho-cliq-bots-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zoho-cliq/llms/zoho-cliq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-cliq-llms.txt
- group: agent
  href: https://artifacts.apis.io/zoho-cliq/mcp/zoho-cliq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zoho-cliq-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zoho-cliq/well-known/zoho-cliq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-cliq-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-cliq/well-known/zoho-cliq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-cliq-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-cliq/hosts/zoho-cliq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zoho-cliq-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-cliq/integrations/zoho-cliq-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zoho-cliq-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-cliq/vendors/zoho-cliq-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zoho-cliq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
- group: agent
  href: https://artifacts.apis.io/zoho-cliq/agentic-access/zoho-cliq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zoho-cliq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zoho-cliq/security/zoho-cliq-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-cliq-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-cliq/security/zoho-cliq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-cliq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zoho-cliq/authentication/zoho-cliq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-cliq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-cliq/scopes/zoho-cliq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-cliq-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/cliq/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/cliq/help/restapi/v3/introduction/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://in.linkedin.com/showcase/zoho-cliq
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/blog/cliq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/cliq/pricing.html
- group: operate
  title: ''
  type: StatusPage
  url: https://us.zohostatus.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/ZohoCliq
- group: commercial
  href: https://artifacts.apis.io/zoho-cliq/plans/zoho-cliq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-cliq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zoho-cliq/rate-limits/zoho-cliq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zoho-cliq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-cliq/finops/zoho-cliq-finops.yml
  title: ''
  type: FinOps
  url: finops/zoho-cliq-finops.yml
created: '2026-06-13'
description: Zoho Cliq is a team messaging and collaboration platform with a REST API for managing channels, bots, slash commands, message webhooks, and team communications. The API follows RESTful architecture principles with resource-oriented URLs, JSON request and response bodies, and standard HTTP verbs. It supports multi-data center deployments across nine regional domains and uses OAuth 2.0 for authentication.
examples:
- key_count: 8
  name: Bots
  slug: bots
- key_count: 13
  name: Chats
  slug: chats
- key_count: 8
  name: Datastores
  slug: datastores
- key_count: 2
  name: Dndsettings
  slug: dndsettings
- key_count: 3
  name: Extensions
  slug: extensions
- key_count: 6
  name: Functions
  slug: functions
- key_count: 3
  name: Keyboardshortcuts
  slug: keyboardshortcuts
- key_count: 3
  name: Mentions
  slug: mentions
- key_count: 6
  name: Messageactions
  slug: messageactions
- key_count: 2
  name: Messagecards
  slug: messagecards
- key_count: 3
  name: Messages
  slug: messages
- key_count: 2
  name: Mobilesettings
  slug: mobilesettings
- key_count: 10
  name: Mypins
  slug: mypins
- key_count: 5
  name: Pinmessages
  slug: pinmessages
- key_count: 4
  name: Reminders
  slug: reminders
- key_count: 5
  name: Scheduledmessages
  slug: scheduledmessages
- key_count: 7
  name: Slashcommands
  slug: slashcommands
- key_count: 3
  name: Stars
  slug: stars
- key_count: 4
  name: Threads
  slug: threads
- key_count: 2
  name: Userpreferences
  slug: userpreferences
finops:
- has_sources: true
  method: derived
  name: Zoho Cliq Finops
  primary_unit: user
  service_category: ''
  slug: zoho-cliq-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-cliq.png
json_schemas:
- name: Zoho Cliq Bots Schemas
  property_count: 0
  slug: bots
- name: Zoho Cliq Buttons Schemas
  property_count: 0
  slug: buttons
- name: Zoho Cliq Chats Schemas
  property_count: 0
  slug: chats
- name: Zoho Cliq Datastores Schemas
  property_count: 0
  slug: datastores
- name: Zoho Cliq Dndsettings Schemas
  property_count: 0
  slug: dndsettings
- name: Zoho Cliq Extensions Schemas
  property_count: 0
  slug: extensions
- name: Zoho Cliq Functions Schemas
  property_count: 0
  slug: functions
- name: Zoho Cliq Keyboardshortcuts Schemas
  property_count: 0
  slug: keyboardshortcuts
- name: Zoho Cliq Mentions Schemas
  property_count: 0
  slug: mentions
- name: Zoho Cliq Messageactions Schemas
  property_count: 0
  slug: messageactions
- name: Zoho Cliq Messagecards Schemas
  property_count: 0
  slug: messagecards
- name: Zoho Cliq Messageformat Schemas
  property_count: 0
  slug: messageformat
- name: Zoho Cliq Messages Schemas
  property_count: 0
  slug: messages
- name: Zoho Cliq Mobilesettings Schemas
  property_count: 0
  slug: mobilesettings
- name: Zoho Cliq Mypins Schemas
  property_count: 0
  slug: mypins
- name: Zoho Cliq Pinmessages Schemas
  property_count: 0
  slug: pinmessages
- name: Zoho Cliq Reminders Schemas
  property_count: 0
  slug: reminders
- name: Zoho Cliq Scheduledmessages Schemas
  property_count: 0
  slug: scheduledmessages
- name: Zoho Cliq Slashcommands Schemas
  property_count: 0
  slug: slashcommands
- name: Zoho Cliq Stars Schemas
  property_count: 0
  slug: stars
- name: Zoho Cliq Threads Schemas
  property_count: 0
  slug: threads
- name: Zoho Cliq Userpreferences Schemas
  property_count: 0
  slug: userpreferences
- name: NoResponse
  property_count: 1
  slug: zoho-cliq-no-response
- name: update-user-preferences-request
  property_count: 18
  slug: zoho-cliq-update-user-preferences-request
- name: user-preferences-response
  property_count: 1
  slug: zoho-cliq-user-preferences-response
jsonld:
- class_count: 120
  name: Zoho Cliq Context
  property_count: 181
  slug: zoho-cliq-context
- class_count: 0
  name: Zoho Cliq Context
  property_count: 50
  slug: zoho-cliq
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zoho.com requiring OAuth.
  name: Zoho Cliq tools in Zoho MCP
  slug: zoho-mcp
modified: '2026-11-25'
name: Zoho Cliq
nav: Providers
network: true
overview: 'Zoho Cliq publishes 52 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Bots API, Chats API, Dndsettings API, and 27 more. Tagged areas include Messaging, Team Collaboration, Chat, Bots, and Webhook.


  The Zoho Cliq catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 2 Spectral governance rulesets.


  Zoho Cliq''s developer surface includes getting-started guide, support, signup flow, authentication, documentation, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Zoho Cliq Plans Pricing
  plan_count: 20
  slug: zoho-cliq-plans-pricing
- name: Zoho Cliq Price Estimates
  plan_count: 0
  slug: zoho-cliq-price-estimates
random_paper: 38
rate_limits:
- limit_count: 1
  name: Zoho Cliq Rate Limits
  slug: zoho-cliq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Zoho Cliq — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: zoho-cliq-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Zoho Cliq API Rules
  rule_count: 64
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 20
  slug: zoho-cliq-rules
scopes:
- name: Zoho Cliq Scopes
  scope_count: 61
  slug: zoho-cliq-scopes
  summary_line: 61 scopes · implicit/authorizationCode
score:
  band: strong
  composite: 66.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.13
  coverage:
    artifact_dirs: 39
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.9
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 50.6
    discoverability: 90.0
    operational_transparency: 45.2
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/zoho-cliq/zoho-cliq-2026-06-20T201935.png
security:
- kind: authentication
  name: Zoho Cliq Authentication
  slug: zoho-cliq-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Zoho Cliq Domain Security
  slug: zoho-cliq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Cliq Vulnerability Disclosure
  slug: zoho-cliq-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: zoho-cliq-create-function-with-handler
  slug: zoho-cliq-create-function-with-handler
  url: https://artifacts.apis.io/zoho-cliq/skills/zoho-cliq-create-function-with-handler.md
- name: zoho-cliq-messageactions-create-and-list
  slug: zoho-cliq-messageactions-create-and-list
  url: https://artifacts.apis.io/zoho-cliq/skills/zoho-cliq-messageactions-create-and-list.md
slug: zoho-cliq
tags:
- Messaging
- Team Collaboration
- Chat
- Bots
- Webhook
- Slash Commands
- Communications
website: https://www.zoho.com/cliq/
---
