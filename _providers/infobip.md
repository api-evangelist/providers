---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 586
  human_in_the_loop: 16
  name: Infobip Agentic Access
  operation_count: 969
  slug: infobip-agentic-access
  summary_line: 969 operations · 586 acting · 16 human-in-the-loop
api_count: 50
apis:
- baseURL: https://api.infobip.com
  baseurl_source: declared
  description: AI-powered tools and services to help you create smarter and more personalized customer experiences.
  name: Infobip AI Hub API
  phrasing_intents:
  - id: query-ai-assistant
    intent: Ask an AI assistant a question and get its answer
    question: How do I send a user's message to my Infobip AI assistant and get a generated reply?
  - id: retrieve-ai-assistant-context
    intent: Retrieve relevant knowledge base chunks for a message
    question: How can I fetch the raw knowledge base passages an assistant would match to a message, without a generated answer?
  phrasing_ops: 2
  slug: infobip-ai-hub-api
- baseURL: https://api.infobip.com
  baseurl_source: declared
  conformant_ops: 11
  description: Create a perfect customer experience by using the channels your customer already use and love.
  name: Infobip Channels API
  phrasing_intents:
  - id: send-sms-messages
    intent: Send SMS messages
    question: What's the current way to send an SMS to one person or thousands of recipients with Infobip?
  - id: send-sms-messages-over-query-parameters
    intent: Send an SMS using only query string parameters
    question: Can I send a text message with a single GET request where everything is in the URL?
  - id: send-sms-message-over-query-parameters
    intent: Send an SMS by URL with username and password
    question: Can I send an SMS by passing my username and password in the query string?
  - id: preview-sms-message
    intent: Preview how an SMS text will be split and encoded
    question: How many SMS parts will my message text be split into before I send it?
  - id: send-sms-message
    intent: Send advanced SMS messages (v2)
    question: Can the older v2 advanced SMS endpoint throttle sending speed for a big batch?
  - id: send-binary-sms-message
    intent: Send binary SMS messages
    question: How can I send a binary-encoded SMS payload instead of plain text?
  - id: get-scheduled-sms-messages
    intent: View the send time of a scheduled SMS bulk
    question: When is my scheduled SMS bulk set to go out?
  - id: reschedule-sms-messages
    intent: Reschedule a scheduled SMS bulk
    question: Can I move a scheduled SMS campaign to a different date and time?
  phrasing_ops: 448
  slug: infobip-channels-api
- baseURL: https://api.infobip.com
  baseurl_source: declared
  description: Powerful infrastructure and tools that connect you to the world.
  name: Infobip Connectivity API
  phrasing_intents:
  - id: number-context-lookup-async
    intent: Look up phone number context with a callback report
    question: Can Number Context lookup results be pushed to my callback server instead of returned right away?
  - id: number-context-lookup
    intent: Look up phone number context immediately
    question: How can I find out the network and status information for a phone number in Infobip and get the answer in the same response?
  - id: get-number-context-logs
    intent: Review logs of past Number Context lookups
    question: Where can I see a history of the number lookups I've already sent?
  - id: get-reports-metadata
    intent: List network activation-state reports
    question: Which network reports on number activation state are available for my account?
  - id: get-single-report
    intent: Read number activation changes in a network report
    question: How do I see which destination numbers changed activation state inside one network report?
  - id: silent-mobile-verification
    intent: Silently verify a user's phone number via the operator
    question: How can I confirm a user owns their phone number over the mobile data connection without sending an OTP?
  - id: advanced-silent-mobile-verification
    intent: Silent number check with SIM swap check and SMS fallback
    question: Can I run a SIM swap check before verifying a phone number silently?
  - id: synchronous-silent-mobile-verification
    intent: Verify a phone number synchronously by device IP
    question: Can I get a silent verification answer in the same response rather than via a callback in Brazil?
  phrasing_ops: 34
  slug: infobip-connectivity-api
