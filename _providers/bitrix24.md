---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1000
  human_in_the_loop: 19
  name: Bitrix24 Agentic Access
  operation_count: 1625
  slug: bitrix24-agentic-access
  summary_line: 1625 operations · 1000 acting · 19 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The BIconnector API from Bitrix24 — 19 operation(s) for biconnector.
  name: Bitrix24 BIconnector API
  phrasing_intents:
  - id: biconnector_connector_add
    intent: Create a connector for external data sources
    question: How do I connect an external data source to Bitrix24?
  - id: biconnector_connector_delete
    intent: Delete a connector
    question: How do I remove a connector I no longer use?
  - id: biconnector_connector_fields
    intent: Describe a connector's fields
    question: What fields does a connector expose?
  - id: biconnector_connector_get
    intent: Get a connector's details
    question: How do I look up one connector by its ID?
  - id: biconnector_connector_list
    intent: List connectors
    question: Which connectors are registered in Bitrix24?
  - id: biconnector_connector_update
    intent: Update a connector
    question: How do I change the endpoints of an existing connector?
  - id: biconnector_dataset_add
    intent: Create a dataset for a data source
    question: How do I create a dataset to hold data from an external source?
  - id: biconnector_dataset_delete
    intent: Delete a dataset
    question: How do I remove a dataset?
  phrasing_ops: 19
  slug: bitrix24-biconnector-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Business Processes API from Bitrix24 — 21 operation(s) for business processes.
  name: Bitrix24 Business Processes API
  phrasing_intents:
  - id: bizproc_activity_add
    intent: Add a custom action to workflows
    question: How do I add a new action to a workflow in Bitrix24?
  - id: bizproc_activity_delete
    intent: Delete a custom workflow action
    question: How do I remove a custom action I added to workflows?
  - id: bizproc_activity_list
    intent: List custom workflow actions
    question: Which custom actions have I added to workflows?
  - id: bizproc_activity_log
    intent: Log a message in the business process log
    question: How do I write a message to the business process log?
  - id: bizproc_activity_update
    intent: Update a custom workflow action
    question: How do I change the handler of a custom workflow action?
  - id: bizproc_event_send
    intent: Return values from an action or automation rule
    question: How do I send output values back from an action to its workflow?
  - id: bizproc_robot_add
    intent: Register an automation rule
    question: How do I register a new automation rule for workflows?
  - id: bizproc_robot_delete
    intent: Delete an automation rule
    question: How do I remove an automation rule I registered?
  phrasing_ops: 21
  slug: bitrix24-business-processes-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Calendar API from Bitrix24 — 21 operation(s) for calendar.
  name: Bitrix24 Calendar API
  phrasing_intents:
  - id: calendar_accessibility_get
    intent: Check user availability over a period
    question: How do I find out which team members are free over a date range?
  - id: calendar_event_add
    intent: Add an event to a calendar
    question: How do I schedule a meeting on a user's calendar?
  - id: calendar_event_delete
    intent: Delete a calendar event
    question: How do I remove an event from a calendar?
  - id: calendar_event_get
    intent: List calendar events for a period
    question: How do I get the events on a user's calendar for a date range?
  - id: calendar_event_get_nearest
    intent: List upcoming calendar events
    question: What events are coming up on my calendar?
  - id: calendar_event_getbyid
    intent: Get a calendar event by ID
    question: How do I look up one event on a calendar?
  - id: calendar_event_update
    intent: Update a calendar event
    question: How do I reschedule an existing event?
  - id: calendar_meeting_status_get
    intent: Check my participation status in an event
    question: Have I accepted or declined a meeting invitation?
  phrasing_ops: 21
  slug: bitrix24-calendar-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Chatbots API from Bitrix24 — 66 operation(s) for chatbots.
  name: Bitrix24 Chatbots API
  phrasing_intents:
  - id: im_v2
    intent: Receive chat events
    question: How does my chat bot receive incoming messages from users?
  - id: im_v2_Event_get
    intent: Poll chat events
    question: How do I fetch the chat events my bot has subscribed to?
  - id: im_v2_Event_subscribe
    intent: Subscribe to chat events
    question: How do I start receiving chat events for my bot?
  - id: im_v2_Event_unsubscribe
    intent: Stop receiving chat events
    question: How do I stop my chat bot from receiving chat events?
  - id: im_v2_File_download
    intent: Get a chat file download link
    question: How do I get a download link for a file sent in a chat?
  - id: im_v2_File_upload
    intent: Upload a file to a chat
    question: How do I upload a file to a chat as my bot?
  - id: imbot_bot_list
    intent: List registered chat bots
    question: Which chat bots are registered on my Bitrix24 account?
  - id: imbot_chat_add
    intent: Create a chat as a bot
    question: How do I create a new chat on behalf of my chat bot?
  phrasing_ops: 66
  slug: bitrix24-chatbots-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Chats API from Bitrix24 — 67 operation(s) for chats.
  name: Bitrix24 Chats API
  phrasing_intents:
  - id: im_chat_add
    intent: Create a chat
    question: How do I create a new chat with a group of users?
  - id: im_chat_get
    intent: Get the chat ID for an entity
    question: How do I find the chat ID linked to a deal or lead?
  - id: im_chat_leave
    intent: Leave a chat
    question: How do I leave a chat I no longer need?
  - id: im_chat_mute
    intent: Mute or unmute chat notifications
    question: How do I stop notifications from a chat?
  - id: im_chat_setOwner
    intent: Transfer chat ownership
    question: How do I hand over a chat to another user?
  - id: im_chat_updateAvatar
    intent: Change a chat's avatar
    question: How do I upload a new avatar for a chat?
  - id: im_chat_updateColor
    intent: Change a chat's color
    question: How do I change the color of a chat?
  - id: im_chat_updateTitle
    intent: Rename a chat
    question: How do I rename an existing chat?
  phrasing_ops: 67
  slug: bitrix24-chats-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Company Structure API from Bitrix24 — 5 operation(s) for company structure.
  name: Bitrix24 Company Structure API
  phrasing_intents:
  - id: department_add
    intent: Add a department to the company structure
    question: How do I create a new department under a parent department?
  - id: department_department_delete
    intent: Delete a department
    question: How do I remove a department from the company structure?
  - id: department_fields
    intent: List department fields
    question: Which fields can I set on a department?
  - id: department_get
    intent: List company departments
    question: What departments exist in the company?
  - id: department_update
    intent: Update a department
    question: How do I rename a department?
  phrasing_ops: 5
  slug: bitrix24-company-structure-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The CoPilot / AI API from Bitrix24 — 3 operation(s) for copilot / ai.
  name: Bitrix24 CoPilot / AI API
  phrasing_intents:
  - id: ai_engine_list
    intent: List registered AI services
    question: Which AI services are registered in my Bitrix24 instance?
  - id: ai_engine_register
    intent: Register a custom AI service
    question: How do I connect my Codex or Claude Code integration to the MCP server?
  - id: ai_engine_unregister
    intent: Unregister an AI service
    question: Can I remove a custom AI service from the assistant?
  phrasing_ops: 3
  slug: bitrix24-copilot-ai-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The CRM API from Bitrix24 — 421 operation(s) for crm.
  name: Bitrix24 CRM API
  slug: bitrix24-crm-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Data Storage API from Bitrix24 — 17 operation(s) for data storage.
  name: Bitrix24 Data Storage API
  phrasing_intents:
  - id: entity_add
    intent: Create a data storage entity for my app
    question: How do I create a new data storage record for my app's data?
  - id: entity_delete
    intent: Delete an application data storage
    question: How do I delete my application's data storage?
  - id: entity_get
    intent: Get storage parameters or list storages
    question: What are the parameters of my application's data storage?
  - id: entity_item_add
    intent: Add an item to a data storage
    question: How do I add a new item to my application's data storage?
  - id: entity_item_delete
    intent: Delete an item from a data storage
    question: How do I remove an item from my application's data storage?
  - id: entity_item_get
    intent: List items in a data storage
    question: What items are in my application's data storage?
  - id: entity_item_property_add
    intent: Add a property to storage items
    question: How do I add a new property to the items in my data storage?
  - id: entity_item_property_delete
    intent: Delete a property from storage items
    question: How do I remove a property from my application's storage items?
  phrasing_ops: 17
  slug: bitrix24-data-storage-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Deprecated Methods API from Bitrix24 — 30 operation(s) for deprecated methods.
  name: Bitrix24 Deprecated Methods API
  phrasing_intents:
  - id: rpa_comment_add
    intent: Post a comment on a timeline item
    question: How do I add a comment to an item in a process?
  - id: rpa_comment_delete
    intent: Delete a timeline comment
    question: Can I delete a comment I posted on a process item?
  - id: rpa_comment_update
    intent: Update a timeline comment
    question: How do I edit the text of a comment on a process item?
  - id: rpa_fields_getSettings
    intent: Get field visibility settings for a process stage
    question: Which fields are visible on a process stage?
  - id: rpa_fields_setSettings
    intent: Set full field visibility settings for a stage
    question: How do I set visibility for all fields on a process stage?
  - id: rpa_fields_setVisibilitySettings
    intent: Change visibility of selected fields
    question: How do I make just some fields visible or hidden on a stage?
  - id: rpa_item_add
    intent: Add an element to a process
    question: How do I add a new item to a process?
  - id: rpa_item_delete
    intent: Delete a process element
    question: How do I delete an item from a process?
  phrasing_ops: 30
  slug: bitrix24-deprecated-methods-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Document Generator API from Bitrix24 — 29 operation(s) for document generator.
  name: Bitrix24 Document Generator API
  phrasing_intents:
  - id: documentgenerator_document_add
    intent: Generate a document from a template
    question: How do I generate a contract or invoice from a template?
  - id: documentgenerator_document_delete
    intent: Delete a generated document
    question: How do I delete a generated document?
  - id: documentgenerator_document_enablepublicurl
    intent: Turn a public link on or off for a document
    question: How do I share a generated document with a public link?
  - id: documentgenerator_document_get
    intent: Get a generated document
    question: What are the details of a generated document?
  - id: documentgenerator_document_getfields
    intent: Get field values of a generated document
    question: What values are filled in a generated document?
  - id: documentgenerator_document_list
    intent: List generated documents
    question: Which documents have been generated?
  - id: documentgenerator_document_update
    intent: Update a generated document
    question: How do I change the values in an existing generated document?
  - id: documentgenerator_numerator_add
    intent: Create a document number sequence
    question: How do I create a sequence for document numbers?
  phrasing_ops: 29
  slug: bitrix24-document-generator-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Drive API from Bitrix24 — 37 operation(s) for drive.
  name: Bitrix24 Drive API
  phrasing_intents:
  - id: disk_attachedObject_get
    intent: Get a file attachment record
    question: How do I look up the file attachment record that links a disk file to another object?
  - id: disk_file_copyto
    intent: Copy a file to a folder
    question: How do I duplicate a file into another folder?
  - id: disk_file_delete
    intent: Permanently delete a file
    question: How do I permanently delete a file from the drive?
  - id: disk_file_get
    intent: Get a file's parameters
    question: How do I fetch the details of a file in the drive?
  - id: disk_file_getExternalLink
    intent: Get a public link to a file
    question: How do I generate a public link to share a file?
  - id: disk_file_getVersions
    intent: List a file's versions
    question: How do I see the version history of a file?
  - id: disk_file_getfields
    intent: Get the file field descriptions
    question: What fields can I set on a drive file?
  - id: disk_file_markdeleted
    intent: Move a file to the trash
    question: How do I move a file to the trash instead of deleting it?
  phrasing_ops: 37
  slug: bitrix24-drive-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Events API from Bitrix24 — 8 operation(s) for events.
  name: Bitrix24 Events API
  phrasing_intents:
  - id: event_bind
    intent: Register an event handler
    question: How do I register a webhook handler for a Bitrix24 event?
  - id: event_get
    intent: List registered event handlers
    question: Which event handlers are currently registered?
  - id: event_offline_clear
    intent: Clear the offline event queue
    question: How do I clear queued events that arrived while my integration was offline?
  - id: event_offline_error
    intent: Mark offline events as errored
    question: How do I flag offline events as failed?
  - id: event_offline_get
    intent: Get queued offline events
    question: How do I fetch the next batch of offline events to process?
  - id: event_offline_list
    intent: List offline events without consuming them
    question: Can I see the offline event queue without removing anything?
  - id: event_unbind
    intent: Unsubscribe an event handler
    question: How do I cancel a registered event handler?
  - id: events
    intent: List available events
    question: Which events can my app subscribe to?
  phrasing_ops: 8
  slug: bitrix24-events-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The General Methods API from Bitrix24 — 15 operation(s) for general methods.
  name: Bitrix24 General Methods API
  phrasing_intents:
  - id: access_name
    intent: Get human-readable names for access permissions
    question: What does a given access permission code mean?
  - id: app_info
    intent: Get information about the current app
    question: Which app is my integration currently running in?
  - id: app_option_get
    intent: Get app-level data stored for the app
    question: What data has my app saved at the app level?
  - id: app_option_set
    intent: Save app-level data for the app
    question: How do I store data that belongs to my app?
  - id: feature_get
    intent: Check whether a feature is available on the account
    question: Is a particular feature enabled on my Bitrix24 account?
  - id: method_get
    intent: Check whether a method exists and is available
    question: Is a specific method available on my account?
  - id: methods
    intent: List all available methods (deprecated)
    question: What methods does the old methods list return?
  - id: profile
    intent: Get basic info about the current user
    question: Who is the current user of my integration?
  phrasing_ops: 15
  slug: bitrix24-general-methods-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Mail Services API from Bitrix24 — 6 operation(s) for mail services.
  name: Bitrix24 Mail Services API
  phrasing_intents:
  - id: mailservice_add
    intent: Add a mail service
    question: How do I add an email account to Bitrix24?
  - id: mailservice_delete
    intent: Delete a mail service
    question: How do I remove an email account from Bitrix24?
  - id: mailservice_fields
    intent: Get the field names for mail services
    question: What field names are used for mail services?
  - id: mailservice_get
    intent: Get a mail service
    question: How do I look up one email account's settings?
  - id: mailservice_list
    intent: List active mail services
    question: Which email accounts are currently active?
  - id: mailservice_update
    intent: Update a mail service
    question: How do I change the IMAP server of an existing email account?
  phrasing_ops: 6
  slug: bitrix24-mail-services-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Message Providers API from Bitrix24 — 5 operation(s) for message providers.
  name: Bitrix24 Message Providers API
  phrasing_intents:
  - id: messageservice_message_status_update
    intent: Update a message's delivery status
    question: How do I mark an SMS as delivered after my handler confirms it?
  - id: messageservice_sender_add
    intent: Register a messaging provider
    question: How do I register my own SMS or messaging provider with Bitrix24?
  - id: messageservice_sender_delete
    intent: Delete a message provider
    question: How do I remove a message sender provider my app registered?
  - id: messageservice_sender_list
    intent: List registered messaging providers
    question: Which messaging providers has my app registered?
  - id: messageservice_sender_update
    intent: Update a messaging provider
    question: How do I change the handler URL of an existing messaging provider?
  phrasing_ops: 5
  slug: bitrix24-message-providers-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The News Feed API from Bitrix24 — 9 operation(s) for news feed.
  name: Bitrix24 News Feed API
  phrasing_intents:
  - id: log_blogcomment_add
    intent: Comment on a News Feed post
    question: How do I post a comment on a company News Feed message?
  - id: log_blogcomment_delete
    intent: Delete a News Feed comment
    question: How do I remove a comment from a News Feed post?
  - id: log_blogcomment_user_get
    intent: List a user's News Feed comments
    question: Which comments has a colleague posted on the News Feed?
  - id: log_blogpost_add
    intent: Post a message to the News Feed
    question: How do I post an announcement to the company News Feed?
  - id: log_blogpost_delete
    intent: Delete a News Feed message
    question: How do I remove a message from the News Feed?
  - id: log_blogpost_get
    intent: Get News Feed messages
    question: What messages are on the company News Feed?
  - id: log_blogpost_getusers_important
    intent: List readers of an important News Feed message
    question: Who has read an important News Feed message?
  - id: log_blogpost_share
    intent: Share a News Feed message with new recipients
    question: How do I share a News Feed message with a colleague?
  phrasing_ops: 9
  slug: bitrix24-news-feed-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Online Booking API from Bitrix24 — 38 operation(s) for online booking.
  name: Bitrix24 Online Booking API
  phrasing_intents:
  - id: booking_v1_booking_add
    intent: Book a resource for a time slot
    question: How do I book a resource for a specific date and time?
  - id: booking_v1_booking_client_list
    intent: List the clients booked on a booking
    question: Which clients are booked on a particular booking?
  - id: booking_v1_booking_client_set
    intent: Add clients to a booking
    question: How do I add a client to an existing booking?
  - id: booking_v1_booking_client_unset
    intent: Remove all clients from a booking
    question: How do I clear every client off a booking?
  - id: booking_v1_booking_createfromwaitlist
    intent: Create a booking from a waitlist entry
    question: How do I turn a waitlist entry into a booking?
  - id: booking_v1_booking_delete
    intent: Delete a booking
    question: How do I delete a booking?
  - id: booking_v1_booking_externalData_list
    intent: List connections on a booking
    question: Which deals or leads are connected to a booking?
  - id: booking_v1_booking_externalData_set
    intent: Connect a booking to an external entity
    question: How do I link a booking to a deal or lead?
  phrasing_ops: 38
  slug: bitrix24-online-booking-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Open Lines API from Bitrix24 — 50 operation(s) for open lines.
  name: Bitrix24 Open Lines API
  phrasing_intents:
  - id: imconnector_activate
    intent: Activate or deactivate an open line connector
    question: How do I turn on a custom connector for an open line?
  - id: imconnector_chat_name_set
    intent: Rename a chat on an open line
    question: Can I rename the chat that an external connector created on an open line?
  - id: imconnector_connector_data_set
    intent: Set channel settings for an open line connector
    question: How do I set the channel name and URL for a connector on an open line?
  - id: imconnector_delete_messages
    intent: Delete messages sent by an external connector
    question: Can I delete messages an external connector sent to an open line?
  - id: imconnector_list
    intent: List registered open line connectors
    question: Which custom connectors are registered for open lines?
  - id: imconnector_register
    intent: Register a custom open line connector
    question: How do I register a custom connector for an open line?
  - id: imconnector_send_messages
    intent: Send messages from an external connector to an open line
    question: How do I forward messages from my external system into a Bitrix24 open line?
  - id: imconnector_send_status_delivery
    intent: Confirm messages from an open line were delivered
    question: How do I tell Bitrix24 that messages sent from an open line were delivered?
  phrasing_ops: 50
  slug: bitrix24-open-lines-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Payment Systems API from Bitrix24 — 14 operation(s) for payment systems.
  name: Bitrix24 Payment Systems API
  phrasing_intents:
  - id: sale_paysystem_add
    intent: Add a payment system
    question: How do I add a new payment system to my Bitrix24 store?
  - id: sale_paysystem_delete
    intent: Delete a payment system
    question: How do I remove a payment system I no longer accept?
  - id: sale_paysystem_handler_add
    intent: Add a REST handler for a payment system
    question: How do I add a REST handler so my payment system can be called from the store?
  - id: sale_paysystem_handler_delete
    intent: Delete a payment system REST handler
    question: Can I remove the REST handler my payment integration uses?
  - id: sale_paysystem_handler_list
    intent: List payment system REST handlers
    question: Which REST handlers are registered for my payment systems?
  - id: sale_paysystem_handler_update
    intent: Update a payment system REST handler
    question: How do I change the settings of an existing payment system handler?
  - id: sale_paysystem_list
    intent: List payment systems
    question: Which payment systems are set up in my store?
  - id: sale_paysystem_pay_invoice
    intent: Pay a legacy invoice through a payment system
    question: How do I pay an old legacy invoice through a specific payment system?
  phrasing_ops: 14
  slug: bitrix24-payment-systems-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Polls API from Bitrix24 — 10 operation(s) for polls.
  name: Bitrix24 Polls API
  phrasing_intents:
  - id: vote_AttachedVote_download
    intent: Download a vote's report
    question: How do I download the results report of a vote?
  - id: vote_AttachedVote_get
    intent: Get an attached vote's data
    question: What are the details of a vote attached to a chat message?
  - id: vote_AttachedVote_getAnswerVoted
    intent: List who voted for an answer
    question: Which users voted for a particular answer in a vote?
  - id: vote_AttachedVote_getMany
    intent: Get several attached votes
    question: How do I fetch the attached votes on multiple chats at once?
  - id: vote_AttachedVote_getWithVoted
    intent: Get a vote with voter info
    question: Can I see who voted in a vote along with the vote data?
  - id: vote_AttachedVote_recall
    intent: Withdraw a vote
    question: Can I take back my vote in an active voting session?
  - id: vote_AttachedVote_resume
    intent: Resume a stopped vote
    question: Can I restart a vote that was stopped?
  - id: vote_AttachedVote_stop
    intent: Stop a vote
    question: How do I end a voting session early?
  phrasing_ops: 10
  slug: bitrix24-polls-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The REST v3 API from Bitrix24 — 25 operation(s) for rest v3.
  name: Bitrix24 REST v3 API
  phrasing_intents:
  - id: main_eventlog_field_get
    intent: Get the description of one event log field
    question: What does a particular event log field mean?
  - id: main_eventlog_field_list
    intent: List event log fields
    question: Which fields can event log entries be filtered by?
  - id: main_eventlog_get
    intent: Get one event log entry
    question: How do I read a single event log entry by its ID?
  - id: main_eventlog_list
    intent: List event log entries
    question: How do I list event log entries that match a filter?
  - id: main_eventlog_tail
    intent: Get new event log entries since a cursor
    question: How do I get event log entries that arrived after a certain cursor?
  - id: tasks_task_access_field_get
    intent: Get the description of one task access field
    question: What does a particular task access field mean?
  - id: tasks_task_access_field_list
    intent: List task access permission fields
    question: Which fields can task access permissions be filtered by?
  - id: tasks_task_access_get
    intent: Check what a user can do on a task
    question: What actions am I allowed to perform on a given task?
  phrasing_ops: 25
  slug: bitrix24-rest-v3-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Signature API from Bitrix24 — 5 operation(s) for signature.
  name: Bitrix24 Signature API
  phrasing_intents:
  - id: sign_b2e_company_provider_list
    intent: List e-signature providers for a company
    question: Which e-signature providers are available for my company?
  - id: sign_b2e_document_get
    intent: Get a document and its signing participants
    question: Who are the signing participants on a document I sent?
  - id: sign_b2e_document_send
    intent: Send a document for company e-signature
    question: How do I send a company document out for electronic signature?
  - id: sign_b2e_mysafe_tail
    intent: List signed documents in the company's e-signature safe
    question: Where can I find the signed documents my company has stored in the e-signature safe?
  - id: sign_b2e_personal_tail
    intent: List signed documents in my e-signature safe
    question: Which documents have I signed in the e-Signature for HR section?
  phrasing_ops: 5
  slug: bitrix24-signature-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Sites API from Bitrix24 — 99 operation(s) for sites.
  name: Bitrix24 Sites API
  phrasing_intents:
  - id: landing_block_addcard
    intent: Add a card to a block in a landing page
    question: How do I add a new card to a block on a landing page?
  - id: landing_block_changeAnchor
    intent: Change or remove a block's anchor
    question: How do I change the anchor of a block on a landing page?
  - id: landing_block_changeNodeName
    intent: Change the HTML tag of a block element
    question: How do I change the HTML tag of an element inside a block?
  - id: landing_block_clonecard
    intent: Clone a card in a block
    question: How do I duplicate a card inside a block?
  - id: landing_block_getContentFromRepository
    intent: Get a block's HTML from the repository
    question: How do I fetch the raw HTML of a block from the repository?
  - id: landing_block_getbyid
    intent: Get a landing block by ID
    question: How do I fetch one block of a landing page by its ID?
  - id: landing_block_getcontent
    intent: Get a block's ready HTML
    question: How do I get the ready HTML of a block with its resources?
  - id: landing_block_getlist
    intent: List the blocks of a landing page
    question: How do I list all the blocks on a landing page?
  phrasing_ops: 99
  slug: bitrix24-sites-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Tasks API from Bitrix24 — 114 operation(s) for tasks.
  name: Bitrix24 Tasks API
  slug: bitrix24-tasks-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Telephony API from Bitrix24 — 30 operation(s) for telephony.
  name: Bitrix24 Telephony API
  phrasing_intents:
  - id: telephony_call_attachTranscription
    intent: Attach a transcription to a call
    question: How do I add a transcript of what was said on a call to its record?
  - id: telephony_externalCall_attachRecord
    intent: Attach a recording to a call
    question: How do I attach an audio recording to a completed call?
  - id: telephony_externalCall_finish
    intent: End an external call and log it
    question: How do I end an external call and log it in the telephony statistics?
  - id: telephony_externalCall_hide
    intent: Hide a call card for a user
    question: How do I hide the call card for a user?
  - id: telephony_externalCall_register
    intent: Register an external call
    question: How do I register an external call so it shows up in telephony?
  - id: telephony_externalCall_searchCrmEntities
    intent: Find a client in CRM by phone number
    question: How do I find the company or contact in CRM for a phone number?
  - id: telephony_externalCall_show
    intent: Show a call card to a user
    question: How do I show the call card to a user?
  - id: telephony_externalLine_add
    intent: Add an external line
    question: How do I add an external phone line to the telephony app?
  phrasing_ops: 30
  slug: bitrix24-telephony-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Time Management API from Bitrix24 — 15 operation(s) for time management.
  name: Bitrix24 Time Management API
  phrasing_intents:
  - id: timeman_close
    intent: End the current workday
    question: How do I close the workday for a user?
  - id: timeman_networkrange_check
    intent: Check if an IP is in the office network
    question: Is a given IP address inside the office network range?
  - id: timeman_networkrange_get
    intent: Get the office network address ranges
    question: What IP ranges are set for the office network?
  - id: timeman_networkrange_set
    intent: Set the office network address ranges
    question: How do I define which IP ranges count as the office network?
  - id: timeman_open
    intent: Start a new workday
    question: How do I start a new workday for a user?
  - id: timeman_pause
    intent: Pause the current workday
    question: How do I pause a user's workday?
  - id: timeman_schedule_get
    intent: Get a work schedule
    question: What are the hours of a particular work schedule?
  - id: timeman_settings
    intent: Get a user's work time settings
    question: What work time settings does a user have?
  phrasing_ops: 15
  slug: bitrix24-time-management-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Trade Catalog API from Bitrix24 — 167 operation(s) for trade catalog.
  name: Bitrix24 Trade Catalog API
  slug: bitrix24-trade-catalog-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Universal Lists API from Bitrix24 — 19 operation(s) for universal lists.
  name: Bitrix24 Universal Lists API
  phrasing_intents:
  - id: lists_add
    intent: Create a universal list
    question: How do I create a new universal list for storing custom data?
  - id: lists_delete
    intent: Delete a universal list
    question: How do I remove a universal list from an information block type?
  - id: lists_element_add
    intent: Add an element to a universal list
    question: How do I add a new item to a universal list?
  - id: lists_element_delete
    intent: Delete an element from a universal list
    question: How do I remove an item from a universal list?
  - id: lists_element_get
    intent: Get elements from a universal list
    question: How do I fetch all items in a universal list?
  - id: lists_element_get_file_url
    intent: Get a file path from a universal list element
    question: How do I get the file path stored on a universal list element?
  - id: lists_element_update
    intent: Update a universal list element
    question: How do I change an existing item in a universal list?
  - id: lists_field_add
    intent: Add a field to a universal list
    question: How do I add a new field to a universal list?
  phrasing_ops: 19
  slug: bitrix24-universal-lists-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The User Consent API from Bitrix24 — 3 operation(s) for user consent.
  name: Bitrix24 User Consent API
  phrasing_intents:
  - id: userconsent_agreement_list
    intent: List user consent agreements
    question: Which user consent agreements exist in Bitrix24?
  - id: userconsent_agreement_text
    intent: Get the text of a consent agreement
    question: What does a specific user consent agreement actually say?
  - id: userconsent_consent_add
    intent: Record a user's consent to an agreement
    question: How do I record that a user agreed to an agreement?
  phrasing_ops: 3
  slug: bitrix24-user-consent-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Users API from Bitrix24 — 8 operation(s) for users.
  name: Bitrix24 Users API
  phrasing_intents:
  - id: user_current
    intent: Get information about the current user
    question: Who am I logged in as in Bitrix24?
  - id: user_fields
    intent: List the standard user field names
    question: Which standard fields are available on Bitrix24 users?
  - id: user_search
    intent: Search users by personal data
    question: How do I find a colleague by first name or last name?
  - id: user_userfield_add
    intent: Add a custom user field
    question: How do I add a custom field to Bitrix24 users?
  - id: user_userfield_delete
    intent: Delete a custom user field
    question: How do I remove a custom field from users?
  - id: user_userfield_file_get
    intent: Get a file stored in a user field (not operational)
    question: Can I retrieve a file saved in a user field?
  - id: user_userfield_list
    intent: List custom user fields
    question: Which custom fields have been added to users?
  - id: user_userfield_update
    intent: Update a custom user field
    question: How do I rename an existing user field?
  phrasing_ops: 8
  slug: bitrix24-users-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Vibe API from Bitrix24 — 4 operation(s) for vibe.
  name: Bitrix24 Vibe API
  phrasing_intents:
  - id: landing_repowidget_debug
    intent: Turn on debug mode for app widgets
    question: How do I get more Vue console errors for my app's widgets?
  - id: landing_repowidget_getlist
    intent: List widgets for the Vibe start page
    question: Which widgets are available for the Vibe start page?
  - id: landing_repowidget_register
    intent: Add a widget to the Vibe start page
    question: How do I add a widget to the Vibe start page?
  - id: landing_repowidget_unregister
    intent: Remove a widget from the Vibe start page
    question: How do I remove a widget from the Vibe start page?
  phrasing_ops: 4
  slug: bitrix24-vibe-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Widgets API from Bitrix24 — 12 operation(s) for widgets.
  name: Bitrix24 Widgets API
  phrasing_intents:
  - id: BX24_placement_bindEvent
    intent: Register an event handler for a placement
    question: How do I register a callback to handle an event fired by a placement?
  - id: BX24_placement_call
    intent: Call a registered placement command
    question: How do I invoke a registered interface command from a placement?
  - id: BX24_placement_getInterface
    intent: List available placement commands and events
    question: Which commands and events can my placement handle?
  - id: BX24_placement_info
    intent: Get the context of a placement call
    question: What does the placement info call return about where the widget was embedded?
  - id: placement_bind
    intent: Register a widget placement handler
    question: How do I add a widget to a placement location?
  - id: placement_get
    intent: List registered widget placement handlers
    question: Which widget handlers have been registered for my placement?
  - id: placement_list
    intent: List embed locations for an application
    question: Where can my application be embedded?
  - id: placement_unbind
    intent: Remove a widget placement handler
    question: How do I remove a widget handler from a placement?
  phrasing_ops: 12
  slug: bitrix24-widgets-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Mail API from Bitrix24 — 24 operation(s) for mail.
  name: Bitrix24 Mail API
  phrasing_intents:
  - id: postMailMailboxGet
    intent: Get a mail server mailbox
    question: Can I look up the configuration of a mailbox by its ID?
  - id: postMailMailboxList
    intent: List mailboxes
    question: Which mailboxes exist in my account?
  - id: postMailMailboxSenders
    intent: List senders across mailboxes
    question: Who are the senders across my mailboxes?
  - id: postMailMessageGet
    intent: Get an e-mail message
    question: Can I read one email by its ID?
  - id: postMailMessageList
    intent: List emails
    question: Which emails are in a mailbox?
  - id: postMailMessageSend
    intent: Send an email
    question: Can I send an email from my own address?
  - id: postMailMessageReply
    intent: Reply to an email
    question: Can I reply to an email from my own address?
  - id: postMailMessageForward
    intent: Forward an email
    question: Can I forward an email to a new recipient?
  phrasing_ops: 24
  slug: bitrix24-mail-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Note API from Bitrix24 — 25 operation(s) for note.
  name: Bitrix24 Note API
  phrasing_intents:
  - id: postNoteDocumentSearchList
    intent: Find documents by text
    question: How do I search documents by text?
  - id: postNoteDocumentTreeList
    intent: List a knowledge base's document tree
    question: How do I see the folder tree of a knowledge base?
  - id: postNoteCollectionList
    intent: List knowledge bases
    question: What knowledge bases do I have?
  - id: postNoteCollectionGet
    intent: Get a knowledge base
    question: How do I read the details of one knowledge base?
  - id: postNoteCollectionAdd
    intent: Create a knowledge base
    question: How do I create a new knowledge base?
  - id: postNoteCollectionUpdate
    intent: Rename a knowledge base
    question: How do I rename a knowledge base?
  - id: postNoteCollectionArchive
    intent: Archive a knowledge base
    question: How do I archive a knowledge base?
  - id: postNoteCollectionDelete
    intent: Move a knowledge base to the shopping cart
    question: How do I move a knowledge base to the shopping cart?
  phrasing_ops: 25
  slug: bitrix24-note-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: aiassistant module methods
  name: Bitrix24 Aiassistant API
  slug: bitrix24-aiassistant-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Batch API from Bitrix24 — 1 operation(s) for batch.
  name: Bitrix24 Batch API
  slug: bitrix24-batch-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: bizprocdesigner module methods
  name: Bitrix24 Bizprocdesigner API
  slug: bitrix24-bizprocdesigner-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: call module methods
  name: Bitrix24 Call API
  slug: bitrix24-call-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: catalog module methods
  name: Bitrix24 Catalog API
  slug: bitrix24-catalog-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: disk module methods
  name: Bitrix24 Disk API
  slug: bitrix24-disk-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: forum module methods
  name: Bitrix24 Forum API
  slug: bitrix24-forum-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: humanresources module methods
  name: Bitrix24 Humanresources API
  slug: bitrix24-humanresources-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: iblock module methods
  name: Bitrix24 Iblock API
  slug: bitrix24-iblock-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: landing module methods
  name: Bitrix24 Landing API
  slug: bitrix24-landing-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: main module methods
  name: Bitrix24 Main API
  slug: bitrix24-main-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: rest module methods
  name: Bitrix24 Rest API
  slug: bitrix24-rest-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: socialnetwork module methods
  name: Bitrix24 Socialnetwork API
  slug: bitrix24-socialnetwork-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: timeman module methods
  name: Bitrix24 Timeman API
  slug: bitrix24-timeman-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: vibecodeconnector module methods
  name: Bitrix24 Vibecodeconnector API
  slug: bitrix24-vibecodeconnector-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Ecommerce API from Bitrix24 — 139 operation(s) for ecommerce.
  name: Bitrix24 Ecommerce API
  slug: bitrix24-ecommerce-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The Work Groups API from Bitrix24 — 39 operation(s) for work groups.
  name: Bitrix24 Work Groups API
  phrasing_intents:
  - id: feature_access
    intent: Check a user's access to a group feature
    question: Does the current user have permission to perform an operation in a workgroup?
  - id: socialnetwork_api_workgroup_get
    intent: Get a workgroup or project
    question: How do I look up a workgroup by its ID?
  - id: socialnetwork_api_workgroup_list
    intent: List workgroups
    question: Which workgroups exist on my account?
  - id: tasks_api_scrum_backlog_add
    intent: Create a Scrum backlog
    question: How do I create a backlog for a Scrum group?
  - id: tasks_api_scrum_backlog_delete
    intent: Delete a Scrum backlog
    question: What happens to a Scrum backlog when I delete it?
  - id: tasks_api_scrum_backlog_get
    intent: Get a Scrum backlog
    question: How do I get the fields of a Scrum backlog by its ID?
  - id: tasks_api_scrum_backlog_getFields
    intent: List fields for a Scrum backlog
    question: Which fields can I set on a Scrum backlog?
  - id: tasks_api_scrum_backlog_update
    intent: Update a Scrum backlog
    question: How do I rename a Scrum backlog?
  phrasing_ops: 39
  slug: bitrix24-work-groups-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The event-log API from Bitrix24, for event-log.
  name: Bitrix24 Event Log API
  phrasing_intents:
  - id: main_eventlog_field_get
    intent: Get the description of an event log field
    question: What does a particular event log field mean?
  - id: main_eventlog_field_list
    intent: List event log fields
    question: Which fields are logged in the event log?
  - id: main_eventlog_get
    intent: Get one event log entry
    question: What happened in a single event log entry?
  - id: main_eventlog_list
    intent: List event log entries
    question: Which events have been logged in Bitrix24?
  - id: main_eventlog_tail
    intent: Get new event log entries
    question: What new events have been logged since my last read?
  phrasing_ops: 5
  slug: bitrix24-event-log-api
