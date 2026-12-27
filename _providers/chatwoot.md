---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 109
  human_in_the_loop: 0
  name: Chatwoot Agentic Access
  operation_count: 187
  slug: chatwoot-agentic-access
  summary_line: 187 operations · 109 acting
api_count: 4
apis:
- description: The Client API is designed for building custom messaging interfaces for end users. Authenticates using inbox identifiers and contact identifiers rather than user tokens. Supports conversation creation
  name: Chatwoot Client API
  slug: client-api
- description: The Platform API is used to manage Chatwoot installations at the super admin level, including managing accounts, users, and installation-wide settings. Requires Platform App access tokens from the Sup
  name: Chatwoot Platform API
  slug: platform-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Account-specific Agent Bots
  name: Chatwoot Account AgentBots API
  phrasing_intents:
  - id: list-all-account-agent-bots
    intent: List agent bots in an account
    question: Which agent bots are available in my account?
  - id: create-an-account-agent-bot
    intent: Create an agent bot
    question: How do I add a new agent bot to my account?
  - id: get-details-of-a-single-account-agent-bot
    intent: Get an agent bot
    question: What are the details of one agent bot?
  - id: update-an-account-agent-bot
    intent: Update an agent bot
    question: Can I change an agent bot's webhook URL?
  - id: delete-an-account-agent-bot
    intent: Delete an agent bot
    question: How do I remove an agent bot from my account?
  phrasing_ops: 5
  slug: chatwoot-account-agentbots-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: The Account API from Chatwoot — 1 operation(s) for account.
  name: Chatwoot Account API
  phrasing_intents:
  - id: get-account-details
    intent: Get an account's details
    question: What are the details of my account?
  - id: update-account
    intent: Update an account's settings
    question: How do I change my account's support email?
  phrasing_ops: 2
  slug: chatwoot-account-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Account user management APIs
  name: Chatwoot Account Users API
  phrasing_intents:
  - id: list-all-account-users
    intent: List users of an account
    question: Who are the users of my account?
  - id: create-an-account-user
    intent: Add a user to an account
    question: How do I add a new person to my account?
  - id: delete-an-account-user
    intent: Remove a user from an account
    question: How do I remove someone from my account?
  phrasing_ops: 3
  slug: chatwoot-account-users-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Account management APIs
  name: Chatwoot Accounts API
  phrasing_intents:
  - id: create-an-account
    intent: Create a new account
    question: How do I create a new account in Chatwoot?
  - id: get-details-of-an-account
    intent: Get an account's details
    question: What are the details of a particular account?
  - id: update-an-account
    intent: Update an account
    question: Can I change an account's support email or limits?
  - id: delete-an-account
    intent: Delete an account
    question: How do I delete an account?
  phrasing_ops: 4
  slug: chatwoot-accounts-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Bot integrations
  name: Chatwoot AgentBots API
  phrasing_intents:
  - id: list-all-agent-bots
    intent: List agent bots
    question: Which agent bots are available in my account?
  - id: create-an-agent-bot
    intent: Create an agent bot
    question: How do I add a new agent bot that replies to conversations?
  - id: get-details-of-a-single-agent-bot
    intent: Get an agent bot
    question: What are the details of one agent bot?
  - id: update-an-agent-bot
    intent: Update an agent bot
    question: How do I change the outgoing URL of an existing agent bot?
  - id: delete-an-agent-bot
    intent: Delete an agent bot
    question: How do I remove an agent bot?
  phrasing_ops: 5
  slug: chatwoot-agentbots-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Agent management APIs
  name: Chatwoot Agents API
  phrasing_intents:
  - id: get-account-agents
    intent: List agents in an account
    question: Which agents are set up in my account?
  - id: add-new-agent-to-account
    intent: Add an agent to an account
    question: How do I add a new agent to my account?
  - id: update-agent-in-account
    intent: Change an agent's role or availability
    question: Can I change an existing agent's role?
  - id: delete-agent-from-account
    intent: Remove an agent from an account
    question: How do I remove an agent from my account?
  phrasing_ops: 4
  slug: chatwoot-agents-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: The Audit Logs API from Chatwoot — 1 operation(s) for audit logs.
  name: Chatwoot Audit Logs API
  phrasing_intents:
  - id: get-account-audit-logs
    intent: List an account's audit log entries
    question: Who changed settings in my account and when?
  phrasing_ops: 1
  slug: chatwoot-audit-logs-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Workflow automation rules
  name: Chatwoot Automation Rule API
  phrasing_intents:
  - id: get-account-automation-rule
    intent: List an account's automation rules
    question: Which automation rules are set up in my account?
  - id: add-new-automation-rule-to-account
    intent: Create an automation rule
    question: How do I auto-label conversations that contain certain words?
  - id: get-details-of-a-single-automation-rule
    intent: Get one automation rule
    question: What conditions and actions does a particular rule use?
  - id: update-automation-rule-in-account
    intent: Update an automation rule
    question: Can I change the conditions of an existing automation rule?
  - id: delete-automation-rule-from-account
    intent: Delete an automation rule
    question: How do I remove an automation rule I no longer use?
  phrasing_ops: 5
  slug: chatwoot-automation-rule-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Pre-defined responses for common queries
  name: Chatwoot Canned Responses API
  phrasing_intents:
  - id: get-account-canned-response
    intent: List canned responses in an account
    question: What canned responses are saved in my account?
  - id: add-new-canned-response-to-account
    intent: Add a canned response to an account
    question: How do I add a new quick reply snippet to my account?
  - id: update-canned-response-in-account
    intent: Update a canned response in an account
    question: Can I edit the text of a canned response?
  - id: delete-canned-response-from-account
    intent: Remove a canned response from an account
    question: How do I delete a canned response from my account?
  phrasing_ops: 4
  slug: chatwoot-canned-responses-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Manage contact labels
  name: Chatwoot Contact Labels API
  phrasing_intents:
  - id: list-all-labels-of-a-contact
    intent: List labels on a contact
    question: Which labels are set on a particular contact?
  - id: contact-add-labels
    intent: Replace a contact's labels
    question: How do I tag a contact with new labels?
  phrasing_ops: 2
  slug: chatwoot-contact-labels-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Public contact APIs
  name: Chatwoot Contacts API
  phrasing_intents:
  - id: create-a-contact
    intent: Create a contact in an inbox
    question: How do I add a new contact to an inbox through the API?
  - id: get-details-of-a-contact
    intent: Get a contact's details
    question: What are the details of a contact in an inbox?
  - id: update-a-contact
    intent: Update a contact's attributes
    question: How do I change a contact's email or phone number?
  phrasing_ops: 3
  slug: chatwoot-contacts-api-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Contact management APIs
  name: Chatwoot Contacts API
  phrasing_intents:
  - id: contactList
    intent: List resolved contacts in an account
    question: Which contacts in my account have an email, phone or identifier?
  - id: contactCreate
    intent: Create a contact
    question: How do I add a new contact to an inbox?
  - id: contactDetails
    intent: Get a contact
    question: What email and phone does a particular contact have?
  - id: contactUpdate
    intent: Update a contact
    question: How do I change a contact's phone number?
  - id: contactDelete
    intent: Delete a contact
    question: How do I remove a contact from my account?
  - id: contactConversations
    intent: List a contact's conversations
    question: What conversations has a contact had?
  - id: contactSearch
    intent: Search resolved contacts
    question: How do I find a contact by email?
  - id: contactFilter
    intent: Filter contacts with custom criteria
    question: Can I filter contacts by a custom filter expression?
  phrasing_ops: 11
  slug: chatwoot-contacts-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: The Conversation API from Chatwoot — 1 operation(s) for conversation.
  name: Chatwoot Conversation API
  phrasing_intents:
  - id: getConversationMessages
    intent: List messages in a conversation
    question: How do I read the message history of a conversation?
  phrasing_ops: 1
  slug: chatwoot-conversation-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Manage conversation assignments
  name: Chatwoot Conversation Assignments API
  phrasing_intents:
  - id: assign-a-conversation
    intent: Assign a conversation to an agent or team
    question: How do I assign a support conversation to a specific agent?
  phrasing_ops: 1
  slug: chatwoot-conversation-assignments-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Public conversation APIs
  name: Chatwoot Conversations API
  phrasing_intents:
  - id: create-a-conversation
    intent: Start a conversation with a contact
    question: How do I open a new conversation with a customer?
  - id: list-all-contact-conversations
    intent: List a contact's conversations
    question: What conversations has a particular contact had in my inbox?
  - id: get-single-conversation
    intent: Get one conversation
    question: What are the details of a specific conversation?
  - id: resolve-conversation
    intent: Mark a conversation as resolved
    question: How do I close a conversation as resolved?
  - id: toggle-typing-status
    intent: Toggle typing status in a conversation
    question: How do I show a contact that I'm typing in a conversation?
  - id: update-last-seen
    intent: Update when a contact last saw a conversation
    question: How do I update the last seen time for a contact in a conversation?
  phrasing_ops: 6
  slug: chatwoot-conversations-api-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Conversation management APIs
  name: Chatwoot Conversations API
  phrasing_intents:
  - id: conversationListMeta
    intent: Get open, unassigned and total conversation counts
    question: How many conversations are open versus unassigned in my account?
  - id: conversationList
    intent: List conversations
    question: Which conversations are assigned to a particular agent or team?
  - id: newConversation
    intent: Create a conversation from an API source
    question: How do I start a new conversation from an API channel?
  - id: conversationFilter
    intent: Filter conversations with a custom filter
    question: Can I filter conversations by a custom filter and page through the results?
  - id: get-details-of-a-conversation
    intent: Get a conversation and its messages
    question: What messages are in a specific conversation?
  - id: update-conversation
    intent: Change a conversation's priority or SLA policy
    question: Can I change the priority of an existing conversation?
  - id: toggle-status-of-a-conversation
    intent: Open, close or snooze a conversation
    question: How do I close a conversation that is still open?
  - id: toggle-priority-of-a-conversation
    intent: Toggle a conversation's priority
    question: How do I toggle the priority flag on a conversation using the toggle endpoint?
  phrasing_ops: 16
  slug: chatwoot-conversations-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Customer satisfaction survey
  name: Chatwoot CSAT Survey Page API
  phrasing_intents:
  - id: get-csat-survey-page
    intent: Get the CSAT survey page for a conversation
    question: How do I show a customer a satisfaction survey after a conversation?
  phrasing_ops: 1
  slug: chatwoot-csat-survey-page-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Custom fields for contacts and conversations
  name: Chatwoot Custom Attributes API
  phrasing_intents:
  - id: get-account-custom-attribute
    intent: List custom attributes in an account
    question: What custom attributes are defined in my account?
  - id: add-new-custom-attribute-to-account
    intent: Add a custom attribute to an account
    question: How do I add a custom field to contacts or conversations?
  - id: get-details-of-a-single-custom-attribute
    intent: Get a custom attribute
    question: What type and values does a custom attribute have?
  - id: update-custom-attribute-in-account
    intent: Update a custom attribute
    question: Can I change the values or type of an existing custom attribute?
  - id: delete-custom-attribute-from-account
    intent: Remove a custom attribute
    question: How do I delete a custom attribute I no longer use?
  phrasing_ops: 5
  slug: chatwoot-custom-attributes-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Saved filters for conversations
  name: Chatwoot Custom Filters API
  phrasing_intents:
  - id: list-all-filters
    intent: List custom filters
    question: What custom filters have I saved in a category?
  - id: create-a-custom-filter
    intent: Create a custom filter
    question: How do I save a frequently used search as a custom filter?
  - id: get-details-of-a-single-custom-filter
    intent: Get a custom filter
    question: What query does a particular custom filter use?
  - id: update-a-custom-filter
    intent: Update a custom filter
    question: How do I change the query of an existing custom filter?
  - id: delete-a-custom-filter
    intent: Delete a custom filter
    question: Can I remove a custom filter I no longer use?
  phrasing_ops: 5
  slug: chatwoot-custom-filters-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Knowledge base management
  name: Chatwoot Help Center API
  phrasing_intents:
  - id: add-new-portal-to-account
    intent: Create a help center portal
    question: How do I create a help center portal with its own domain?
  - id: get-portal
    intent: List help center portals
    question: Which help center portals exist in my account?
  - id: update-portal-to-account
    intent: Update a help center portal
    question: Can I change the header text or page title of an existing portal?
  - id: get-details-of-a-single-portal
    intent: Get a help center portal
    question: What are the settings of one help center portal?
  - id: add-new-category-to-account
    intent: Add a category to a help center
    question: How do I create a category in a help center portal?
  - id: add-new-article-to-account
    intent: Add an article to a help center
    question: How do I add a help article to a help center portal?
  phrasing_ops: 6
  slug: chatwoot-help-center-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: The Inbox API API from Chatwoot — 1 operation(s) for inbox api.
  name: Chatwoot Inbox API
  phrasing_intents:
  - id: get-details-of-a-inbox
    intent: Get an inbox's details
    question: What is the name and type of a given inbox?
  phrasing_ops: 1
  slug: chatwoot-inbox-api-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Communication channels setup
  name: Chatwoot Inboxes API
  phrasing_intents:
  - id: listAllInboxes
    intent: List inboxes in an account
    question: Which inboxes are available in my account?
  - id: inboxCreation
    intent: Create an inbox
    question: How do I add a new inbox to my account?
  - id: GetInbox
    intent: Get an inbox
    question: What are the settings of one specific inbox?
  - id: updateInbox
    intent: Update an inbox
    question: How do I change an existing inbox's settings?
  - id: deleteInbox
    intent: Delete an inbox
    question: How do I remove an inbox from my account?
  - id: getInboxAgentBot
    intent: Check an inbox's agent bot
    question: Is there an agent bot attached to this inbox?
  - id: updateAgentBot
    intent: Add or remove an inbox's agent bot
    question: How do I attach an agent bot to an inbox?
  - id: get-inbox-members
    intent: List agents in an inbox
    question: Which agents have access to a particular inbox?
  phrasing_ops: 14
  slug: chatwoot-inboxes-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Third-party integrations
  name: Chatwoot Integrations API
  phrasing_intents:
  - id: get-details-of-all-integrations
    intent: List an account's integrations
    question: Which integrations are available for my account?
  - id: create-an-integration-hook
    intent: Create an integration hook
    question: How do I connect an app to an inbox with a webhook?
  - id: update-an-integrations-hook
    intent: Update an integration hook
    question: How do I turn an integration hook on or off?
  - id: delete-an-integration-hook
    intent: Delete an integration hook
    question: How do I remove an integration hook?
  phrasing_ops: 4
  slug: chatwoot-integrations-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Account label management APIs
  name: Chatwoot Labels API
  phrasing_intents:
  - id: list-all-labels
    intent: List labels in an account
    question: What labels are available in my account?
  - id: create-a-label
    intent: Create a label
    question: How do I create a new label for conversations?
  - id: get-details-of-a-single-label
    intent: Get a label
    question: What color and description does a specific label have?
  - id: update-a-label
    intent: Update a label
    question: Can I change the color of an existing label?
  - id: delete-a-label
    intent: Delete a label
    question: How do I remove a label from my account?
  - id: getConversationLabels
    intent: List labels on a conversation
    question: Which labels are applied to a conversation?
  - id: setConversationLabels
    intent: Set labels on a conversation
    question: How do I tag a conversation with labels?
  phrasing_ops: 7
  slug: chatwoot-labels-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Public message APIs
  name: Chatwoot Messages API
  phrasing_intents:
  - id: create-a-message
    intent: Send a message to a conversation
    question: How do I send a reply to a customer conversation?
  - id: list-all-conversation-messages
    intent: List messages in a conversation
    question: What messages have been sent in a particular conversation?
  - id: update-a-message
    intent: Edit a message in a conversation
    question: Can I edit a message I already sent in a conversation?
  phrasing_ops: 3
  slug: chatwoot-messages-api-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Message management APIs
  name: Chatwoot Messages API
  phrasing_intents:
  - id: list-all-messages
    intent: List messages in a conversation
    question: How do I read all the messages in a conversation?
  - id: create-a-new-message-in-a-conversation
    intent: Send a message to a conversation
    question: How do I reply to a conversation with a text message?
  - id: delete-a-message
    intent: Delete a message from a conversation
    question: How do I delete a message from a conversation?
  - id: update-message-status
    intent: Report a message's delivery status
    question: How do I mark an agent's message as delivered or read?
  phrasing_ops: 4
  slug: chatwoot-messages-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: User profile APIs
  name: Chatwoot Profile API
  phrasing_intents:
  - id: fetchProfile
    intent: Get my user profile
    question: What are my own user profile details in Chatwoot?
  - id: updateProfile
    intent: Update my user profile
    question: How do I change my name or avatar in Chatwoot?
  phrasing_ops: 2
  slug: chatwoot-profile-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Analytics and reporting APIs
  name: Chatwoot Reports API
  phrasing_intents:
  - id: get-account-reporting-events
    intent: List reporting events for an account
    question: What first response and resolution times have been recorded for my account?
  - id: list-all-conversation-statistics
    intent: Get an account report for a metric and date range
    question: What is the average first response time for my account this month?
  - id: list-all-conversation-statistics-summary
    intent: Get a summary of account reports
    question: Can I get a quick summary of my account's reports for a date range?
  - id: get-account-conversation-metrics
    intent: Get account conversation metrics
    question: What are the overall conversation metrics for my account?
  - id: get-agent-conversation-metrics
    intent: Get conversation metrics for an agent
    question: How is a specific agent performing in terms of response times?
  - id: get-channel-summary-report
    intent: Get conversation counts by channel type
    question: How many conversations are open, resolved or pending across each channel?
  - id: get-inbox-summary-report
    intent: Get conversation statistics per inbox
    question: How are each of my inboxes performing in terms of resolution time?
  - id: get-agent-summary-report
    intent: Get conversation statistics per agent
    question: Which agents have the fastest first response times?
  phrasing_ops: 14
  slug: chatwoot-reports-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Team management APIs
  name: Chatwoot Teams API
  phrasing_intents:
  - id: list-all-teams
    intent: List teams in an account
    question: Which teams exist in my account?
  - id: create-a-team
    intent: Create a team
    question: How do I create a new team for my agents?
  - id: get-details-of-a-single-team
    intent: Get a team's details
    question: What are the details of one team?
  - id: update-a-team
    intent: Update a team's attributes
    question: Can I rename a team or change its description?
  - id: delete-a-team
    intent: Delete a team
    question: How do I delete a team?
  - id: get-team-members
    intent: List the agents in a team
    question: Who are the agents in a particular team?
  - id: add-new-agent-to-team
    intent: Add agents to a team
    question: How do I add new agents to an existing team?
  - id: update-agents-in-team
    intent: Replace a team's agents
    question: Can I replace the whole agent list on a team?
  phrasing_ops: 9
  slug: chatwoot-teams-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: User management APIs
  name: Chatwoot Users API
  phrasing_intents:
  - id: create-a-user
    intent: Create a user account
    question: How do I create a new user account in Chatwoot?
  - id: get-details-of-a-user
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: update-a-user
    intent: Update a user's attributes
    question: How do I change a user's email or password?
  - id: delete-a-user
    intent: Delete a user account
    question: How do I delete a user account?
  - id: get-sso-url-of-a-user
    intent: Get a user's SSO login link
    question: How do I get a single sign-on link for a user?
  phrasing_ops: 5
  slug: chatwoot-users-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Event notification webhooks
  name: Chatwoot Webhooks API
  phrasing_intents:
  - id: list-all-webhooks
    intent: List an account's webhooks
    question: Which webhooks are subscribed to in my account?
  - id: create-a-webhook
    intent: Subscribe a URL to account events
    question: How do I send chat events to my own server by webhook?
  - id: update-a-webhook
    intent: Change an existing webhook
    question: Can I point an existing webhook at a different URL?
  - id: delete-a-webhook
    intent: Remove a webhook from an account
    question: Can I stop an account webhook from receiving events?
  phrasing_ops: 4
  slug: chatwoot-webhooks-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Application API - manage automation rules.
  name: Chatwoot Automation Rules API
  phrasing_intents:
  - id: listAutomationRules
    intent: List an account's automation rules
    question: Which automation rules are set up in a given account?
  - id: createAutomationRule
    intent: Create an automation rule
    question: How do I automatically assign incoming conversations to a team?
  - id: getAutomationRule
    intent: Get an automation rule
    question: What conditions and actions does a specific automation rule have?
  - id: updateAutomationRule
    intent: Update an automation rule
    question: Can I change the conditions of an existing automation rule?
  - id: deleteAutomationRule
    intent: Delete an automation rule
    question: Can I remove an automation rule I no longer use?
  phrasing_ops: 5
  slug: chatwoot-automation-rules-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Client API - end-user contact management.
  name: Chatwoot Client Contacts API
  phrasing_intents:
  - id: createClientContact
    intent: Create a contact for a public inbox
    question: How do I create a contact for a web widget inbox?
  - id: getClientContact
    intent: Get a contact for a public inbox
    question: How do I look up a contact by its identifier?
  - id: updateClientContact
    intent: Update a contact in the web widget
    question: How do I edit a visitor's profile in the web widget?
  phrasing_ops: 3
  slug: chatwoot-client-contacts-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Client API - end-user conversation management.
  name: Chatwoot Client Conversations API
  phrasing_intents:
  - id: listClientConversations
    intent: List a contact's conversations
    question: How do I see all the conversations a contact has had in a web widget?
  - id: createClientConversation
    intent: Start a conversation for a contact
    question: How do I open a new conversation with a visitor in a web widget?
  - id: toggleClientConversationStatus
    intent: Open or close a contact's conversation
    question: How do I reopen a conversation a visitor closed?
  - id: toggleClientTyping
    intent: Signal typing in a contact's conversation
    question: How do I show a visitor that I'm typing in their chat?
  - id: updateClientLastSeen
    intent: Mark a contact's conversation as seen
    question: How do I mark a visitor's conversation as read?
  phrasing_ops: 5
  slug: chatwoot-client-conversations-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Client API - end-user message management.
  name: Chatwoot Client Messages API
  phrasing_intents:
  - id: listClientMessages
    intent: List messages in a contact's conversation
    question: How do I read the messages a contact sent in a web widget conversation?
  - id: createClientMessage
    intent: Send a message to a contact's conversation
    question: How do I send a message from a web widget to a contact?
  phrasing_ops: 2
  slug: chatwoot-client-messages-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Platform API - super-admin account management.
  name: Chatwoot Platform Accounts API
  phrasing_intents:
  - id: createPlatformAccount
    intent: Create a new account
    question: How do I create a new account on my Chatwoot installation?
  - id: getPlatformAccount
    intent: Get an account
    question: How do I look up an account by its id?
  - id: updatePlatformAccount
    intent: Update an account
    question: How do I change the settings of an existing account?
  - id: deletePlatformAccount
    intent: Delete an account
    question: How do I delete an account from the installation?
  - id: listPlatformAccountUsers
    intent: List users on an account
    question: Which users are associated with an account?
  - id: createPlatformAccountUser
    intent: Add a user to an account
    question: How do I give a user access to an account?
  - id: deletePlatformAccountUser
    intent: Remove a user from an account
    question: How do I revoke someone's access to an account?
  phrasing_ops: 7
  slug: chatwoot-platform-accounts-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Platform API - super-admin agent bot management.
  name: Chatwoot Platform Agent Bots API
  phrasing_intents:
  - id: listPlatformAgentBots
    intent: List agent bots
    question: Which agent bots are configured on my Chatwoot installation?
  - id: createPlatformAgentBot
    intent: Create an agent bot
    question: How do I add a new agent bot that replies to incoming messages?
  - id: getPlatformAgentBot
    intent: Get an agent bot
    question: What are the settings of one agent bot?
  - id: updatePlatformAgentBot
    intent: Update an agent bot
    question: Can I change the name or description of an existing agent bot?
  - id: deletePlatformAgentBot
    intent: Delete an agent bot
    question: How do I remove an agent bot I no longer use?
  phrasing_ops: 5
  slug: chatwoot-platform-agent-bots-api
