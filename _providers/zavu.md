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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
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
  score: 49.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 100
  human_in_the_loop: 3
  name: Zavu Agentic Access
  operation_count: 163
  slug: zavu-agentic-access
  summary_line: 163 operations · 100 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The 10DLC API from Zavu — 11 operation(s) for 10dlc.
  name: Zavu 10DLC API
  phrasing_intents:
  - id: listTenDlcBrands
    intent: List 10DLC brand registrations
    question: Which 10DLC brands have I registered for text messaging?
  - id: createTenDlcBrand
    intent: Register a 10DLC brand
    question: How do I register a brand for 10DLC text messaging?
  - id: listTenDlcUseCases
    intent: List 10DLC use cases
    question: What use cases can I register a 10DLC campaign for?
  - id: getTenDlcBrand
    intent: Get a 10DLC brand
    question: What are the details of one of my 10DLC brands?
  - id: updateTenDlcBrand
    intent: Update a 10DLC brand
    question: Can I change the display name or website of a brand in draft?
  - id: deleteTenDlcBrand
    intent: Delete a 10DLC brand
    question: Can I delete a 10DLC brand I no longer use?
  - id: submitTenDlcBrand
    intent: Submit a 10DLC brand for review
    question: How do I submit a 10DLC brand to The Campaign Registry?
  - id: syncTenDlcBrand
    intent: Sync a 10DLC brand's status
    question: Has my brand been approved by The Campaign Registry yet?
  phrasing_ops: 18
  slug: zavu-10dlc-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Account API from Zavu — 1 operation(s) for account.
  name: Zavu Account API
  phrasing_intents:
  - id: getMe
    intent: Get the current API key context
    question: Which project, team and API key does my current token belong to?
  phrasing_ops: 1
  slug: zavu-account-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Agent Flows API from Zavu — 3 operation(s) for agent flows.
  name: Zavu Agent Flows API
  phrasing_intents:
  - id: listAgentFlows
    intent: List an agent's flows
    question: Which agent flows are set up for my sender?
  - id: createAgentFlow
    intent: Create an agent flow
    question: How do I set up a new agent flow for a sender?
  - id: getAgentFlow
    intent: Get an agent flow
    question: What trigger and steps does a specific agent flow have?
  - id: updateAgentFlow
    intent: Update an agent flow
    question: Can I change the steps of an existing agent flow?
  - id: deleteAgentFlow
    intent: Delete an agent flow
    question: How do I delete an agent flow?
  - id: duplicateAgentFlow
    intent: Copy an agent flow
    question: How do I make a copy of an agent flow with a new name?
  phrasing_ops: 6
  slug: zavu-agent-flows-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Agent Knowledge Bases API from Zavu — 4 operation(s) for agent knowledge bases.
  name: Zavu Agent Knowledge Bases API
  phrasing_intents:
  - id: listAgentKnowledgeBases
    intent: List an agent's knowledge bases
    question: Which knowledge bases does my agent have?
  - id: createAgentKnowledgeBase
    intent: Create an agent knowledge base
    question: How do I create a new knowledge base for my agent?
  - id: getAgentKnowledgeBase
    intent: Get an agent knowledge base
    question: What is the name and description of one agent knowledge base?
  - id: updateAgentKnowledgeBase
    intent: Update an agent knowledge base
    question: Can I rename an existing agent knowledge base?
  - id: deleteAgentKnowledgeBase
    intent: Delete an agent knowledge base
    question: How do I delete an agent knowledge base and all its documents?
  - id: listAgentDocuments
    intent: List documents in an agent knowledge base
    question: Which documents are in my agent knowledge base?
  - id: createAgentDocument
    intent: Add a document to an agent knowledge base
    question: How do I add a document to an agent knowledge base?
  - id: getAgentDocument
    intent: Get a document from an agent knowledge base
    question: What content is in one agent knowledge base document?
  phrasing_ops: 10
  slug: zavu-agent-knowledge-bases-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Agent Tools API from Zavu — 3 operation(s) for agent tools.
  name: Zavu Agent Tools API
  phrasing_intents:
  - id: listAgentTools
    intent: List an agent's tools
    question: Which tools has my agent been given to call webhooks?
  - id: createAgentTool
    intent: Create an agent tool
    question: How do I let my agent call an external webhook?
  - id: getAgentTool
    intent: Get an agent tool
    question: What webhook URL and parameters does a specific agent tool use?
  - id: updateAgentTool
    intent: Update an agent tool
    question: Can I change the webhook URL of an existing agent tool?
  - id: deleteAgentTool
    intent: Delete an agent tool
    question: How do I remove a tool my agent no longer needs?
  - id: testAgentTool
    intent: Test an agent tool
    question: How do I trigger a test call to an agent tool's webhook?
  phrasing_ops: 6
  slug: zavu-agent-tools-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Agents API from Zavu — 4 operation(s) for agents.
  name: Zavu Agents API
  phrasing_intents:
  - id: getAgent
    intent: Get a sender's AI agent
    question: What LLM model and system prompt does my sender's AI agent use?
  - id: createAgent
    intent: Create an AI agent for a sender
    question: How do I set up an AI agent that replies to messages on my sender?
  - id: updateAgent
    intent: Update an AI agent's configuration
    question: Can I change the system prompt or temperature of an existing agent?
  - id: deleteAgent
    intent: Delete a sender's AI agent
    question: How do I remove the AI agent from a sender?
  - id: getAgentStats
    intent: Get an agent's invocation and cost stats
    question: How many times has my sender's agent been invoked and how much did it cost?
  - id: listAgentExecutions
    intent: List recent agent executions
    question: Which recent agent executions failed, and what did they return?
  - id: getAgentExecution
    intent: Get one agent execution's full details
    question: Why did a specific agent execution fail, and what did it return?
  phrasing_ops: 7
  slug: zavu-agents-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Balance API from Zavu — 1 operation(s) for balance.
  name: Zavu Balance API
  phrasing_intents:
  - id: getBalance
    intent: Get my team's balance
    question: How much money is left on my team's account?
  phrasing_ops: 1
  slug: zavu-balance-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Broadcasts API from Zavu — 10 operation(s) for broadcasts.
  name: Zavu Broadcasts API
  phrasing_intents:
  - id: createBroadcast
    intent: Create a broadcast campaign
    question: How do I create a new broadcast campaign to send to contacts?
  - id: listBroadcasts
    intent: List broadcast campaigns
    question: Which broadcast campaigns have I created in my project?
  - id: getBroadcast
    intent: Get a broadcast campaign
    question: What are the details of a broadcast I created?
  - id: updateBroadcast
    intent: Edit a draft broadcast
    question: Can I change the text of a broadcast before sending it?
  - id: deleteBroadcast
    intent: Delete a draft broadcast
    question: How do I delete a broadcast campaign I haven't sent yet?
  - id: addBroadcastContacts
    intent: Add contacts to a broadcast
    question: How do I add a list of contacts to a broadcast?
  - id: listBroadcastContacts
    intent: List contacts in a broadcast
    question: Which contacts are in a particular broadcast?
  - id: removeBroadcastContact
    intent: Remove a contact from a broadcast
    question: Can I take one contact out of a broadcast before sending?
  phrasing_ops: 14
  slug: zavu-broadcasts-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Contacts API from Zavu — 8 operation(s) for contacts.
  name: Zavu Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts with their channels
    question: Which contacts do I have in my messaging system?
  - id: createContact
    intent: Create a contact with channels
    question: How do I add a new person to my contact list?
  - id: getContact
    intent: Get a contact
    question: What channels are on a particular contact?
  - id: updateContact
    intent: Update a contact's preferred channel
    question: Can I change which channel a contact prefers?
  - id: deleteContact
    intent: Delete a contact and its channels
    question: How do I permanently erase a contact and its channels?
  - id: getContactByPhone
    intent: Get a contact by phone number
    question: Which contact is linked to a given phone number?
  - id: addContactChannel
    intent: Add a channel to an existing contact
    question: How do I add a new phone number or email to an existing contact?
  - id: updateContactChannel
    intent: Update a contact's channel properties
    question: Can I mark a contact's channel as verified?
  phrasing_ops: 12
  slug: zavu-contacts-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Functions API from Zavu — 12 operation(s) for functions.
  name: Zavu Functions API
  phrasing_intents:
  - id: listFunctionEventTypes
    intent: List event types a function can subscribe to
    question: Which event types can I subscribe a function trigger to?
  - id: listFunctionTriggers
    intent: List a function's triggers
    question: Which triggers are subscribed to a given function?
  - id: createFunctionTriggers
    intent: Subscribe a function to event types
    question: How do I make a function react to incoming events?
  - id: updateFunctionTrigger
    intent: Enable or disable a function trigger
    question: Can I temporarily pause a function trigger without deleting it?
  - id: deleteFunctionTrigger
    intent: Delete a function trigger
    question: How do I stop a function from reacting to a trigger?
  - id: listFunctionDeployments
    intent: List a function's deployment history
    question: What deployments has a function had?
  - id: rollbackFunction
    intent: Roll back a function to a previous deployment
    question: How do I revert a function to an earlier version?
  - id: createFunction
    intent: Create a Zavu function
    question: How do I create a new Zavu function?
  phrasing_ops: 17
  slug: zavu-functions-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Introspect API from Zavu — 1 operation(s) for introspect.
  name: Zavu Introspect API
  phrasing_intents:
  - id: introspectPhone
    intent: Check a phone number and WhatsApp window
    question: Is a WhatsApp conversation open with this phone number?
  phrasing_ops: 1
  slug: zavu-introspect-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Invitations API from Zavu — 3 operation(s) for invitations.
  name: Zavu Invitations API
  phrasing_intents:
  - id: createInvitation
    intent: Invite a partner to connect WhatsApp
    question: How do I invite a client to connect their WhatsApp number?
  - id: listInvitations
    intent: List partner WhatsApp invitations
    question: Which partner invitations have I sent for WhatsApp?
  - id: getInvitation
    intent: Get a partner WhatsApp invitation
    question: What is the status of a partner WhatsApp invitation?
  - id: cancelInvitation
    intent: Cancel a partner WhatsApp invitation
    question: Can I revoke a partner's WhatsApp invitation link?
  phrasing_ops: 4
  slug: zavu-invitations-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Messages API from Zavu — 4 operation(s) for messages.
  name: Zavu Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a text or media message
    question: How do I send a WhatsApp text message to a phone number?
  - id: listMessages
    intent: List sent messages
    question: Which messages has my project sent?
  - id: getMessage
    intent: Get a sent message
    question: What did a specific sent message contain?
  - id: sendReaction
    intent: React to a WhatsApp message
    question: How do I react to a WhatsApp message with an emoji?
  - id: showTypingIndicator
    intent: Show a typing indicator on a WhatsApp message
    question: How do I tell the user I'm typing a reply to a WhatsApp message?
  phrasing_ops: 5
  slug: zavu-messages-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Phone Numbers API from Zavu — 4 operation(s) for phone numbers.
  name: Zavu Phone Numbers API
  phrasing_intents:
  - id: getPhoneNumberRequirements
    intent: Get phone number purchase requirements for a country
    question: What documents do I need to buy a phone number in a given country?
  - id: searchAvailablePhoneNumbers
    intent: Search available phone numbers to buy
    question: Which phone numbers are still available to buy in a country?
  - id: purchasePhoneNumber
    intent: Buy an available phone number
    question: How do I buy a phone number that's still available?
  - id: listPhoneNumbers
    intent: List phone numbers owned by the project
    question: Which phone numbers does my project own?
  - id: getPhoneNumber
    intent: Get a phone number's details
    question: What are the details of a specific phone number?
  - id: updatePhoneNumber
    intent: Rename a phone number or assign it to a sender
    question: Can I rename a phone number?
  - id: releasePhoneNumber
    intent: Release a phone number
    question: How do I release a phone number I no longer need?
  phrasing_ops: 7
  slug: zavu-phone-numbers-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Regulatory API from Zavu — 5 operation(s) for regulatory.
  name: Zavu Regulatory API
  phrasing_intents:
  - id: createAddress
    intent: Add a regulatory address
    question: What address details do I need before buying a phone number in a country?
  - id: listAddresses
    intent: List regulatory addresses
    question: Which addresses have I added for phone number purchases?
  - id: getAddress
    intent: Get a regulatory address
    question: What details are stored on one of my regulatory addresses?
  - id: deleteAddress
    intent: Delete a regulatory address
    question: Can I delete a regulatory address that's still in use?
  - id: createRegulatoryDocument
    intent: Record a regulatory document upload
    question: How do I record a document file I've already uploaded?
  - id: listRegulatoryDocuments
    intent: List regulatory documents
    question: Which regulatory documents have I uploaded for my project?
  - id: getRegulatoryDocumentUploadUrl
    intent: Get a URL to upload a regulatory document
    question: Where do I upload a regulatory document file before creating its record?
  - id: getRegulatoryDocument
    intent: Get a regulatory document
    question: What type and size is a specific regulatory document?
  phrasing_ops: 9
  slug: zavu-regulatory-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Senders API from Zavu — 5 operation(s) for senders.
  name: Zavu Senders API
  phrasing_intents:
  - id: listSenders
    intent: List sender addresses
    question: Which sender addresses have I set up for sending messages?
  - id: createSender
    intent: Create a sender address
    question: How do I set up a new sender address for SMS or WhatsApp?
  - id: getSender
    intent: Get a sender address
    question: What are the details of one sender address?
  - id: updateSender
    intent: Update a multi-channel sender
    question: Can I add a webhook to a sender?
  - id: deleteSender
    intent: Delete a sender address
    question: How do I remove a sender address I no longer use?
  - id: regenerateSenderWebhookSecret
    intent: Regenerate a sender's webhook secret
    question: How do I rotate the webhook secret for a sender?
  - id: getSenderProfile
    intent: Get a WhatsApp Business profile
    question: What's the WhatsApp Business profile set up for a sender?
  - id: updateSenderProfile
    intent: Update a WhatsApp Business profile
    question: How do I change the WhatsApp Business profile description or website?
  phrasing_ops: 9
  slug: zavu-senders-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Templates API from Zavu — 3 operation(s) for templates.
  name: Zavu Templates API
  phrasing_intents:
  - id: listTemplates
    intent: List WhatsApp message templates
    question: Which WhatsApp message templates are available in my project?
  - id: createTemplate
    intent: Create a WhatsApp message template
    question: How do I create a WhatsApp template that needs Meta approval?
  - id: getTemplate
    intent: Get a WhatsApp message template
    question: What are the details of one WhatsApp template?
  - id: deleteTemplate
    intent: Delete a WhatsApp message template
    question: How do I delete a WhatsApp template I no longer need?
  - id: submitTemplate
    intent: Submit a WhatsApp template for approval
    question: How do I submit a WhatsApp template to Meta for approval?
  phrasing_ops: 5
  slug: zavu-templates-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The URL Verification API from Zavu — 3 operation(s) for url verification.
  name: Zavu URL Verification API
  phrasing_intents:
  - id: escalateUrl
    intent: Escalate a rejected URL for manual review
    question: How do I get a URL that was rejected reviewed by a human?
  - id: submitUrl
    intent: Submit a URL for verification
    question: How do I pre-verify a URL before sending a message?
  - id: listUrls
    intent: List verified URLs
    question: Which URLs have been verified for my project?
  - id: getUrl
    intent: Get details of a verified URL
    question: What is the verification status of a particular URL?
  phrasing_ops: 4
  slug: zavu-url-verification-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The WhatsApp Alternative API from Zavu — 11 operation(s) for whatsapp alternative.
  name: Zavu WhatsApp Alternative API
  phrasing_intents:
  - id: listWhatsAppAltSessions
    intent: List WhatsApp Alternative sessions
    question: Which WhatsApp Alternative sessions are running on my project?
  - id: createWhatsAppAltSession
    intent: Create a WhatsApp Alternative session
    question: How do I start a WhatsApp Alternative session through the unofficial WhatsApp Web bridge?
  - id: getWhatsAppAltSession
    intent: Get a WhatsApp Alternative session
    question: What is the status of a WhatsApp Alternative session and does its QR code exist?
  - id: deleteWhatsAppAltSession
    intent: Delete a WhatsApp Alternative session
    question: How do I unlink a WhatsApp Alternative session and log its device out of WhatsApp?
  - id: setWhatsAppAltSessionEgress
    intent: Change a WhatsApp Alternative session's egress
    question: Can I switch a WhatsApp Alternative session to use a customer Android device instead of the managed proxy?
  - id: reconnectWhatsAppAltSession
    intent: Reconnect a WhatsApp Alternative session
    question: How do I reconnect a WhatsApp Alternative session after it failed?
  - id: logoutWhatsAppAltSession
    intent: Log out a WhatsApp Alternative session
    question: How do I log a WhatsApp Alternative session out of WhatsApp without deleting it?
  - id: linkWhatsAppAltSession
    intent: Attach a WhatsApp Alternative session to a sender
    question: How do I route a sender's WhatsApp messages through a WhatsApp Alternative session?
  phrasing_ops: 15
  slug: zavu-whatsapp-alternative-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The WhatsApp Sync API from Zavu — 3 operation(s) for whatsapp sync.
  name: Zavu WhatsApp Sync API
  phrasing_intents:
  - id: getWhatsAppSyncStatus
    intent: Check WhatsApp coexistence sync status
    question: Is my WhatsApp coexistence account synced yet?
  - id: startWhatsAppHistorySync
    intent: Request WhatsApp message history sync
    question: How do I get the WhatsApp Business App conversation history into Zavu?
  - id: startWhatsAppContactsSync
    intent: Import WhatsApp contact names
    question: Can I import contact names from the WhatsApp Business App?
  phrasing_ops: 3
  slug: zavu-whatsapp-sync-api