- baseURL: https://{installation}.bitrix24.com/rest/
  baseurl_source: declared
  description: The General API from Bitrix24, for general.
  name: Bitrix24 General API
  phrasing_intents:
  - id: batch
    intent: Send many requests in one call
    question: How do I run several Bitrix24 API calls in a single request?
  phrasing_ops: 1
  slug: bitrix24-general-api
artifact_total: 110
collections:
- collection_type: open
  name: Bitrix24 REST BIconnector API
  slug: open-bitrix24-biconnector-api
- collection_type: open
  name: Bitrix24 REST BIconnector Business Processes API
  slug: open-bitrix24-business-processes-api
- collection_type: open
  name: Bitrix24 REST BIconnector Calendar API
  slug: open-bitrix24-calendar-api
- collection_type: open
  name: Bitrix24 REST BIconnector Chatbots API
  slug: open-bitrix24-chatbots-api
- collection_type: open
  name: Bitrix24 REST BIconnector Chats API
  slug: open-bitrix24-chats-api
- collection_type: open
  name: Bitrix24 REST BIconnector Company Structure API
  slug: open-bitrix24-company-structure-api
- collection_type: open
  name: Bitrix24 REST BIconnector CoPilot / AI API
  slug: open-bitrix24-copilot-ai-api
- collection_type: open
  name: Bitrix24 REST BIconnector CRM API
  slug: open-bitrix24-crm-api
