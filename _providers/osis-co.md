---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: osis-co Agentic Access
  operation_count: 55
  slug: osis-co-agentic-access
  summary_line: 55 operations · 31 acting
api_count: 1
apis:
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The AI API from osis-co — 2 operation(s) for ai.
  name: osis-co AI API
  phrasing_intents:
  - id: getAiUsage
    intent: Check my Comms AI credit balance
    question: How much Comms AI credit do I have left?
  - id: listAiModels
    intent: List AI models available for agents
    question: Which AI models can I choose for hosted agents?
  phrasing_ops: 2
  slug: osis-co-ai-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Calls API from osis-co — 11 operation(s) for calls.
  name: osis-co Calls API
  phrasing_intents:
  - id: getCallForwarding
    intent: Get a line's call forwarding setting
    question: Is my line forwarding calls to another number?
  - id: putCallForwarding
    intent: Turn call forwarding on or off
    question: Can I forward all incoming calls from my line to another number?
  - id: listCalls
    intent: List calls from the call history
    question: Which calls have I made or received recently?
  - id: placeCall
    intent: Place an outbound call
    question: How do I dial a number from my workspace?
  - id: getCall
    intent: Get a call
    question: What are the details of a specific call?
  - id: answerCall
    intent: Answer an inbound ringing call
    question: How do I answer an incoming call that is still ringing?
  - id: declineCall
    intent: Decline an inbound ringing call
    question: How do I send a busy signal to an incoming call?
  - id: hangupCall
    intent: End a live call
    question: How do I hang up a call I am on?
  phrasing_ops: 13
  slug: osis-co-calls-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Capabilities API from osis-co — 1 operation(s) for capabilities.
  name: osis-co Capabilities API
  phrasing_intents:
  - id: checkMessagingCapabilities
    intent: Check whether a number can receive iMessage, RCS or WhatsApp
    question: Can I check whether a phone number can get iMessage or RCS without sending anything?
  phrasing_ops: 1
  slug: osis-co-capabilities-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Conversations API from osis-co — 4 operation(s) for conversations.
  name: osis-co Conversations API
  phrasing_intents:
  - id: listConversations
    intent: List conversations on my lines
    question: Which iMessage, RCS or WhatsApp conversations do I have?
  - id: setConversationTyping
    intent: Show typing dots in a conversation
    question: How do I show the other person I'm typing in a conversation?
  - id: markConversationRead
    intent: Mark a conversation as read
    question: How do I send a read receipt for a conversation?
  - id: setConversationBackdrop
    intent: Change an iMessage chat background
    question: How do I set a photo as the background of an iMessage conversation?
  phrasing_ops: 4
  slug: osis-co-conversations-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Events API from osis-co — 1 operation(s) for events.
  name: osis-co Events API
  phrasing_intents:
  - id: listDeliveryEvents
    intent: List webhook deliveries to endpoints
    question: Did my webhook endpoint receive the events I sent?
  phrasing_ops: 1
  slug: osis-co-events-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Groups API from osis-co — 1 operation(s) for groups.
  name: osis-co Groups API
  phrasing_intents:
  - id: createGroupChat
    intent: Start an iMessage or WhatsApp group chat
    question: How do I start a group chat on iMessage from my dedicated line?
  phrasing_ops: 1
  slug: osis-co-groups-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Lines API from osis-co — 6 operation(s) for lines.
  name: osis-co Lines API
  phrasing_intents:
  - id: listAvailableDedicatedLines
    intent: List available dedicated numbers
    question: Which dedicated phone numbers can I claim for my workspace?
  - id: claimDedicatedLine
    intent: Claim a dedicated number
    question: How do I claim a dedicated phone number for my workspace?
  - id: lockDedicatedLine
    intent: Lock a number for porting
    question: How do I prepare a dedicated number for a number transfer?
  - id: cancelLinePortSetup
    intent: Cancel a number port setup
    question: How do I cancel a number port I haven't submitted yet?
  - id: getLinePort
    intent: Check a number port status
    question: Has my number port been submitted, and what's its status?
  - id: startLinePort
    intent: Submit a number port
    question: How do I transfer an existing number onto a dedicated line?
  - id: getSharedLocation
    intent: Get a contact's shared location
    question: How do I see where a contact is sharing their location with my number?
  - id: startNumberChange
    intent: Change a dedicated number
    question: How do I get a new phone number on my dedicated line?
  phrasing_ops: 8
  slug: osis-co-lines-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Messages API from osis-co — 6 operation(s) for messages.
  name: osis-co Messages API
  phrasing_intents:
  - id: listMessages
    intent: List messages in a conversation
    question: How do I read the messages in a conversation?
  - id: sendMessage
    intent: Send a text message
    question: How do I text a customer from my Comms line?
  - id: reactToMessage
    intent: React to a message
    question: How do I react to a message someone sent?
  - id: downloadMessageAttachment
    intent: Download a file sent in a message
    question: How do I download a file someone sent me?
  - id: sendPoll
    intent: Send a poll
    question: How do I send a poll over iMessage or WhatsApp?
  - id: getContactCard
    intent: Get an agent's contact card
    question: What name and photo does someone see for an agent?
  - id: sendContactCard
    intent: Text someone an agent's contact card
    question: How do I text a customer my agent's contact card?
  - id: setContactCard
    intent: Set an agent's contact card
    question: How do I change the name and photo on an agent's contact card?
  phrasing_ops: 9
  slug: osis-co-messages-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Number Changes API from osis-co — 1 operation(s) for number changes.
  name: osis-co Number Changes API
  phrasing_intents:
  - id: getNumberChange
    intent: Check a number change's progress
    question: Has my number change finished?
  phrasing_ops: 1
  slug: osis-co-number-changes-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Payments API from osis-co — 8 operation(s) for payments.
  name: osis-co Payments API
  phrasing_intents:
  - id: createPaymentRequest
    intent: Send a payment request
    question: How do I send a customer a payment request from a chat?
  - id: listPaymentRequests
    intent: List payment requests
    question: Which payment requests have I sent recently?
  - id: getShopifyCatalog
    intent: List products from my Shopify store
    question: What products from my Shopify store can I sell?
  - id: disconnectShopify
    intent: Disconnect my Shopify store
    question: How do I stop Comms from using my Shopify store?
  - id: getPaymentRequest
    intent: Get a payment request
    question: Has my customer paid a payment request I sent?
  - id: cancelPaymentRequest
    intent: Cancel a pending payment request
    question: Can I cancel a payment request before it's paid?
  - id: getPaymentsBranding
    intent: Get checkout card branding
    question: What name and image appear on my checkout cards?
  - id: putPaymentsBranding
    intent: Set checkout card branding
    question: How do I change the name and image on my checkout cards?
  phrasing_ops: 13
  slug: osis-co-payments-api