- baseURL: https://api.zavu.dev/v1
  baseurl_source: declared
  description: The Subaccounts API from Zavu — 5 operation(s) for subaccounts.
  name: Zavu Subaccounts API
  phrasing_intents:
  - id: createSubAccount
    intent: Create a sub-account
    question: How do I create a sub-account for a separate project?
  - id: listSubAccounts
    intent: List sub-accounts
    question: Which sub-accounts exist under my team?
  - id: getSubAccount
    intent: Get a sub-account
    question: What are the details of a sub-account?
  - id: updateSubAccount
    intent: Update a sub-account
    question: Can I rename a sub-account?
  - id: deactivateSubAccount
    intent: Deactivate a sub-account
    question: How do I shut down a sub-account?
  - id: getSubAccountBalance
    intent: Get a sub-account's spending
    question: How much has a sub-account spent?
  - id: listSubAccountApiKeys
    intent: List a sub-account's API keys
    question: Which API keys exist for a sub-account?
  - id: createSubAccountApiKey
    intent: Create an API key for a sub-account
    question: How do I issue a new API key to a sub-account?
  phrasing_ops: 9
  slug: zavu-subaccounts-api
artifact_total: 55
asyncapis:
- description: ''
  name: Zavu Messaging Webhooks
  slug: zavu-messaging-webhooks