- collection_type: open
  name: Bitrix24 REST BIconnector Data Storage API
  slug: open-bitrix24-data-storage-api
- collection_type: open
  name: Bitrix24 REST BIconnector Deprecated Methods API
  slug: open-bitrix24-deprecated-methods-api
- collection_type: open
  name: Bitrix24 REST BIconnector Document Generator API
  slug: open-bitrix24-document-generator-api
- collection_type: open
  name: Bitrix24 REST BIconnector Drive API
  slug: open-bitrix24-drive-api
- collection_type: open
  name: Bitrix24 REST BIconnector E-Commerce API
  slug: open-bitrix24-e-commerce-api
- collection_type: open
  name: Bitrix24 REST BIconnector Events API
  slug: open-bitrix24-events-api
- collection_type: open
  name: Bitrix24 REST BIconnector General Methods API
  slug: open-bitrix24-general-methods-api
- collection_type: open
  name: Bitrix24 REST BIconnector Mail Services API
  slug: open-bitrix24-mail-services-api
- collection_type: open
  name: Bitrix24 REST BIconnector Message Providers API
  slug: open-bitrix24-message-providers-api
- collection_type: open
  name: Bitrix24 REST BIconnector News Feed API
  slug: open-bitrix24-news-feed-api
- collection_type: open
  name: Bitrix24 REST BIconnector Online Booking API
  slug: open-bitrix24-online-booking-api