- baseURL: https://app.chatwoot.com
  baseurl_source: declared
  description: Platform API - super-admin user management.
  name: Chatwoot Platform Users API
  phrasing_intents:
  - id: createPlatformUser
    intent: Create a platform user
    question: How do I add a new admin user to my Chatwoot installation?
  - id: getPlatformUser
    intent: Get a platform user
    question: What are the details of a platform user?
  - id: updatePlatformUser
    intent: Update a platform user
    question: Can I change a platform user's details?
  - id: deletePlatformUser
    intent: Delete a platform user
    question: How do I remove a user from the installation?
  - id: getPlatformUserLoginLink
    intent: Get a single sign-on login link for a user
    question: How can an admin log in as another user?
  phrasing_ops: 5
  slug: chatwoot-platform-users-api
- baseURL: https://app.chatwoot.com/
  baseurl_source: declared
  description: Create, schedule, and manage campaigns. Requires an account administrator and API access enabled for the account.
  name: Chatwoot Campaigns API
  phrasing_intents:
  - id: list-campaigns
    intent: List email campaigns
    question: What email campaigns have been sent in my account?
  - id: create-campaign
    intent: Send an email campaign
    question: How do I schedule a one-off email campaign for a segment?
  - id: get-campaign
    intent: Get an email campaign
    question: What are the details of a specific email campaign?
  - id: update-campaign
    intent: Reschedule or update an email campaign
    question: Can I reschedule a one-off campaign that is already running?
  - id: delete-campaign
    intent: Delete an email campaign
    question: How do I delete an email campaign I no longer need?
  phrasing_ops: 5
  slug: chatwoot-campaigns-api