collections:
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC API
  slug: open-zavu-10dlc-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Account API
  slug: open-zavu-account-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Agent Flows API
  slug: open-zavu-agent-flows-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Agent Knowledge Bases API
  slug: open-zavu-agent-knowledge-bases-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Agent Tools API
  slug: open-zavu-agent-tools-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Agents API
  slug: open-zavu-agents-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Balance API
  slug: open-zavu-balance-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Broadcasts API
  slug: open-zavu-broadcasts-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Contacts API
  slug: open-zavu-contacts-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Functions API
  slug: open-zavu-functions-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Introspect API
  slug: open-zavu-introspect-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Invitations API
  slug: open-zavu-invitations-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Messages API
  slug: open-zavu-messages-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Phone Numbers API
  slug: open-zavu-phone-numbers-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Regulatory API
  slug: open-zavu-regulatory-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Senders API
  slug: open-zavu-senders-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Sub-Accounts API
  slug: open-zavu-sub-accounts-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC Templates API
  slug: open-zavu-templates-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC URL Verification API
  slug: open-zavu-url-verification-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC WhatsApp Alternative API
  slug: open-zavu-whatsapp-alternative-api
- collection_type: open
  name: Zavu Unified Messaging Layer 10DLC WhatsApp Sync API
  slug: open-zavu-whatsapp-sync-api