- collection_type: open
  name: Bitrix24 REST BIconnector Open Lines API
  slug: open-bitrix24-open-lines-api
- collection_type: open
  name: Bitrix24 REST BIconnector Payment Systems API
  slug: open-bitrix24-payment-systems-api
- collection_type: open
  name: Bitrix24 REST BIconnector Polls API
  slug: open-bitrix24-polls-api
- collection_type: open
  name: Bitrix24 REST BIconnector REST v3 API
  slug: open-bitrix24-rest-v3-api
- collection_type: open
  name: Bitrix24 REST BIconnector Signature API
  slug: open-bitrix24-signature-api
- collection_type: open
  name: Bitrix24 REST BIconnector Sites API
  slug: open-bitrix24-sites-api
- collection_type: open
  name: Bitrix24 REST BIconnector Tasks API
  slug: open-bitrix24-tasks-api
- collection_type: open
  name: Bitrix24 REST BIconnector Telephony API
  slug: open-bitrix24-telephony-api
- collection_type: open
  name: Bitrix24 REST BIconnector Time Management API
  slug: open-bitrix24-time-management-api
- collection_type: open
  name: Bitrix24 REST BIconnector Trade Catalog API
  slug: open-bitrix24-trade-catalog-api
- collection_type: open
  name: Bitrix24 REST BIconnector Universal Lists API
  slug: open-bitrix24-universal-lists-api