artifact_total: 198
asyncapis:
- description: ''
  name: Chatwoot Webhooks
  slug: chatwoot-webhooks
collections:
- collection_type: open
  name: Chatwoot Account AgentBots API
  slug: open-chatwoot-account-agentbots-api
- collection_type: open
  name: Chatwoot AgentBots Account API
  slug: open-chatwoot-account-api
- collection_type: open
  name: Chatwoot Account AgentBots Account Users API
  slug: open-chatwoot-account-users-api
- collection_type: open
  name: Chatwoot Account AgentBots Accounts API
  slug: open-chatwoot-accounts-api
- collection_type: open
  name: Chatwoot Account AgentBots API
  slug: open-chatwoot-agentbots-api
- collection_type: open
  name: Chatwoot Account AgentBots Agents API
  slug: open-chatwoot-agents-api
- collection_type: open
  name: Chatwoot Account AgentBots Audit Logs API
  slug: open-chatwoot-audit-logs-api
- collection_type: open
  name: Chatwoot Account AgentBots Automation Rule API
  slug: open-chatwoot-automation-rule-api
- collection_type: open
  name: Chatwoot Agents Automation Rules API
  slug: open-chatwoot-automation-rules-api
- collection_type: open
  name: Chatwoot Account AgentBots Canned Responses API
  slug: open-chatwoot-canned-responses-api