- baseURL: https://api.infobip.com
  baseurl_source: declared
  conformant_ops: 7
  description: Complete solutions that will help you drive better outcomes for your customers and business across the entire customer journey.
  name: Infobip Customer Engagement API
  phrasing_intents:
  - id: get-a-single-person-or-a-list-of-people
    intent: Look up one person or list people profiles
    question: How do I look up a customer profile in Infobip People by their email or phone?
  - id: update-a-person
    intent: Overwrite a person profile
    question: Can I completely overwrite a person's profile with new data in one request?
  - id: create-a-new-person
    intent: Create a person profile
    question: How can I add a single new customer profile to People?
  - id: delete-a-person
    intent: Delete a person profile
    question: Can I permanently remove a single customer's profile from People?
  - id: partial-person-update
    intent: Update selected fields on a person profile
    question: Can I change just a few fields on a person profile without resending everything?
  - id: set-person-contact-information
    intent: Replace all contact details on a person
    question: Can I replace every email and mobile number on a person with a fresh set?
  - id: delete-person-contact-information
    intent: Remove specific emails or phones from a person
    question: Can I delete one outdated email address from a person without touching the rest?
  - id: add-person-contact-information
    intent: Add emails or phones to a person
    question: Can I add a second email address to an existing person while keeping the old one?
  phrasing_ops: 254
  slug: infobip-customer-engagement-api
- baseURL: https://api.infobip.com
  baseurl_source: declared
  conformant_ops: 6
  description: Modular tools to scale and automate your business.
  name: Infobip Platform API
  phrasing_intents:
  - id: get-2fa-applications
    intent: List my 2FA applications
    question: Which 2FA applications have I set up in Infobip?
  - id: create-2fa-application
    intent: Create a 2FA application
    question: What do I need to set up a new two-factor authentication application?
  - id: get-2fa-application
    intent: Get a 2FA application's configuration
    question: How is a specific 2FA application of mine configured?
  - id: update-2fa-application
    intent: Update a 2FA application
    question: Can I change the settings of a 2FA application I already created?
  - id: get-2fa-message-templates
    intent: List message templates in a 2FA application
    question: Which PIN message templates exist inside one of my 2FA applications?
  - id: create-2fa-message-template
    intent: Create a 2FA SMS or voice PIN template
    question: How do I create an SMS or voice template for sending one-time PINs?
  - id: get-2fa-message-template
    intent: Get a 2FA message template
    question: What does one particular 2FA PIN template contain?
  - id: update-2fa-message-template
    intent: Update a 2FA SMS or voice PIN template
    question: Can I edit the text of an SMS or voice OTP template I already made?
  phrasing_ops: 194
  slug: infobip-platform-api
- baseURL: https://api.infobip.com
  baseurl_source: declared
  conformant_ops: 1
  description: Developer utilities to help you integrate and work with Infobip APIs more efficiently.
  name: Infobip Tools API
  phrasing_intents:
  - id: get-openapi
    intent: Download the full platform OpenAPI specification
    question: Where can I download the complete OpenAPI spec covering every Infobip endpoint and webhook?
  - id: get-product-level-openapi
    intent: Get the OpenAPI specification for one product
    question: How do I get just the SMS OpenAPI spec instead of the whole platform document?
  - id: get-available-products
    intent: List products that have their own OpenAPI spec
    question: Which product identifiers can I use when fetching a per-product OpenAPI spec?
  phrasing_ops: 3
  slug: infobip-tools-api
artifact_total: 154
asyncapis:
- description: AsyncAPI projection of the 102 webhooks published in the Infobip platform OpenAPI 3.1 document (the "webhooks" object). Each channel is an Infobip-originated HTTP callback delivered to a customer-conf
  name: Infobip platform webhooks
  slug: infobip-webhooks-asyncapi
- description: ''
  name: Infobip Webhooks
  slug: infobip-webhooks