- collection_type: open
  name: Bitrix24 REST BIconnector User Consent API
  slug: open-bitrix24-user-consent-api
- collection_type: open
  name: Bitrix24 REST BIconnector Users API
  slug: open-bitrix24-users-api
- collection_type: open
  name: Bitrix24 REST BIconnector Vibe API
  slug: open-bitrix24-vibe-api
- collection_type: open
  name: Bitrix24 REST BIconnector Widgets API
  slug: open-bitrix24-widgets-api
- collection_type: open
  name: Bitrix24 REST BIconnector Workgroups API
  slug: open-bitrix24-workgroups-api
- collection_type: open
  name: Bitrix24 REST API
  slug: open-bitrix24
common:
- group: agent
  href: https://artifacts.apis.io/bitrix24/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/well-known/bitrix24-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitrix24-security.txt
- group: design
  href: https://artifacts.apis.io/bitrix24/rules/bitrix24-rules.yml
  title: ''
  type: Spectral
  url: rules/bitrix24-rules.yml
- group: design
  href: https://artifacts.apis.io/bitrix24/json-ld/bitrix24-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bitrix24-context.jsonld
- group: design
  href: https://artifacts.apis.io/bitrix24/vocabulary/bitrix24-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bitrix24-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bitrix24/data-model/bitrix24-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bitrix24-data-model.yml