- collection_type: open
  name: Chatwoot Agents Client Contacts API
  slug: open-chatwoot-client-contacts-api
- collection_type: open
  name: Chatwoot Agents Client Conversations API
  slug: open-chatwoot-client-conversations-api
- collection_type: open
  name: Chatwoot Agents Client Messages API
  slug: open-chatwoot-client-messages-api
- collection_type: open
  name: Chatwoot API
  slug: open-chatwoot-com
- collection_type: open
  name: Chatwoot Account AgentBots Contact Labels API
  slug: open-chatwoot-contact-labels-api
- collection_type: open
  name: Chatwoot Account AgentBots Contacts API API
  slug: open-chatwoot-contacts-api-api
- collection_type: open
  name: Chatwoot Account AgentBots Contacts API
  slug: open-chatwoot-contacts-api
- collection_type: open
  name: Chatwoot Account AgentBots Conversation API
  slug: open-chatwoot-conversation-api
- collection_type: open
  name: Chatwoot Account AgentBots Conversation Assignments API
  slug: open-chatwoot-conversation-assignments-api
- collection_type: open
  name: Chatwoot Account AgentBots Conversations API API
  slug: open-chatwoot-conversations-api-api
- collection_type: open
  name: Chatwoot Account AgentBots Conversations API
  slug: open-chatwoot-conversations-api