collections:
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-2fa-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-account-management-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-ai-assistants-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-answers-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-apple-mfb-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-application-entity-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-billing-usage-api-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-biometrics-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-blocklist-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-camara-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-catalogs-api-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-common-assets-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-conversations-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-email-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-instagram-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-kakao-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-knowledge-base-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-line-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-live-chat-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-messages-api-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-messenger-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-metrics-api-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-mms-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-mobile-app-messaging-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-mobile-identity-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-moments-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-number-activation-state-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-number-lookup-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-numbers-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-omni-failover-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-open-channel-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-openapi-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-people-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-rcs-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-resources-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-sending-strategy-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-signals-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-sms-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-subscriptions-api-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-tiktok-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-viber-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-vocalize-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-voice-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-webrtc-calls-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-whatsapp-openapi
- collection_type: postman
  name: Infobip OpenAPI Specification
  slug: postman-infobip-zalo-openapi
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-2fa
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-account-management
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-ai-assistants
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-answers
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-apple-mfb
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-application-entity
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-billing-usage-api
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-biometrics
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-blocklist
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-camara
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-catalogs-api
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-common-assets
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-conversations
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-email
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-instagram
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-kakao
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-knowledge-base
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-line
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-live-chat
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-messages-api
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-messenger
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-metrics-api
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-mms
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-mobile-app-messaging
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-mobile-identity
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-moments
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-number-activation-state
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-number-lookup
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-numbers
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-omni-failover
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-open-channel
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-openapi
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-people
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-platform-full
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-rcs
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-resources
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-sending-strategy
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-signals
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-sms
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-subscriptions-api
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-tiktok
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-viber
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-vocalize
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-voice
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-webrtc-calls
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-whatsapp
- collection_type: open
  name: Infobip OpenAPI Specification
  slug: open-infobip-zalo
common:
- group: start
  href: https://artifacts.apis.io/infobip/well-known/infobip-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-26)
  type: APIOnboarding
  url: well-known/infobip-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, own trial account, 2026-12-26)
  type: Certification
  url: https://artifacts.apis.io/infobip/certification/status.yml
- group: design
  href: https://artifacts.apis.io/infobip/json-ld/infobip-agent-onboarding-howto.jsonld
  title: 'HowTo: set up phone verification (2FA) with Infobip as an AI agent over MCP'
  type: JSONLD
  url: json-ld/infobip-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/infobip/json-ld/infobip-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with Infobip'
  type: JSONLD
  url: json-ld/infobip-agent-onboarding-faq.jsonld
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-agent-2fa-over-mcp.md
  title: 'Skill: run 2FA phone verification over Infobip''s MCP'
  type: AgentSkill
  url: skills/infobip-agent-2fa-over-mcp.md
- group: other
  href: https://artifacts.apis.io/infobip/hosts/infobip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infobip-hosts.yml
- group: build
  href: https://artifacts.apis.io/infobip/integrations/infobip-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/infobip-integration-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.infobip.com/news/feed
- group: design
  href: https://artifacts.apis.io/infobip/rules/infobip-rules.yml
  title: ''
  type: Spectral
  url: rules/infobip-rules.yml
- group: design
  href: https://artifacts.apis.io/infobip/json-ld/infobip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infobip-context.jsonld
- group: design
  href: https://artifacts.apis.io/infobip/vocabulary/infobip-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infobip-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infobip/asyncapi/infobip-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/infobip-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/infobip/llms/infobip-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infobip-docs-llms.txt
- group: other
  href: https://artifacts.apis.io/infobip/vendors/infobip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infobip-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.infobip.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.infobip.com/leadership