- group: design
  href: https://artifacts.apis.io/bitrix24/errors/bitrix24-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bitrix24-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bitrix24/conformance/bitrix24-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitrix24-conformance.yml
- group: other
  href: https://artifacts.apis.io/bitrix24/overlays/bitrix24-biconnector-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bitrix24-biconnector-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bitrix24/llms/bitrix24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitrix24-llms.txt
- group: agent
  href: https://artifacts.apis.io/bitrix24/mcp/bitrix24-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bitrix24-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/well-known/bitrix24-training-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bitrix24-training-security.txt
- group: agent
  href: https://artifacts.apis.io/bitrix24/well-known/bitrix24-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bitrix24-well-known.yml
- group: other
  href: https://artifacts.apis.io/bitrix24/hosts/bitrix24-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bitrix24-hosts.yml
- group: build
  href: https://artifacts.apis.io/bitrix24/integrations/bitrix24-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bitrix24-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitrix24.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bitrix24.com/
- group: auth
  title: ''
  type: Security
  url: https://www.bitrix24.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitrix24.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.bitrix24.com/api-reference/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.bitrix24.com/first-steps/index.html
- group: other
  href: https://artifacts.apis.io/bitrix24/capabilities/bitrix24-capability-edges.yml
  title: Bitrix24 Business Capability Map
  type: CapabilityMap
  url: capabilities/bitrix24-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bitrix24/agentic-access/bitrix24-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitrix24-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/security/bitrix24-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bitrix24-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/security/bitrix24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitrix24-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/authentication/bitrix24-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitrix24-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitrix24/scopes/bitrix24-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bitrix24-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitrix24.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.bitrix24.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.bitrix24.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bitrix24.com/prices/