common:
- group: commercial
  href: https://artifacts.apis.io/zavu/plans/zavu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zavu-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zavu/capabilities/zavu-capability-edges.yml
  title: Zavu Business Capability Map
  type: CapabilityMap
  url: capabilities/zavu-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://zavu.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zavu.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zavu.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zavu.dev/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zavu.dev/quickstart
- group: company
  title: ''
  type: Blog
  url: https://zavu.dev/en/blog
- group: operate
  title: ''
  type: Support
  url: https://zavu.dev/en/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zavu.dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zavudev
- group: commercial
  title: ''
  type: Pricing
  url: https://zavu.dev/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zavu.dev
- group: start
  title: ''
  type: Login
  url: https://dashboard.zavu.dev
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zavu.dev/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zavu.dev/en/privacy
- group: auth
  href: https://artifacts.apis.io/zavu/authentication/zavu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zavu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zavu/security/zavu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zavu-domain-security.yml
- group: build
  href: https://artifacts.apis.io/zavu/packages/zavu-packages.yml
  title: ''
  type: Packages
  url: packages/zavu-packages.yml
- group: build
  href: https://artifacts.apis.io/zavu/packages/zavu-packages.yml
  title: ''
  type: SDKs
  url: packages/zavu-packages.yml
- group: agent
  href: https://artifacts.apis.io/zavu/mcp/zavu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zavu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zavu/llms/zavu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zavu-llms.txt