- collection_type: open
  name: Chatwoot Account AgentBots CSAT Survey Page API
  slug: open-chatwoot-csat-survey-page-api
- collection_type: open
  name: Chatwoot Account AgentBots Custom Attributes API
  slug: open-chatwoot-custom-attributes-api
- collection_type: open
  name: Chatwoot Account AgentBots Custom Filters API
  slug: open-chatwoot-custom-filters-api
- collection_type: open
  name: Chatwoot Account AgentBots Help Center API
  slug: open-chatwoot-help-center-api
- collection_type: open
  name: Chatwoot Account AgentBots Inbox API API
  slug: open-chatwoot-inbox-api-api
- collection_type: open
  name: Chatwoot Account AgentBots Inboxes API
  slug: open-chatwoot-inboxes-api
- collection_type: open
  name: Chatwoot Account AgentBots Integrations API
  slug: open-chatwoot-integrations-api
- collection_type: open
  name: Chatwoot Account AgentBots Labels API
  slug: open-chatwoot-labels-api
- collection_type: open
  name: Chatwoot Account AgentBots Messages API API
  slug: open-chatwoot-messages-api-api
- collection_type: open
  name: Chatwoot Account AgentBots Messages API
  slug: open-chatwoot-messages-api
- collection_type: open
  name: Chatwoot Agents Platform Accounts API
  slug: open-chatwoot-platform-accounts-api