- group: start
  title: ''
  type: Signup
  url: https://www.bitrix24.com/create.php
- group: learn
  title: ''
  type: Training
  url: https://training.bitrix24.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitrix24
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bitrix24
- group: agent
  title: ''
  type: LlmsText
  url: https://apidocs.bitrix24.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.bitrix24.com/about/blogs/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bitrix24/templates-mcp
created: '2026-05-11'
description: Bitrix24 is an all-in-one collaboration and business management suite that combines CRM, tasks and projects, contact center, telephony, documents, websites, and HR tooling in a single platform delivered as SaaS or self-hosted. The Bitrix24 REST API exposes more than a thousand methods across CRM, tasks, telephony, calendar, disk, and user management, callable via inbound webhooks or OAuth 2.0 marketplace applications. API endpoints live under each tenant at https://{installation}.bitrix24.com/rest/.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitrix24.png
json_schemas:
- name: bitrix.bizprocdesigner.blocktypedto
  property_count: 12
  slug: bitrix24-bitrix-bizprocdesigner-blocktypedto
- name: bitrix.bizprocdesigner.templatedto
  property_count: 10
  slug: bitrix24-bitrix-bizprocdesigner-templatedto
- name: bitrix.catalog.productdto
  property_count: 48
  slug: bitrix24-bitrix-catalog-productdto