- group: commercial
  href: https://artifacts.apis.io/infobip/plans/infobip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infobip-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/infobip/capabilities/infobip-capability-edges.yml
  title: Infobip Business Capability Map
  type: CapabilityMap
  url: capabilities/infobip-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-2fa-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-2fa-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-account-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-account-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-ai-assistants-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-ai-assistants-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-answers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-answers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-apple-mfb-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-apple-mfb-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-application-entity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-application-entity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-billing-usage-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-billing-usage-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-biometrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-biometrics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-blocklist-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-blocklist-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-camara-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-camara-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-catalogs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-catalogs-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-common-assets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-common-assets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-conversations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-conversations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-email-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-email-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-instagram-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-instagram-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-kakao-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-kakao-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-knowledge-base-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-knowledge-base-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-line-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-line-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-live-chat-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-live-chat-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-messages-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-messages-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-messenger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-messenger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-metrics-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-metrics-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-mms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-mms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-mobile-app-messaging-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-mobile-app-messaging-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-mobile-identity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-mobile-identity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-moments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-moments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-number-activation-state-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-number-activation-state-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-number-lookup-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-number-lookup-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-numbers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-numbers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-omni-failover-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-omni-failover-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-open-channel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-open-channel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-people-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-people-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-rcs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-rcs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-resources-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-resources-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-sending-strategy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-sending-strategy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-signals-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-signals-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-sms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-sms-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-subscriptions-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-subscriptions-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-tiktok-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-tiktok-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-viber-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-viber-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-vocalize-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-vocalize-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-voice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-voice-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-webrtc-calls-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-webrtc-calls-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-whatsapp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-whatsapp-overlay.yaml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-zalo-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-zalo-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/infobip/overview
- group: agent
  href: https://artifacts.apis.io/infobip/agentic-access/infobip-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infobip-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/infobip/security/infobip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/infobip-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/infobip/security/infobip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infobip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/infobip/scopes/infobip-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/infobip-scopes.yml
- group: auth
  href: https://artifacts.apis.io/infobip/authentication/infobip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infobip-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.infobip.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.infobip.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.infobip.com/docs/api
- group: docs
  href: https://artifacts.apis.io/infobip/openapi/_original/infobip-platform-full-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/infobip-platform-full-openapi.json
- group: docs
  title: ''
  type: OpenAPIEndpoint
  url: https://api.infobip.com/platform/1/openapi
- group: auth
  title: ''
  type: Authentication
  url: https://www.infobip.com/docs/essentials/api-essentials/api-authorization
- group: build
  title: ''
  type: SDK
  url: https://www.infobip.com/docs/sdk
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/infobip/infobip-api
- group: docs
  title: ''
  type: Documentation
  url: https://www.infobip.com/docs/mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infobip
- group: start
  title: ''
  type: SignUp
  url: https://www.infobip.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infobip.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.infobip.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.infobip.com/docs/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.infobip.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.infobip.com/blog/feed
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infobip
- group: operate
  title: ''
  type: Support
  url: https://www.infobip.com/contact
- group: build
  href: https://artifacts.apis.io/infobip/packages/infobip-packages.yml
  title: ''
  type: Packages
  url: packages/infobip-packages.yml
- group: build
  href: https://artifacts.apis.io/infobip/packages/infobip-packages.yml
  title: ''
  type: SDKs
  url: packages/infobip-packages.yml
- group: agent
  href: https://artifacts.apis.io/infobip/well-known/infobip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infobip-well-known.yml
- group: auth
  href: https://artifacts.apis.io/infobip/well-known/infobip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/infobip-security.txt
- group: other
  href: https://artifacts.apis.io/infobip/well-known/infobip-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/infobip-api-catalog.json
- group: other
  href: https://artifacts.apis.io/infobip/well-known/infobip-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/infobip-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/infobip/mcp/infobip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infobip-mcp.yml
- group: build
  href: https://artifacts.apis.io/infobip/mcp/infobip-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/infobip-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/infobip/llms/infobip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infobip-llms.txt
- group: design
  href: https://artifacts.apis.io/infobip/conventions/infobip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infobip-conventions.yml
- group: design
  href: https://artifacts.apis.io/infobip/errors/infobip-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/infobip-error-codes.yml
- group: design
  href: https://artifacts.apis.io/infobip/errors/infobip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infobip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infobip/lifecycle/infobip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infobip-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/infobip/lifecycle/infobip-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/infobip-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/infobip/rate-limits/infobip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/infobip-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/infobip/conformance/infobip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infobip-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.infobip.com/certificates