- collection_type: open
  name: Chatwoot Agents Platform Agent Bots API
  slug: open-chatwoot-platform-agent-bots-api
- collection_type: open
  name: Chatwoot Agents Platform Users API
  slug: open-chatwoot-platform-users-api
- collection_type: open
  name: Chatwoot Account AgentBots Profile API
  slug: open-chatwoot-profile-api
- collection_type: open
  name: Chatwoot Account AgentBots Reports API
  slug: open-chatwoot-reports-api
- collection_type: open
  name: Chatwoot Account AgentBots Teams API
  slug: open-chatwoot-teams-api
- collection_type: open
  name: Chatwoot Account AgentBots Users API
  slug: open-chatwoot-users-api
- collection_type: open
  name: Chatwoot Account AgentBots Webhooks API
  slug: open-chatwoot-webhooks-api
common:
- group: build
  href: https://artifacts.apis.io/chatwoot/packages/chatwoot-packages.yml
  title: ''
  type: SDKs
  url: packages/chatwoot-packages.yml
- group: build
  href: https://artifacts.apis.io/chatwoot/packages/chatwoot-packages.yml
  title: ''
  type: Packages
  url: packages/chatwoot-packages.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/rules/chatwoot-rules.yml
  title: ''
  type: Spectral
  url: rules/chatwoot-rules.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/rules/chatwoot-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/chatwoot-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/json-ld/chatwoot-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatwoot-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatwoot/vocabulary/chatwoot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatwoot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatwoot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/asyncapi/chatwoot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chatwoot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/data-model/chatwoot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatwoot-data-model.yml
- group: build
  href: https://artifacts.apis.io/chatwoot/cli/chatwoot-cli.yml
  title: ''
  type: CLI
  url: cli/chatwoot-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.chatwoot.com/security
- group: design
  href: https://artifacts.apis.io/chatwoot/errors/chatwoot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatwoot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chatwoot/conformance/chatwoot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatwoot-conformance.yml
- group: other
  href: https://artifacts.apis.io/chatwoot/overlays/chatwoot-account-agentbots-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chatwoot-account-agentbots-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/chatwoot/llms/chatwoot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatwoot-llms.txt
- group: other
  href: https://artifacts.apis.io/chatwoot/a2a/chatwoot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/chatwoot-a2a.yml
- group: agent
  href: https://artifacts.apis.io/chatwoot/mcp/chatwoot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatwoot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chatwoot/well-known/chatwoot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatwoot-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatwoot/hosts/chatwoot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chatwoot-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatwoot/integrations/chatwoot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/chatwoot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatwoot/vendors/chatwoot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chatwoot-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chatwoot.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.chatwoot.com/help-center
- group: start
  href: https://app.chatwoot.com/app/auth/signup
  title: ''
  type: SignUp
  url: https://app.chatwoot.com/app/auth/signup?utm_source=navbar-link
- group: auth
  title: ''
  type: Security
  url: https://www.chatwoot.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chatwoot.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.chatwoot.com/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.chatwoot.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.chatwoot.com/self-hosted/configuration/multi-factor-authentication
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.chatwoot.com\
- group: auth
  href: https://artifacts.apis.io/chatwoot/security/chatwoot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chatwoot-trust-center.yml
- group: other
  href: https://artifacts.apis.io/chatwoot/capabilities/chatwoot-capability-edges.yml
  title: Chatwoot Business Capability Map
  type: CapabilityMap
  url: capabilities/chatwoot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chatwoot/agentic-access/chatwoot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chatwoot-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chatwoot/security/chatwoot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatwoot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chatwoot/authentication/chatwoot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatwoot-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.chatwoot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.chatwoot.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chatwoot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chatwoot
- group: company
  title: ''
  type: Blog
  url: https://www.chatwoot.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chatwoot.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chatwoot.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/chatwootapp
- group: commercial
  href: https://artifacts.apis.io/chatwoot/plans/chatwoot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatwoot-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chatwoot/rate-limits/chatwoot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatwoot-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatwoot/finops/chatwoot-finops.yml
  title: ''
  type: FinOps
  url: finops/chatwoot-finops.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatwoot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chatwoot/cli