- baseURL: https://osis.co/api/v1/comms
  baseurl_source: declared
  description: The Webhooks API from osis-co — 1 operation(s) for webhooks.
  name: osis-co Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which HTTPS URLs are my webhooks sending events to?
  - id: createWebhook
    intent: Add a webhook URL
    question: How do I get Comms events sent to my own server?
  phrasing_ops: 2
  slug: osis-co-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Osis Co Webhooks
  slug: osis-co-webhooks
common:
- group: other
  href: https://artifacts.apis.io/osis-co/capabilities/osis-co-capability-edges.yml
  title: osis-co Business Capability Map
  type: CapabilityMap
  url: capabilities/osis-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/osis-co/agentic-access/osis-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osis-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/osis-co/rate-limits/osis-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osis-co-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/osis-co/plans/osis-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osis-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/osis-co/rules/osis-co-rules.yml
  title: ''
  type: Spectral
  url: rules/osis-co-rules.yml
- group: design
  href: https://artifacts.apis.io/osis-co/json-ld/osis-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osis-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/osis-co/vocabulary/osis-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osis-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/osis-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/osis-co/asyncapi/osis-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/osis-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/osis-co/data-model/osis-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osis-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/osis-co/conventions/osis-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/osis-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/osis-co/conventions/osis-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osis-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/osis-co/authentication/osis-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osis-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/osis-co/errors/osis-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osis-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osis-co/conformance/osis-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osis-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osis-co/llms/osis-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osis-co-llms.txt
- group: other
  href: https://artifacts.apis.io/osis-co/a2a/osis-co-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/osis-co-a2a.yml
- group: agent
  href: https://artifacts.apis.io/osis-co/well-known/osis-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osis-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/osis-co/hosts/osis-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osis-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/osis-co/vendors/osis-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/osis-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comms.osis.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comms.osis.co/privacy