- group: other
  href: https://artifacts.apis.io/zavu/overlays/zavu-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zavu-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/zavu/conformance/zavu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zavu-conformance.yml
- group: design
  href: https://artifacts.apis.io/zavu/errors/zavu-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/zavu-error-codes.yml
- group: design
  href: https://artifacts.apis.io/zavu/lifecycle/zavu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zavu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zavu/conventions/zavu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zavu-conventions.yml
- group: design
  href: https://artifacts.apis.io/zavu/conventions/zavu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zavu-conventions.yml
- group: start
  href: https://artifacts.apis.io/zavu/sandbox/zavu-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zavu-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zavu/data-model/zavu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zavu-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zavu/rate-limits/zavu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zavu-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zavu/asyncapi/zavu-messaging-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zavu-messaging-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zavu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zavu/agentic-access/zavu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zavu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zavu/terms/zavu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zavu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zavu/privacy/zavu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zavu-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zavu/eligibility/zavu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zavu-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zavudev/zavu-skills
created: '2026-07-17'
description: Zavu is a unified multi-channel messaging platform that consolidates SMS, WhatsApp, Telegram, Email, Voice, and Messenger behind a single REST API, so developers integrate once instead of stitching together Twilio, Vonage, MessageBird and others. The Unified Messaging Layer API adds smart ML-powered channel routing with automatic fallback and retry, signed webhooks for delivery and inbound events, WhatsApp templates and 10DLC brand/campaign registration, broadcasts with AI content review, contacts, AI agents with flows and RAG knowledge bases, serverless TypeScript functions (Zavu Cloud), and phone-number provisioning. Auth is API-key bearer tokens with test (zv_test_) and live (zv_live_) modes, idempotency keys, cursor pagination, and per-project rate limiting. Official SDKs ship for TypeScript, Python, Ruby, Go, and PHP, plus an official MCP server. Zavu is a 500 Global portfolio company.
finops:
- has_sources: true
  method: derived
  name: Zavu Finops
  primary_unit: 1,000 emails
  service_category: ''
  slug: zavu-finops
  template: false