- name: bitrix.crm.formdto
  property_count: 25
  slug: bitrix24-bitrix-crm-formdto
- name: bitrix.main.eventlogdto
  property_count: 13
  slug: bitrix24-bitrix-main-eventlogdto
- name: BitrixResponse
  property_count: 4
  slug: bitrix24-bitrix-response
- name: bitrix.tasks.taskdto
  property_count: 95
  slug: bitrix24-bitrix-tasks-taskdto
jsonld:
- class_count: 3
  name: Bitrix24 Context
  property_count: 14
  slug: bitrix24-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp-dev.bitrix24.tech over HTTP.
  name: Bitrix24 MCP Server
  slug: bitrix24
- description: Remote MCP server at mcp.bitrix24.com over HTTP.
  name: Bitrix24 MCP Server
  slug: bitrix24-2
modified: '2026-05-11'
name: Bitrix24
nav: Providers
network: true
overview: 'Bitrix24 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including BIconnector API, Business Processes API, Calendar API, and 51 more. Tagged areas include CRM, Collaboration, Project Management, Task, and Telephony.


  The Bitrix24 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bitrix24''s developer surface includes API reference, getting-started guide, authentication, documentation, pricing, signup flow, training material, and 31 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Bitrix24 API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 13
  slug: bitrix24-rules
scopes:
- name: Bitrix24 Scopes
  scope_count: 51
  slug: bitrix24-scopes
  summary_line: 51 scopes · authorizationCode
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 18.8
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 48.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.26
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 68.5
      derived: 0
      marker_coverage: 61.1
      total: 54
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/bitrix24/bitrix24-2026-06-20T173320.png
security:
- kind: authentication
  name: Bitrix24 Authentication
  slug: bitrix24-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Bitrix24 Domain Security
  slug: bitrix24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bitrix24 Vulnerability Disclosure
  slug: bitrix24-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: bitrix24-add-item-to-cart
  slug: bitrix24-add-item-to-cart
  url: https://artifacts.apis.io/bitrix24/skills/bitrix24-add-item-to-cart.md
- name: bitrix24-add-payment-system
  slug: bitrix24-add-payment-system
  url: https://artifacts.apis.io/bitrix24/skills/bitrix24-add-payment-system.md
- name: bitrix24-bind-unbind-event
  slug: bitrix24-bind-unbind-event
  url: https://artifacts.apis.io/bitrix24/skills/bitrix24-bind-unbind-event.md
- name: bitrix24-create-trade-catalog
  slug: bitrix24-create-trade-catalog
  url: https://artifacts.apis.io/bitrix24/skills/bitrix24-create-trade-catalog.md
slug: bitrix24
tags:
- CRM
- Collaboration
- Project Management
- Task
- Telephony
- Contact Center
- Document Management
- Human Resources
- Business Suite
website: https://www.bitrix24.com
---