coverage:
  checked: '2026-12-07'
  detail: Chatwoot's developer docs are served as a Mintlify site with JavaScript rendering and no publicly available OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://developers.chatwoot.com/api-reference/introduction
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Chatwoot is an open-source customer support and omni-channel messaging platform that provides REST APIs for managing conversations, contacts, agents, teams, labels, and integrating customer communication workflows. It supports live chat, email, WhatsApp, Facebook, Instagram, Telegram, SMS, and more, with Application APIs for agent-level automation, Client APIs for custom chat interfaces, and Platform APIs for managing self-hosted installations at scale.
examples:
- key_count: 10
  name: Agent Example
  slug: agent-example
- key_count: 13
  name: Contact Example
  slug: contact-example
- key_count: 15
  name: Conversation Example
  slug: conversation-example
- key_count: 12
  name: Inbox Example
  slug: inbox-example
- key_count: 13
  name: Message Example
  slug: message-example
finops:
- has_sources: true
  method: derived
  name: Chatwoot Finops
  primary_unit: agent/month
  service_category: ''
  slug: chatwoot-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chatwoot.png
json_schemas:
- name: Account
  property_count: 3
  slug: account
- name: Agent
  property_count: 11
  slug: agent
- name: Article
  property_count: 14
  slug: article
- name: Automation Rule
  property_count: 1
  slug: automation_rule
- name: Canned Response
  property_count: 6
  slug: canned_response
- name: Category
  property_count: 10
  slug: category
- name: account_branded_email_layout_payload
  property_count: 1
  slug: chatwoot-account-branded-email-layout-payload
- name: account_create_update_payload
  property_count: 7
  slug: chatwoot-account-create-update-payload
- name: account_detail
  property_count: 11
  slug: chatwoot-account-detail
- name: account_show_response
  property_count: 13
  slug: chatwoot-account-show-response
- name: account_update_payload
  property_count: 10
  slug: chatwoot-account-update-payload
- name: account_user_create_update_payload
  property_count: 2
  slug: chatwoot-account-user-create-update-payload
- name: account_user
  property_count: 0
  slug: chatwoot-account-user
- name: agent_bot_create_update_payload
  property_count: 7
  slug: chatwoot-agent-bot-create-update-payload
- name: agent_bot
  property_count: 10
  slug: chatwoot-agent-bot
- name: agent_create_payload
  property_count: 5
  slug: chatwoot-agent-create-payload
- name: agent
  property_count: 11
  slug: chatwoot-agent
- name: agent_summary
  property_count: 0
  slug: chatwoot-agent-summary
- name: agent_update_payload
  property_count: 3
  slug: chatwoot-agent-update-payload
- name: article_create_update_payload
  property_count: 11
  slug: chatwoot-article-create-update-payload
- name: article
  property_count: 14
  slug: chatwoot-article
- name: audit_log
  property_count: 16
  slug: chatwoot-audit-log
- name: automation_rule_create_update_payload
  property_count: 6
  slug: chatwoot-automation-rule-create-update-payload
- name: automation_rule
  property_count: 1
  slug: chatwoot-automation-rule
- name: campaign_create_payload
  property_count: 1
  slug: chatwoot-campaign-create-payload
- name: campaign
  property_count: 19
  slug: chatwoot-campaign
- name: campaign_update_payload
  property_count: 1
  slug: chatwoot-campaign-update-payload
- name: canned_response_create_update_payload
  property_count: 2
  slug: chatwoot-canned-response-create-update-payload
- name: canned_response
  property_count: 6
  slug: chatwoot-canned-response
- name: category_create_update_payload
  property_count: 8
  slug: chatwoot-category-create-update-payload
- name: category
  property_count: 10
  slug: chatwoot-category
- name: channel_summary
  property_count: 0
  slug: chatwoot-channel-summary
- name: contact_conversations_response
  property_count: 1
  slug: chatwoot-contact-conversations-response
- name: contact_create_payload
  property_count: 10
  slug: chatwoot-contact-create-payload
- name: contact_labels
  property_count: 1
  slug: chatwoot-contact-labels
- name: contact
  property_count: 1
  slug: chatwoot-contact
- name: contact_update_payload
  property_count: 9
  slug: chatwoot-contact-update-payload
- name: contactable_inboxes_response
  property_count: 1
  slug: chatwoot-contactable-inboxes-response
- name: contacts_list_response
  property_count: 2
  slug: chatwoot-contacts-list-response
- name: conversation_create_payload
  property_count: 10
  slug: chatwoot-conversation-create-payload
- name: conversation_labels
  property_count: 1
  slug: chatwoot-conversation-labels
- name: conversation_list
  property_count: 1
  slug: chatwoot-conversation-list
- name: conversation_message_create_payload
  property_count: 7
  slug: chatwoot-conversation-message-create-payload
- name: conversation_messages
  property_count: 2
  slug: chatwoot-conversation-messages
- name: conversation
  property_count: 27
  slug: chatwoot-conversation
- name: conversation_show
  property_count: 28
  slug: chatwoot-conversation-show
- name: custom_attribute_create_update_payload
  property_count: 8
  slug: chatwoot-custom-attribute-create-update-payload
- name: custom_attribute
  property_count: 12
  slug: chatwoot-custom-attribute
- name: custom_filter_create_update_payload
  property_count: 3
  slug: chatwoot-custom-filter-create-update-payload
- name: custom_filter
  property_count: 6
  slug: chatwoot-custom-filter
- name: extended_contact
  property_count: 3
  slug: chatwoot-extended-contact
- name: first_response_time_distribution
  property_count: 0
  slug: chatwoot-first-response-time-distribution
- name: generic_id
  property_count: 1
  slug: chatwoot-generic-id
- name: inbox_create_payload
  property_count: 17
  slug: chatwoot-inbox-create-payload
- name: inbox_label_matrix
  property_count: 3
  slug: chatwoot-inbox-label-matrix
- name: inbox
  property_count: 33
  slug: chatwoot-inbox