image: https://zavu.dev/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: Zavu MCP Server
  slug: zavu
modified: '2026-07-21'
name: Zavu
nav: Providers
network: true
overview: 'Zavu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including 10DLC API, Account API, Agent Flows API, and 18 more. Tagged areas include Company, Messaging, SMS, WhatsApp, and Email.


  The Zavu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zavu''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Zavu Plans Pricing
  plan_count: 17
  slug: zavu-plans-pricing
- name: Zavu Price Estimates
  plan_count: 0
  slug: zavu-price-estimates
random_paper: 14
rate_limits:
- limit_count: 3
  name: Zavu Rate Limits
  slug: zavu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Zavu API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 7
  slug: zavu-rules
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.31
  coverage:
    artifact_dirs: 39
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 73.4
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 52.4
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zavu/zavu-2026-08-17T083039.png
security:
- kind: authentication
  name: Zavu Authentication
  slug: zavu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zavu Domain Security
  slug: zavu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage Zavu contacts and channels
  slug: zavu-manage-contacts
  url: https://artifacts.apis.io/zavu/skills/zavu-manage-contacts.md
- name: Run a Zavu broadcast campaign
  slug: zavu-run-broadcast
  url: https://artifacts.apis.io/zavu/skills/zavu-run-broadcast.md
- name: Send a multi-channel message with Zavu
  slug: zavu-send-message
  url: https://artifacts.apis.io/zavu/skills/zavu-send-message.md
slug: zavu
tags:
- Company
- Messaging
- SMS
- WhatsApp
- Email
- Voice
- Communications
- CPaaS
- Webhook
- AI Agents
website: https://zavu.dev
---