- group: auth
  href: https://artifacts.apis.io/infobip/security/infobip-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infobip-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.infobip.com/security-trust-center/cvd-policy
- group: docs
  href: https://artifacts.apis.io/infobip/asyncapi/infobip-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/infobip-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/infobip/asyncapi/infobip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/infobip-webhooks.yml
- group: design
  href: https://artifacts.apis.io/infobip/data-model/infobip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infobip-data-model.yml
- group: start
  href: https://artifacts.apis.io/infobip/sandbox/infobip-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/infobip-sandbox.yml
- group: design
  href: https://artifacts.apis.io/infobip/components/infobip-components.yml
  title: ''
  type: Components
  url: components/infobip-components.yml
- group: operate
  href: https://artifacts.apis.io/infobip/changelog/infobip-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infobip-changelog.yml
- group: other
  href: https://artifacts.apis.io/infobip/overlays/infobip-platform-full-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/infobip-platform-full-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/infobip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-send-sms-and-confirm-delivery.md
  title: Send an SMS and confirm delivery
  type: AgentSkill
  url: skills/infobip-send-sms-and-confirm-delivery.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-send-whatsapp-template-message.md
  title: Send a WhatsApp template message and handle the session
  type: AgentSkill
  url: skills/infobip-send-whatsapp-template-message.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-two-factor-authentication.md
  title: Run a 2FA PIN verification flow
  type: AgentSkill
  url: skills/infobip-two-factor-authentication.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-verify-identity-with-network-apis.md
  title: Verify identity with CAMARA network APIs
  type: AgentSkill
  url: skills/infobip-verify-identity-with-network-apis.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-send-email-and-manage-deliverability.md
  title: Send email and manage deliverability
  type: AgentSkill
  url: skills/infobip-send-email-and-manage-deliverability.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-manage-people-profiles.md
  title: Manage customer profiles in People
  type: AgentSkill
  url: skills/infobip-manage-people-profiles.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-provision-numbers-and-webhooks.md
  title: Provision a number and wire up its webhooks
  type: AgentSkill
  url: skills/infobip-provision-numbers-and-webhooks.md
- group: agent
  href: https://artifacts.apis.io/infobip/skills/infobip-omnichannel-send-with-failover.md
  title: Send omnichannel with failover
  type: AgentSkill
  url: skills/infobip-omnichannel-send-with-failover.md
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.infobip.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.infobip.com/docs/essentials/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.infobip.com/policies/service-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infobip.com/policies/privacy-notice
- group: start
  title: ''
  type: Console
  url: https://portal.infobip.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.infobip.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infobip-community
- group: other
  title: ''
  type: Subprocessors
  url: https://www.infobip.com/policies/processors
- group: other
  title: ''
  type: DataResidency
  url: https://www.infobip.com/policies/processors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.infobip.com/data-processing-agreement
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.infobip.com/policies/privacy-notice
- group: other
  title: ''
  type: AITransparency
  url: https://cdn-web.infobip.com/uploads/2025/01/infobip-ai-privacy-whitepaper-public-1.pdf
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.infobip.com/policies/data-retention-notice
- group: commercial
  href: https://artifacts.apis.io/infobip/terms/infobip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/infobip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/infobip/privacy/infobip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/infobip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/infobip/compliance/infobip-compliance.yml
  title: ''
  type: Attestations
  url: compliance/infobip-compliance.yml