- group: start
  title: ''
  type: Login
  url: https://comms.osis.co/auth/login
- group: auth
  href: https://artifacts.apis.io/osis-co/security/osis-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osis-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osis.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.osis.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.osis.co/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.osis.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://comms.osis.co/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://comms.osis.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://comms.osis.co/blog
- group: commercial
  href: https://artifacts.apis.io/osis-co/terms/osis-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osis-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osis-co/privacy/osis-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osis-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/osis-co/eligibility/osis-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/osis-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/osis-co/ai-preferences/osis-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/osis-co-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.osis.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.osis.co/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.osis.co/openapi.json
  - status: null
    url: https://docs.osis.co/mcp
  - status: 401
    url: https://osis.co/api/mcp
  - status: 401
    url: https://comms.osis.co/api/mcp
  - status: 200
    url: https://osis.co/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Comms (osis.co) provides a unified Customer Messaging API enabling developers to send and receive messages across iMessage, RCS, SMS, and WhatsApp, as well as manage voice calls and payments. The platform offers hosted MCP tools for AI assistants, detailed developer guides, quickstarts, and webhooks for real‑time event handling, targeting ecommerce sellers, SaaS products, and enterprises.
finops:
- has_sources: true
  method: derived
  name: osis-co Finops
  primary_unit: subscription
  service_category: ''
  slug: osis-co-finops
  template: false
image: https://comms.osis.co/og.jpg?v=2
json_schemas:
- name: Call
  property_count: 23
  slug: osis-co-call
- name: ChatBackdropRequest
  property_count: 0
  slug: osis-co-chat-backdrop-request
- name: ChatBackdropResponse
  property_count: 5
  slug: osis-co-chat-backdrop-response
- name: Conversation
  property_count: 10
  slug: osis-co-conversation
- name: CreateWebhookRequest
  property_count: 2
  slug: osis-co-create-webhook-request
- name: DeliveryEvent
  property_count: 3
  slug: osis-co-delivery-event
- name: LinePortResponse
  property_count: 1
  slug: osis-co-line-port-response
- name: MerchantStatus
  property_count: 5
  slug: osis-co-merchant-status
- name: Message
  property_count: 20
  slug: osis-co-message
- name: NumberChange
  property_count: 10
  slug: osis-co-number-change
- name: PaymentRequest
  property_count: 27
  slug: osis-co-payment-request
- name: PresenceResponse
  property_count: 5
  slug: osis-co-presence-response
- name: ReadRequest
  property_count: 1
  slug: osis-co-read-request
- name: SendContactCardRequest
  property_count: 16
  slug: osis-co-send-contact-card-request
- name: SendMessageRequest
  property_count: 12
  slug: osis-co-send-message-request
- name: SharedLocation
  property_count: 9
  slug: osis-co-shared-location
- name: StartPortRequest
  property_count: 4
  slug: osis-co-start-port-request
- name: TypingRequest
  property_count: 1
  slug: osis-co-typing-request
- name: Webhook
  property_count: 6
  slug: osis-co-webhook
jsonld:
- class_count: 53
  name: Osis Co Context
  property_count: 194
  slug: osis-co-context
layout: provider
modified: '2026-10-30'
name: osis-co
nav: Providers
network: true
overview: 'osis-co publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including AI API, Calls API, Capabilities API, and 8 more. Tagged areas include Messaging, Communications, Software-as-a-Service, and Customer Service.


  The osis-co catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  osis-co''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: osis-co Plans Pricing
  plan_count: 4
  slug: osis-co-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: osis-co Rate Limits
  slug: osis-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: osis-co API Rules
  rule_count: 59
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 11
  slug: osis-co-rules
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.11
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/osis-co/osis-co-2026-11-03T140744.png
security:
- kind: authentication
  name: osis-co Authentication
  slug: osis-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: osis-co Domain Security
  slug: osis-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: osis-co-create-and-retrieve-payment
  slug: osis-co-create-and-retrieve-payment
  url: https://artifacts.apis.io/osis-co/skills/osis-co-create-and-retrieve-payment.md
- name: osis-co-place-call
  slug: osis-co-place-call
  url: https://artifacts.apis.io/osis-co/skills/osis-co-place-call.md
slug: osis-co
tags:
- Messaging
- Communications
- Software-as-a-Service
- Customer Service
website: https://osis.co/
---