- name: inbox_summary
  property_count: 0
  slug: chatwoot-inbox-summary
- name: inbox_update_payload
  property_count: 17
  slug: chatwoot-inbox-update-payload
- name: integrations_app
  property_count: 7
  slug: chatwoot-integrations-app
- name: integrations_hook_create_payload
  property_count: 4
  slug: chatwoot-integrations-hook-create-payload
- name: integrations_hook
  property_count: 7
  slug: chatwoot-integrations-hook
- name: integrations_hook_update_payload
  property_count: 2
  slug: chatwoot-integrations-hook-update-payload
- name: label_create_update_payload
  property_count: 4
  slug: chatwoot-label-create-update-payload
- name: label
  property_count: 5
  slug: chatwoot-label
- name: message_2
  property_count: 22
  slug: chatwoot-message-2
- name: message
  property_count: 22
  slug: chatwoot-message
- name: platform_account
  property_count: 2
  slug: chatwoot-platform-account
- name: platform_agent_bot_create_update_payload
  property_count: 6
  slug: chatwoot-platform-agent-bot-create-update-payload
- name: PlatformUserCreate
  property_count: 4
  slug: chatwoot-platform-user-create
- name: portal_create_update_payload
  property_count: 9
  slug: chatwoot-portal-create-update-payload
- name: portal_item
  property_count: 14
  slug: chatwoot-portal-item
- name: public_contact_create_update_payload
  property_count: 7
  slug: chatwoot-public-contact-create-update-payload
- name: public_contact_record
  property_count: 19
  slug: chatwoot-public-contact-record
- name: public_contact
  property_count: 6
  slug: chatwoot-public-contact
- name: public_conversation_create_payload
  property_count: 1
  slug: chatwoot-public-conversation-create-payload
- name: public_conversation
  property_count: 8
  slug: chatwoot-public-conversation
- name: public_inbox
  property_count: 8
  slug: chatwoot-public-inbox
- name: public_message
  property_count: 9
  slug: chatwoot-public-message
- name: reporting_event
  property_count: 12
  slug: chatwoot-reporting-event
- name: team_create_update_payload
  property_count: 3
  slug: chatwoot-team-create-update-payload
- name: team
  property_count: 6
  slug: chatwoot-team
- name: team_summary
  property_count: 0
  slug: chatwoot-team-summary
- name: user_create_update_payload
  property_count: 5
  slug: chatwoot-user-create-update-payload
- name: user
  property_count: 20
  slug: chatwoot-user
- name: webhook_create_update_payload
  property_count: 3
  slug: chatwoot-webhook-create-update-payload
- name: webhook
  property_count: 6
  slug: chatwoot-webhook
- name: Contact
  property_count: 1
  slug: contact
- name: Conversation
  property_count: 27
  slug: conversation
- name: Custom Attribute
  property_count: 12
  slug: custom_attribute
- name: Inbox
  property_count: 33
  slug: inbox
- name: Label
  property_count: 5
  slug: label
- name: Message
  property_count: 22
  slug: message
- name: Portal
  property_count: 1
  slug: portal
- name: Team
  property_count: 6
  slug: team
- name: User
  property_count: 20
  slug: user
- name: Webhook
  property_count: 6
  slug: webhook
jsonld:
- class_count: 2
  name: Chatwoot Context
  property_count: 47
  slug: chatwoot-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.chatwoot.com over HTTP; 3 tools listed.
  name: Chatwoot MCP Server
  slug: chatwoot
modified: '2026-09-16'
name: Chatwoot
nav: Providers
network: true
overview: 'Chatwoot publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Platform API, Account AgentBots API, Account API, and 38 more. Tagged areas include Customer Service, Messaging, Live Chat, Omnichannel, and Conversations.


  The Chatwoot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Chatwoot''s developer surface includes CLI, support, signup flow, changelog, getting-started guide, authentication, documentation, and 41 more developer resources.'
plans:
- name: Chatwoot Plans Pricing
  plan_count: 5
  slug: chatwoot-plans-pricing
- name: Chatwoot Price Estimates
  plan_count: 0
  slug: chatwoot-price-estimates
random_paper: 33
rate_limits:
- limit_count: 8
  name: Chatwoot Rate Limits
  slug: chatwoot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Chatwoot — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: chatwoot-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Chatwoot API Rules
  rule_count: 61
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 10
  slug: chatwoot-rules
score:
  band: exemplar
  composite: 73.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.4
  coverage:
    artifact_dirs: 42
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 78.0
    developer_ergonomics: 71.5
    discoverability: 81.7
    operational_transparency: 76.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 46.2
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chatwoot/chatwoot-2026-07-25T205121.png
security:
- kind: authentication
  name: Chatwoot Authentication
  slug: chatwoot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chatwoot Domain Security
  slug: chatwoot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chatwoot Trust Center
  slug: chatwoot-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: chatwoot-create-and-assign-conversation
  slug: chatwoot-create-and-assign-conversation
  url: https://artifacts.apis.io/chatwoot/skills/chatwoot-create-and-assign-conversation.md
- name: chatwoot-inbox-management
  slug: chatwoot-inbox-management
  url: https://artifacts.apis.io/chatwoot/skills/chatwoot-inbox-management.md
- name: chatwoot-manage-messages
  slug: chatwoot-manage-messages
  url: https://artifacts.apis.io/chatwoot/skills/chatwoot-manage-messages.md
- name: chatwoot-manage-webhooks
  slug: chatwoot-manage-webhooks
  url: https://artifacts.apis.io/chatwoot/skills/chatwoot-manage-webhooks.md
slug: chatwoot
tags:
- Customer Service
- Messaging
- Live Chat
- Omnichannel
- Conversations
- Contacts
- Agents
- Open Source
website: https://www.chatwoot.com/
---