- group: other
  href: https://artifacts.apis.io/infobip/eligibility/infobip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/infobip-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/infobip/data-license/infobip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/infobip-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/infobip/agentic-development-workflow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/infobip-community/demystifying-evals-talk
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://infobip.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.infobip.com/.well-known/agent-skills/index.json
created: '2026-07-25'
description: 'Infobip is a global communications platform as a service (CPaaS) provider headquartered in Vodnjan, Croatia, and is Croatia''s largest technology company. It sells programmable messaging, voice, video, email and customer engagement APIs on top of direct connections into mobile network operators worldwide, sitting in the aggregator layer of the telecom value chain: it buys and resells carrier connectivity, and it is the developer-facing surface that most businesses actually integrate with rather than the carriers themselves. Its API posture is openly self-serve — a free-trial account, a documentation hub at infobip.com/docs/api, first-party SDKs in six languages, a public Postman workspace, remote MCP servers, and an unauthenticated OpenAPI 3.1 endpoint at https://api.infobip.com/platform/1/openapi that returns the complete specification for all public endpoints and webhooks, plus per-product specifications for 46 products. On the network-API side Infobip is a GSMA Open Gateway
  participant certified for SIM Swap and Number Verification (September 2025) and an Aduna channel partner, and it publishes callable CAMARA endpoints — Number Verification, SIM Swap, Device Location Verification and KYC Match — though CAMARA access itself is sales-gated behind a contact form even while the specification is public.'
finops:
- has_sources: true
  method: derived
  name: Infobip Finops
  primary_unit: active sender/service id
  service_category: ''
  slug: infobip-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: OmniAdvancedRequest
  property_count: 19
  slug: infobip-04790a6ae08cb63186016b6e4b8eb1c003a31d6a3227220686470a5721dc2d02-omni-advanced-request
- name: ArticleDetailResponse
  property_count: 24
  slug: infobip-09ef6171198229ad9a73a413d2271afa3ba31b9abbd6cd8a0cc9563fd721f1ed-article-detail-response
- name: TollFreeUnifiedNumberCampaignApiModel
  property_count: 40
  slug: infobip-2700ea5ecfd0574f21019319e90eb63416ede8263eab67e466c718c51cd1a77a-toll-free-unified-number-campaign-api-model
- name: QueryAiAssistantApiResponse
  property_count: 2
  slug: infobip-2a53d681c9399f766b0cfff54e0469d04419b36fc1603e6db03e69cc8ad55f34-query-ai-assistant-api-response
- name: RetrieveContextApiResponse
  property_count: 1
  slug: infobip-2a53d681c9399f766b0cfff54e0469d04419b36fc1603e6db03e69cc8ad55f34-retrieve-context-api-response
- name: RetrieveContextRequest
  property_count: 5
  slug: infobip-2a53d681c9399f766b0cfff54e0469d04419b36fc1603e6db03e69cc8ad55f34-retrieve-context-request
- name: SimpleAiAssistantQuery
  property_count: 4
  slug: infobip-2a53d681c9399f766b0cfff54e0469d04419b36fc1603e6db03e69cc8ad55f34-simple-ai-assistant-query
- name: SendMimeRequestSchema
  property_count: 13
  slug: infobip-34438aa163eb13a2a06ad96ae98170e41cc2ee8902e8b7655aba73ceb0bb23f1-send-mime-request-schema
- name: SendRequestSchema
  property_count: 37
  slug: infobip-34438aa163eb13a2a06ad96ae98170e41cc2ee8902e8b7655aba73ceb0bb23f1-send-request-schema
- name: CallLog
  property_count: 24
  slug: infobip-431fb79b0e816230968e14ba1e1c6fadb75cfde9cb3c381f4217b2777f48153f-call-log
- name: MoConfigurationRequest
  property_count: 4
  slug: infobip-7c77a2c703ce12a601f120565936de62cf48d1baf9232d5411f82fc339353553-mo-configuration-request
- name: EnrollmentSessionRequest
  property_count: 7
  slug: infobip-8a19359d3a412667abbd2d38733e247b91417d2a845ae41758328736ea0ecce9-enrollment-session-request
- name: ExtractionSessionRequest
  property_count: 7
  slug: infobip-8a19359d3a412667abbd2d38733e247b91417d2a845ae41758328736ea0ecce9-extraction-session-request
- name: VerificationSessionRequest
  property_count: 8
  slug: infobip-8a19359d3a412667abbd2d38733e247b91417d2a845ae41758328736ea0ecce9-verification-session-request
- name: IamPersonV2
  property_count: 22
  slug: infobip-a8ed60f1ed4abc0dfe4d5460edd3205f89585f2cd4b436e4d83a1231d28c264c-iam-person-v2
