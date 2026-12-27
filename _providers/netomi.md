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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: Netomi Agentic Access
  operation_count: 67
  slug: netomi-agentic-access
  summary_line: 67 operations · 39 acting
api_count: 1
apis:
- description: Public machine-readable status feed for the Netomi platform, served by Atlassian Statuspage at status.netomi.com. Exposes the standard Statuspage v2 JSON surface (summary, status, components, incident
  name: Netomi Status API
  slug: netomi-status-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The agent-desk-rest-api-controller API from Netomi — 2 operation(s) for agent-desk-rest-api-controller.
  name: Netomi Agent Desk Rest API Controller API
  phrasing_intents:
  - id: conversationEngineAsync_12
    intent: Send a batch of AgentDesk messages
    question: How do I send a batch of messages to the AgentDesk conversation engine?
  - id: postResponse_3
    intent: Poll AgentDesk for a batch response
    question: How do I fetch the AgentDesk response to a batch I sent?
  phrasing_ops: 2
  slug: netomi-agent-desk-rest-api-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The agent-desk-webhook-controller API from Netomi — 4 operation(s) for agent-desk-webhook-controller.
  name: Netomi Agent Desk Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_11
    intent: Send a webhook to AgentDesk
    question: How do I send a webhook to AgentDesk?
  - id: postResponse_2
    intent: Poll AgentDesk webhook messages
    question: How do I pull pending messages from the AgentDesk webhook endpoint?
  - id: submitForm
    intent: Submit a form to AgentDesk
    question: How do I submit a form to AgentDesk?
  - id: getResponse_7
    intent: Get an AgentDesk response
    question: Can I fetch an AgentDesk response by request ID?
  phrasing_ops: 4
  slug: netomi-agent-desk-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The asset-tracker-controller API from Netomi — 1 operation(s) for asset-tracker-controller.
  name: Netomi Asset Tracker Controller API
  phrasing_intents:
  - id: assets
    intent: Track assets
    question: How do I track assets with the agent tracker?
  phrasing_ops: 1
  slug: netomi-asset-tracker-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The booking-confirmation-controller API from Netomi — 1 operation(s) for booking-confirmation-controller.
  name: Netomi Booking Confirmation Controller API
  phrasing_intents:
  - id: bookingConfirmation
    intent: Confirm a booking
    question: How do I confirm a booking with a link ID?
  phrasing_ops: 1
  slug: netomi-booking-confirmation-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The facebook-webhook-controller API from Netomi — 1 operation(s) for facebook-webhook-controller.
  name: Netomi Facebook Webhook Controller API
  phrasing_intents:
  - id: subscribe_2
    intent: Verify a Facebook webhook subscription
    question: How do I confirm a Facebook webhook subscription challenge?
  - id: messagesPost_3
    intent: Deliver a Facebook Messenger event to AgentDesk
    question: How does AgentDesk receive incoming Facebook Messenger messages through its webhook?
  phrasing_ops: 2
  slug: netomi-facebook-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The firebase-rest-controller API from Netomi — 1 operation(s) for firebase-rest-controller.
  name: Netomi Firebase Rest Controller API
  phrasing_intents:
  - id: getResponse_2
    intent: Get a Firebase message by request ID
    question: How do I fetch a Firebase message using its request ID?
  - id: conversationEngineAsync_9
    intent: Send a Firebase message to the conversation engine
    question: How do I send a message to the Firebase conversation engine?
  phrasing_ops: 2
  slug: netomi-firebase-rest-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The freshdesk-webhook-controller API from Netomi — 1 operation(s) for freshdesk-webhook-controller.
  name: Netomi Freshdesk Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_8
    intent: Send a Freshdesk webhook to the conversation engine
    question: How do I push Freshdesk ticket events into the conversation engine asynchronously?
  phrasing_ops: 1
  slug: netomi-freshdesk-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The generic-webhook-controller API from Netomi — 5 operation(s) for generic-webhook-controller.
  name: Netomi Generic Webhook Controller API
  phrasing_intents:
  - id: message
    intent: Send a generic AgentDesk webhook response
    question: How do I send a generic AgentDesk webhook response?
  - id: event
    intent: Send a generic AgentDesk event webhook
    question: How do I send a generic AgentDesk event webhook?
  - id: messagesPost
    intent: Post a generic AgentDesk message webhook (v1)
    question: How do I post a generic AgentDesk message webhook using the v1 path?
  - id: messagesPost_1
    intent: Post a generic AgentDesk message webhook (v1, bare path)
    question: How do I post a generic AgentDesk message webhook on the bare v1 path?
  - id: getConversationHistory_1
    intent: Get generic AgentDesk conversation history
    question: How do I get the conversation history for a generic AgentDesk conversation?
  phrasing_ops: 5
  slug: netomi-generic-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The generic-webhook-controller-v-2 API from Netomi — 1 operation(s) for generic-webhook-controller-v-2.
  name: Netomi Generic Webhook Controller V 2 API
  phrasing_intents:
  - id: getConversationHistory
    intent: Get a conversation's history
    question: Can I see the history of a conversation?
  phrasing_ops: 1
  slug: netomi-generic-webhook-controller-v-2-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The gladly-webhook-controller API from Netomi — 1 operation(s) for gladly-webhook-controller.
  name: Netomi Gladly Webhook Controller API
  phrasing_intents:
  - id: ping
    intent: Ping the Gladly webhook endpoint
    question: Is the Gladly webhook endpoint up and responding?
  - id: conversationEngineAsync_7
    intent: Send Gladly conversation events to the webhook
    question: How do I push Gladly conversation events to the webhook controller asynchronously?
  phrasing_ops: 2
  slug: netomi-gladly-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The google-assistant-webhook-controller API from Netomi — 1 operation(s) for google-assistant-webhook-controller.
  name: Netomi Google Assistant Webhook Controller API
  phrasing_intents:
  - id: googleAssistantPost
    intent: Send a response back to Google Assistant
    question: How do I send a reply from my AgentDesk agent back to Google Assistant?
  phrasing_ops: 1
  slug: netomi-google-assistant-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The health-check-controller API from Netomi — 1 operation(s) for health-check-controller.
  name: Netomi Health Check Controller API
  phrasing_intents:
  - id: healthCheck
    intent: Check the health of a secret
    question: Is a given secret still healthy?
  phrasing_ops: 1
  slug: netomi-health-check-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The helpshift-webhook-controller API from Netomi — 2 operation(s) for helpshift-webhook-controller.
  name: Netomi Helpshift Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_6
    intent: Send a Helpshift webhook to the conversation engine
    question: How do I push a Helpshift conversation event into the conversation engine?
  - id: helpShiftQuickReply
    intent: Get a quick reply for a Helpshift request
    question: Can I fetch a quick reply for a Helpshift request?
  phrasing_ops: 2
  slug: netomi-helpshift-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The nluapi-controller API from Netomi — 2 operation(s) for nluapi-controller.
  name: Netomi Nluapi Controller API
  phrasing_intents:
  - id: postRequest
    intent: Classify a text sample for intent
    question: How do I send text to the NLU classifier for intent prediction?
  - id: pollResponse
    intent: Poll the NLU classifier for a result
    question: How do I fetch the classifier's result for a request I sent?
  phrasing_ops: 2
  slug: netomi-nluapi-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The oauth-token-redirect-controller API from Netomi — 1 operation(s) for oauth-token-redirect-controller.
  name: Netomi OAUTH Token Redirect Controller API
  phrasing_intents:
  - id: oAuthRedirect
    intent: Complete the OAuth redirect
    question: How do I finish the OAuth flow after the user approves the app?
  phrasing_ops: 1
  slug: netomi-oauth-token-redirect-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The platform-status-controller API from Netomi — 1 operation(s) for platform-status-controller.
  name: Netomi Platform Status Controller API
  phrasing_intents:
  - id: statusAPI
    intent: Check the platform status
    question: Is the AgentDesk platform up and responding?
  phrasing_ops: 1
  slug: netomi-platform-status-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The pub-sub-controller API from Netomi — 1 operation(s) for pub-sub-controller.
  name: Netomi Pub Sub Controller API
  phrasing_intents:
  - id: getResponse
    intent: Get a response to a request
    question: How do I fetch the response to a request I sent to the conversation engine?
  - id: conversationEngineAsync
    intent: Send a chat message to the conversation engine
    question: How do I post a message to the conversation engine asynchronously?
  phrasing_ops: 2
  slug: netomi-pub-sub-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The query-analyzer-controller API from Netomi — 1 operation(s) for query-analyzer-controller.
  name: Netomi Query Analyzer Controller API
  phrasing_intents:
  - id: submitRequest_1
    intent: Submit a query to the query analyzer
    question: Can I send a customer's message to the AgentDesk query analyzer to see how it gets interpreted?
  phrasing_ops: 1
  slug: netomi-query-analyzer-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The rate-limiter-config-controller API from Netomi — 1 operation(s) for rate-limiter-config-controller.
  name: Netomi Rate Limiter Config Controller API
  phrasing_intents:
  - id: fetchRateConfig
    intent: Get a bot's rate-limiting config
    question: What minute, hour and day limits are set on a bot?
  - id: updatedRateConfig
    intent: Update a bot's rate-limiting config
    question: How do I raise the minute limit on a bot?
  - id: saveRateConfig
    intent: Save a bot's rate-limiting config
    question: How do I create a new rate-limit config for a bot?
  - id: deleteRateConfig
    intent: Delete a bot's rate-limiting config
    question: How do I remove the rate-limit config from a bot?
  phrasing_ops: 4
  slug: netomi-rate-limiter-config-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The rest-api-controller API from Netomi — 1 operation(s) for rest-api-controller.
  name: Netomi Rest API Controller API
  phrasing_intents:
  - id: getResponse_3
    intent: Get a CEAAS response by request ID
    question: How do I fetch the CEAAS response for a request I sent?
  - id: conversationEngineAsync_10
    intent: Send a CEAAS message to the conversation engine
    question: How do I send a message to the CEAAS conversation engine asynchronously?
  phrasing_ops: 2
  slug: netomi-rest-api-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The rest-api-controller-v-2 API from Netomi — 1 operation(s) for rest-api-controller-v-2.
  name: Netomi Rest API Controller V 2 API
  phrasing_intents:
  - id: getResponse_5
    intent: Get a CEAA response for a request
    question: How do I fetch the CEAA response for a request I sent?
  phrasing_ops: 1
  slug: netomi-rest-api-controller-v-2-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The rest-api-controller-v-3 API from Netomi — 2 operation(s) for rest-api-controller-v-3.
  name: Netomi Rest API Controller V 3 API
  phrasing_intents:
  - id: getResponse_4
    intent: Get a CEaaS message response
    question: How do I fetch the CEaaS message response for a request?
  - id: getHistoricalConversation
    intent: Get a bot's historical conversation
    question: Can I read a bot's conversation history over a time interval?
  phrasing_ops: 2
  slug: netomi-rest-api-controller-v-3-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The salesforce-webhook-controller API from Netomi — 3 operation(s) for salesforce-webhook-controller.
  name: Netomi Salesforce Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_5
    intent: Send a Salesforce webhook to the conversation engine
    question: How do I push a Salesforce webhook to the conversation engine?
  - id: postResponse_1
    intent: Poll for new Salesforce webhook messages
    question: How does AgentDesk poll for new Salesforce webhook messages?
  - id: getResponse_6
    intent: Get a Salesforce webhook response
    question: How do I get the response to a Salesforce webhook from the conversation engine?
  phrasing_ops: 3
  slug: netomi-salesforce-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The singtel-roaming-activation-webhook-controller API from Netomi — 1 operation(s) for singtel-roaming-activation-webhook-controller.
  name: Netomi Singtel Roaming Activation Webhook Controller API
  phrasing_intents:
  - id: updateTolerancePriorityCost
    intent: Update the cost of tolerance priority
    question: How do I change the cost used for tolerance priority in Singtel roaming?
  phrasing_ops: 1
  slug: netomi-singtel-roaming-activation-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The sprinklr-webhook-controller API from Netomi — 2 operation(s) for sprinklr-webhook-controller.
  name: Netomi Sprinklr Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_4
    intent: Send a Sprinklr webhook to the conversation engine
    question: How do I push a Sprinklr webhook event into the conversation engine?
  - id: postResponse
    intent: Poll the Sprinklr webhook for responses
    question: How do I poll Sprinklr for webhook responses?
  phrasing_ops: 2
  slug: netomi-sprinklr-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The sunshine-conversations-webhook-controller API from Netomi — 1 operation(s) for sunshine-conversations-webhook-controller.
  name: Netomi Sunshine Conversations Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_3
    intent: Send a webhook to the conversation engine
    question: How do I push a webhook to the conversation engine?
  phrasing_ops: 1
  slug: netomi-sunshine-conversations-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The test-utterance-script-controller API from Netomi — 2 operation(s) for test-utterance-script-controller.
  name: Netomi Test Utterance Script Controller API
  phrasing_intents:
  - id: submitRequest
    intent: Submit test utterance scripts in bulk
    question: How do I upload test utterance scripts for a large number of intents at once?
  - id: pollScript
    intent: Poll for a bulk test utterance script
    question: How do I check whether my bulk test utterance script upload has finished?
  phrasing_ops: 2
  slug: netomi-test-utterance-script-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The twitter-webhook-controller API from Netomi — 1 operation(s) for twitter-webhook-controller.
  name: Netomi Twitter Webhook Controller API
  phrasing_intents:
  - id: subscribe_1
    intent: Subscribe a Twitter webhook
    question: How do I subscribe a Twitter webhook to my app?
  - id: messagesPost_2
    intent: Send a message to a Twitter webhook
    question: How do I post a message to a Twitter webhook?
  phrasing_ops: 2
  slug: netomi-twitter-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The visitor-authorize-webhook-controller API from Netomi — 1 operation(s) for visitor-authorize-webhook-controller.
  name: Netomi Visitor Authorize Webhook Controller API
  phrasing_intents:
  - id: messagesPost_4
    intent: Authorize a visitor with a code
    question: How do I authorize a visitor using an auth code?
  phrasing_ops: 1
  slug: netomi-visitor-authorize-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The webhook-event-controller API from Netomi — 1 operation(s) for webhook-event-controller.
  name: Netomi Webhook Event Controller API
  phrasing_intents:
  - id: triggerWebHookEvent
    intent: Trigger a webhook event
    question: How do I fire a webhook event to test my integration?
  phrasing_ops: 1
  slug: netomi-webhook-event-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The zen-desk-chat-rest-controller API from Netomi — 8 operation(s) for zen-desk-chat-rest-controller.
  name: Netomi Zen Desk Chat Rest Controller API
  phrasing_intents:
  - id: getStructuredResponse
    intent: Get a structured chat response for Zendesk Chat
    question: How does AgentDesk generate structured responses for Zendesk Chat?
  - id: publishToSocialOutbound
    intent: Publish a chat response to social media
    question: How do I post a chat bot's reply to a social channel?
  - id: getResponse_1
    intent: Poll for another Zendesk Chat response
    question: Can I poll for additional Zendesk Chat responses after the first one?
  - id: reActivate
    intent: Reactivate Zendesk Chat
    question: How do I reactivate Zendesk Chat after deactivating it?
  - id: deActivate
    intent: Deactivate Zendesk Chat
    question: How do I stop Zendesk Chat from answering?
  - id: checkStatusAll
    intent: Check the status of all bots for a bot reference
    question: What is the status of every bot linked to a given bot reference?
  - id: checkStatusAll_1
    intent: Check the status of all bots
    question: Which bots are currently active across the account?
  - id: activate
    intent: Activate Zendesk Chat
    question: How do I turn Zendesk Chat on again?
  phrasing_ops: 8
  slug: netomi-zen-desk-chat-rest-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The zendesk-webhook-controller API from Netomi — 1 operation(s) for zendesk-webhook-controller.
  name: Netomi Zendesk Webhook Controller API
  phrasing_intents:
  - id: conversationEngineAsync_2
    intent: Send Zendesk webhook data to Conversation Engine
    question: How can I push Zendesk ticket data into the Conversation Engine?
  phrasing_ops: 1
  slug: netomi-zendesk-webhook-controller-api
- baseURL: https://api.netomi.com
  baseurl_source: declared
  description: The zoho-webhook-controller API from Netomi — 2 operation(s) for zoho-webhook-controller.
  name: Netomi Zoho Webhook Controller API
  phrasing_intents:
  - id: subscribe
    intent: Subscribe to Zoho Conversations webhook
    question: How do I subscribe to Zoho Conversations for agent actions?
  - id: conversationEngineAsync_1
    intent: Send conversation webhooks asynchronously
    question: Can I push Zoho Conversations to my agent asynchronously?
  - id: subscribeWithBotRefId
    intent: Subscribe to a bot's Zoho Conversations webhook
    question: Can I subscribe to the Zoho Conversations webhook for one bot?
  - id: conversationEngineAsyncWithBotRefId
    intent: Send a Zoho webhook event to a bot's conversation engine
    question: How do I send a Zoho webhook event to one bot's conversation engine?
  phrasing_ops: 4
  slug: netomi-zoho-webhook-controller-api
artifact_total: 44
asyncapis:
- description: ''
  name: Netomi Events
  slug: netomi-events
collections:
- collection_type: open
  name: AgentDesk REST API
  slug: open-netomi-agentdesk
common:
- group: other
  href: https://artifacts.apis.io/netomi/capabilities/netomi-capability-edges.yml
  title: Netomi Business Capability Map
  type: CapabilityMap
  url: capabilities/netomi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/netomi/mcp/netomi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/netomi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/netomi/agentic-access/netomi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netomi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/netomi/security/netomi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netomi-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.netomi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/msgai/netomi-chat-ios
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/msgai/netomi-chat-ios#-quick-start
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.netomi.com/
- group: operate
  title: ''
  type: Support
  url: https://support.netomi.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/msgai
- group: start
  title: ''
  type: Login
  url: https://studio.netomi.com
- group: start
  title: ''
  type: SignUp
  url: https://www.netomi.com/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netomi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netomi.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.netomi.com/governance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.netomi.com
- group: build
  href: https://artifacts.apis.io/netomi/packages/netomi-packages.yml
  title: ''
  type: SDKs
  url: packages/netomi-packages.yml
- group: build
  href: https://artifacts.apis.io/netomi/packages/netomi-packages.yml
  title: ''
  type: Packages
  url: packages/netomi-packages.yml
- group: design
  href: https://artifacts.apis.io/netomi/components/netomi-components.yml
  title: ''
  type: Components
  url: components/netomi-components.yml
- group: auth
  href: https://artifacts.apis.io/netomi/authentication/netomi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netomi-authentication.yml
- group: design
  href: https://artifacts.apis.io/netomi/conventions/netomi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netomi-conventions.yml
- group: design
  href: https://artifacts.apis.io/netomi/errors/netomi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/netomi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/netomi/lifecycle/netomi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netomi-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/msgai/netomi-chat-ios/blob/main/docs/installation.md#cocoapods-sunset-timeline
- group: operate
  href: https://artifacts.apis.io/netomi/changelog/netomi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netomi-changelog.yml
- group: start
  href: https://artifacts.apis.io/netomi/sandbox/netomi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/netomi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/netomi/conformance/netomi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netomi-conformance.yml
- group: design
  href: https://artifacts.apis.io/netomi/asyncapi/netomi-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/netomi-events.yml
- group: auth
  href: https://artifacts.apis.io/netomi/security/netomi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netomi-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/netomi/well-known/netomi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netomi-well-known.yml
- group: agent
  href: https://artifacts.apis.io/netomi/llms/netomi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netomi-llms.txt
- group: docs
  href: https://artifacts.apis.io/netomi/openapi/_original/netomi-agentdesk-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/netomi-agentdesk-openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.netomi.com/swagger-ui.html
- group: other
  href: https://artifacts.apis.io/netomi/overlays/netomi-agentdesk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/netomi-agentdesk-overlay.yaml
- group: design
  href: https://artifacts.apis.io/netomi/data-model/netomi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netomi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/netomi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/netomi/terms/netomi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netomi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netomi/privacy/netomi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netomi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netomi/eligibility/netomi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netomi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netomi/data-license/netomi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netomi-data-license.yml
created: '2026-08-01'
description: Netomi (founded 2016 as msg.ai) is an enterprise agentic AI platform for customer experience. Its "Agentic OS for CX" orchestrates a network of AI agents across chat, email, telephony, social, search, MCP and API channels, layering a governance tier (topic and policy guardrails, prompt security, response validation) over a task-planning orchestration agent and specialised knowledge-retrieval, action, personalisation and sentiment agents, with RAG/Graph-RAG retrieval, reinforcement-learning feedback and AI observability. Netomi ships first-party mobile Chat SDKs for iOS (Swift Package Manager, plus the deprecated NetomiChatSDK CocoaPod), Android (com.netomi.chat:chat-widget-android on Maven Central) and React Native (@netomi.com/netomi-chat-react-native on npm), all backed by the api.netomi.com service with optional JWT-authenticated sessions, guest sessions, custom API headers and a bidirectional SDK event bus. The platform runs in US, EU and Singapore production regions and
  publishes SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR, CCPA and PDPA compliance posture. The Agentic Studio console and the developer documentation portal are gated behind an enterprise account, but a live, unlinked OpenAPI 3.1.0 contract for the AgentDesk REST API — 56 paths, 67 operations, 103 schemas, covering the conversation engine, NLU prediction, query analysis, conversation history, per-bot rate-limit configuration, visitor authorization and sixteen inbound channel webhooks (Zendesk, Zoho, Salesforce, Freshdesk, Gladly, Helpshift, Sprinklr, Sunshine Conversations, Facebook, Twitter, Google Assistant, Firebase) — is served publicly at https://api.netomi.com/v3/api-docs with Swagger UI at https://api.netomi.com/swagger-ui.html.
image: https://www.netomi.com/apple-touch-icon.png
layout: provider
modified: '2026-09-16'
name: Netomi
nav: Providers
network: true
overview: 'Netomi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Agent Desk Rest API Controller API, Agent Desk Webhook Controller API, Asset Tracker Controller API, and 31 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Customer Experience, and Customer Service.


  The Netomi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Netomi''s developer surface includes documentation, getting-started guide, support, signup flow, authentication, changelog, sandbox, and 33 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Netomi API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 8
  slug: netomi-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.54
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 54.5
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/netomi/netomi-2026-08-07T185015.png
security:
- kind: authentication
  name: Netomi Authentication
  slug: netomi-authentication
  summary_line: bearer-jwt/tenant-identifier · 4 schemes
- kind: domain-security
  name: Netomi Domain Security
  slug: netomi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Netomi Trust Center
  slug: netomi-trust-center
  summary_line: SOC 2 Type II, ISO 27001, PCI DSS, HIPAA, GDPR, CCPA, PDPA
skill_count: 3
skills:
- name: Ask Netomi and collect the response
  slug: netomi-ask-and-collect-response
  url: https://artifacts.apis.io/netomi/skills/netomi-ask-and-collect-response.md
- name: Authorize a Netomi visitor session
  slug: netomi-authorize-visitor-session
  url: https://artifacts.apis.io/netomi/skills/netomi-authorize-visitor-session.md
- name: Tune a Netomi bot's rate limits and regression-test its utterances
  slug: netomi-tune-rate-limits-and-test-utterances
  url: https://artifacts.apis.io/netomi/skills/netomi-tune-rate-limits-and-test-utterances.md
slug: netomi
tags:
- Company
- Artificial Intelligence
- AI Agents
- Customer Experience
- Customer Service
- Conversational AI
- Chatbots
- Chat
- Voice
- Telephony
- SDK
- Mobile
website: https://www.netomi.com/
---