- name: RecordingMetadataApiModel
  property_count: 22
  slug: infobip-b979cda441a7c661201042835d7dc18eaec3fa68a2905164912469051f8b8866-recording-metadata-api-model
- name: CreateApiKeyRequest
  property_count: 8
  slug: infobip-bb8af9c2d2d4d677e25555100e31662e23d86ede8b5d73bbf4974b4decdd08d7-create-api-key-request
- name: UpdateApiKeyRequest
  property_count: 9
  slug: infobip-bb8af9c2d2d4d677e25555100e31662e23d86ede8b5d73bbf4974b4decdd08d7-update-api-key-request
- name: Message
  property_count: 15
  slug: infobip-c3b21d2ffef2552e10577daa67c904ac80618665b001ef386a4faefc515e78f3-message
- name: SmsOrVoiceMessage
  property_count: 12
  slug: infobip-c3b21d2ffef2552e10577daa67c904ac80618665b001ef386a4faefc515e78f3-sms-or-voice-message
- name: CreateRcsSenderApiRequest
  property_count: 16
  slug: infobip-c4d4776b979fea48176211c392051aca0dae21d75b7a9ca349c8f2eb95a84913-create-rcs-sender-api-request
- name: RcsSender
  property_count: 19
  slug: infobip-c4d4776b979fea48176211c392051aca0dae21d75b7a9ca349c8f2eb95a84913-rcs-sender
- name: CamaraKycMatchRequestDto
  property_count: 20
  slug: infobip-c4fb96364cd87b1d1d15720880c5153ef26f58342e4ec03b9d5896f2251f17ae-camara-kyc-match-request-dto
- name: CamaraKycMatchResponseDto
  property_count: 32
  slug: infobip-c4fb96364cd87b1d1d15720880c5153ef26f58342e4ec03b9d5896f2251f17ae-camara-kyc-match-response-dto
- name: SmvVerifyAdvancedRequestDto
  property_count: 8
  slug: infobip-c4fb96364cd87b1d1d15720880c5153ef26f58342e4ec03b9d5896f2251f17ae-smv-verify-advanced-request-dto
- name: AvailableProducts
  property_count: 1
  slug: infobip-d2eeca5070e19d116b5e48cb8dbc21132490d09f32a707af8c36324fa50d906d-available-products
- name: OpenAPI
  property_count: 0
  slug: infobip-d2eeca5070e19d116b5e48cb8dbc21132490d09f32a707af8c36324fa50d906d-open-api
- name: SegmentCreateDto
  property_count: 4
  slug: infobip-d76a8e2b7d80b5cb0751e11a31b96eabeaf6b2ec1de2932507f7f2749e61e91c-segment-create-dto
- name: SegmentResponseDto
  property_count: 7
  slug: infobip-d76a8e2b7d80b5cb0751e11a31b96eabeaf6b2ec1de2932507f7f2749e61e91c-segment-response-dto
- name: SegmentUpdateDto
  property_count: 4
  slug: infobip-d76a8e2b7d80b5cb0751e11a31b96eabeaf6b2ec1de2932507f7f2749e61e91c-segment-update-dto
jsonld:
- class_count: 0
  name: Infobip Agent Onboarding Faq Context
  property_count: 0
  slug: infobip-agent-onboarding-faq
- class_count: 0
  name: Infobip Agent Onboarding Howto Context
  property_count: 0
  slug: infobip-agent-onboarding-howto
- class_count: 120
  name: Infobip Context
  property_count: 193
  slug: infobip-context
layout: provider
mcp_servers:
- description: 'Infobip runs a FLEET of remote MCP servers rather than a single endpoint: one server

    per API product, all on https://mcp.infobip.com/{product}. Streamable HTTP is the

    default transport, SSE is availab'
  name: Infobip MCP Server
  slug: infobip-mcp-yml
modified: '2026-10-08'
name: Infobip
nav: Providers
network: true
overview: 'Infobip publishes 50 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI Hub API, Channels API, Connectivity API, and 3 more. Tagged areas include Telecommunications, Croatia, CPaaS, Messaging, and SMS.


  The Infobip catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 3 JSON-LD contexts, and 1 Spectral governance ruleset.


  Infobip''s developer surface includes authentication, documentation, API reference, SDKs, signup flow, pricing, changelog, and 138 more developer resources.'
plans:
- name: Infobip Plans Pricing
  plan_count: 4
  slug: infobip-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 37
  name: Infobip Rate Limits
  slug: infobip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Infobip API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: infobip-rules
scopes:
- name: Infobip Scopes
  scope_count: 159
  slug: infobip-scopes
  summary_line: 159 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 85.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.49
      facet: regulatory
      mean: 20.4
      score: 70.3
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 72.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.64
  coverage:
    artifact_dirs: 48
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.5
  facets:
    access_clarity: 97.9
    contract_governance: 35.6
    contract_quality: 75.3
    developer_ergonomics: 66.9
    discoverability: 83.3
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - croatia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 86.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 33.3
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 70.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/infobip/infobip-2026-08-07T170702.png
security:
- kind: authentication
  name: Infobip Authentication
  slug: infobip-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Infobip Domain Security
  slug: infobip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Infobip Vulnerability Disclosure
  slug: infobip-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Infobip Trust Center
  slug: infobip-trust-center
  summary_line: ISO 9001, ISO 22301, ISO 27001, ISO 27017, ISO 27018, SOC 2 Type 2, PCI DSS, CSA STAR Level 1, ENS Category Basic, GSMA Open Connectivity Certified, GSMA Mobile Connect Certified, Mobile Ecosystem Forum Certified, Philippines National Privacy Commission Seal of Registration
skill_count: 9
skills:
- name: infobip-agent-2fa-over-mcp
  slug: infobip-agent-2fa-over-mcp
  url: https://artifacts.apis.io/infobip/skills/infobip-agent-2fa-over-mcp.md
- name: manage-customer-profiles-in-people
  slug: infobip-manage-people-profiles
  url: https://artifacts.apis.io/infobip/skills/infobip-manage-people-profiles.md
- name: send-omnichannel-with-failover
  slug: infobip-omnichannel-send-with-failover
  url: https://artifacts.apis.io/infobip/skills/infobip-omnichannel-send-with-failover.md
- name: provision-number-and-wire-up-webhooks
  slug: infobip-provision-numbers-and-webhooks
  url: https://artifacts.apis.io/infobip/skills/infobip-provision-numbers-and-webhooks.md
- name: send-email-and-manage-deliverability
  slug: infobip-send-email-and-manage-deliverability
  url: https://artifacts.apis.io/infobip/skills/infobip-send-email-and-manage-deliverability.md
- name: send-sms-and-confirm-delivery
  slug: infobip-send-sms-and-confirm-delivery
  url: https://artifacts.apis.io/infobip/skills/infobip-send-sms-and-confirm-delivery.md
- name: send-whatsapp-template-message-and-handle-session
  slug: infobip-send-whatsapp-template-message
  url: https://artifacts.apis.io/infobip/skills/infobip-send-whatsapp-template-message.md
- name: two-factor-authentication
  slug: infobip-two-factor-authentication
  url: https://artifacts.apis.io/infobip/skills/infobip-two-factor-authentication.md
- name: verify-identity-with-network-apis
  slug: infobip-verify-identity-with-network-apis
  url: https://artifacts.apis.io/infobip/skills/infobip-verify-identity-with-network-apis.md
slug: infobip
tags:
- Telecommunications
- Croatia
- CPaaS
- Messaging
- SMS
- Voice
- RCS
- WhatsApp
- Email
- Network APIs
- CAMARA
- Open Gateway
- Identity Verification
- SIM Swap
- Number Verification
- Omnichannel
- Aggregator
- Customer Engagement
- Communications
website: https://www.infobip.com/
---
