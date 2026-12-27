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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Unifonic Conversations API sends WhatsApp template and session messages and manages the WhatsApp service: template management and Meta catalog retrieval endpoints, incoming-message and delivery-st'
  name: Unifonic Conversations (WhatsApp) API
  slug: unifonic-conversations-whatsapp-api
- baseURL: https://voice.unifonic.com/v1
  baseurl_source: contract
  description: The Call Management and Status API from Unifonic — 2 operation(s) for call management and status.
  name: Unifonic Call Management and Status API
  phrasing_intents:
  - id: CreateCall
    intent: Place an outbound voice call
    question: How do I make an outbound phone call to a number?
  - id: retrieveStatusOfCall
    intent: Check the status of an outbound call
    question: Did the outbound call to a number go through?
  phrasing_ops: 2
  slug: unifonic-call-management-and-status-api
- baseURL: https://voice.unifonic.com/v1
  baseurl_source: contract
  description: The Call Queue Management API from Unifonic — 2 operation(s) for call queue management.
  name: Unifonic Call Queue Management API
  phrasing_intents:
  - id: getSpecificQueue
    intent: Get a call queue's details
    question: What are the settings of a specific call queue?
  - id: dequeueFIFO
    intent: Dequeue the next caller to an agent
    question: How do I take the next caller out of a queue and send them to an agent?
  phrasing_ops: 2
  slug: unifonic-call-queue-management-api
- baseURL: https://voice.unifonic.com/v1
  baseurl_source: contract
  description: The Number Masking API from Unifonic — 3 operation(s) for number masking.
  name: Unifonic Number Masking API
  phrasing_intents:
  - id: retrieveAllMaskingSessions
    intent: List number masking sessions
    question: Which masked calls have been set up between two parties?
  - id: createTwoWayNumberMaskingSession
    intent: Create a two-party number mask
    question: How do I hide both callers' numbers in a call?
  - id: createOneWayNumberMaskingSession
    intent: Create a one-party number mask
    question: Can I hide only one caller's number?
  - id: retrieveSpecificMaskingSession
    intent: Get a masking session
    question: What are the details of one masking session?
  - id: deactivatesNumberMaskingSession
    intent: Deactivate a masking session
    question: How do I stop masked calling between two parties?
  phrasing_ops: 5
  slug: unifonic-number-masking-api
- baseURL: https://el.cloud.unifonic.com
  baseurl_source: declared
  description: The Rest API from Unifonic — 3 operation(s) for rest.
  name: Unifonic Rest API
  phrasing_intents:
  - id: StopScheduledMessages
    intent: Cancel a scheduled SMS
    question: How do I stop a scheduled SMS before it goes out?
  - id: SendScheduledMessages
    intent: Schedule an SMS for later
    question: How do I schedule an SMS to go out at a specific time?
  - id: ScheduledMessageDetails
    intent: List scheduled SMS messages
    question: Which SMS messages have I scheduled to send?
  - id: GetMessageDetails
    intent: Get details of sent SMS messages
    question: What is the status of a particular SMS I sent?
  - id: Sendmessage
    intent: Send an SMS now
    question: How do I send a text message to a mobile number right away?
  phrasing_ops: 5
  slug: unifonic-rest-api
- baseURL: https://authenticate.cloud.api.unifonic.com
  baseurl_source: contract
  description: The Verifications API from Unifonic — 2 operation(s) for verifications.
  name: Unifonic Verifications API
  phrasing_intents:
  - id: CheckVerification
    intent: Verify an OTP code
    question: How do I check whether a user's entered code is correct?
  - id: CreateVerification
    intent: Send a verification code
    question: How do I send a one-time code to a user's phone?
  phrasing_ops: 2
  slug: unifonic-verifications-api
- baseURL: https://voice.unifonic.com/v1
  baseurl_source: contract
  description: The Webhooks API from Unifonic — 1 operation(s) for webhooks.
  name: Unifonic Webhooks API
  phrasing_intents:
  - id: createsWebhook
    intent: Create a webhook for a voice app
    question: How do I get voice call events pushed to my server?
  phrasing_ops: 1
  slug: unifonic-webhooks-api
- baseURL: https://el.cloud.unifonic.com
  baseurl_source: declared
  description: The Wrapper API from Unifonic — 2 operation(s) for wrapper.
  name: Unifonic Wrapper API
  phrasing_intents:
  - id: GetmsgQuery
    intent: Get a sent message's details
    question: How do I check the status of a message I sent?
  - id: PostSendmessage
    intent: Send an SMS to a number
    question: How do I send a text message to a mobile number?
  phrasing_ops: 2
  slug: unifonic-wrapper-api
artifact_total: 34
asyncapis:
- description: ''
  name: Unifonic Webhooks
  slug: unifonic-webhooks
collections:
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status API
  slug: postman-unifonic-call-management-and-status-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Call Queue Management API
  slug: postman-unifonic-call-queue-management-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Number Masking API
  slug: postman-unifonic-number-masking-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Rest API
  slug: postman-unifonic-rest-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Verifications API
  slug: postman-unifonic-verifications-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Webhooks API
  slug: postman-unifonic-webhooks-api
- collection_type: postman
  name: Unifonic Authenticate Call Management and Status Wrapper API
  slug: postman-unifonic-wrapper-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status API
  slug: open-unifonic-call-management-and-status-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Call Queue Management API
  slug: open-unifonic-call-queue-management-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Number Masking API
  slug: open-unifonic-number-masking-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Rest API
  slug: open-unifonic-rest-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Verifications API
  slug: open-unifonic-verifications-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Webhooks API
  slug: open-unifonic-webhooks-api
- collection_type: open
  name: Unifonic Authenticate Call Management and Status Wrapper API
  slug: open-unifonic-wrapper-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unifonic.com/en/pricing
- group: commercial
  href: https://artifacts.apis.io/unifonic/plans/unifonic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unifonic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/unifonic/capabilities/unifonic-capability-edges.yml
  title: Unifonic Business Capability Map
  type: CapabilityMap
  url: capabilities/unifonic-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/unifonic/overlays/unifonic-authenticate-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unifonic-authenticate-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unifonic/overview
- group: auth
  href: https://artifacts.apis.io/unifonic/security/unifonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unifonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unifonic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.unifonic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unifonic.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.unifonic.com/articles/api-documentation/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unifonic.com/articles/api-documentation/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.unifonic.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.unifonic.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.unifonic.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://cloud.unifonic.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unifonic.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unifonic.com/en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unifonic.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.unifonic.com/articles/release-notes-publication/2026-release-notes
- group: operate
  href: https://artifacts.apis.io/unifonic/changelog/unifonic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unifonic-changelog.yml
- group: design
  href: https://artifacts.apis.io/unifonic/lifecycle/unifonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unifonic-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unifonic/errors/unifonic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unifonic-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/unifonic/authentication/unifonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unifonic-authentication.yml
- group: design
  href: https://artifacts.apis.io/unifonic/conventions/unifonic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unifonic-conventions.yml
- group: design
  href: https://artifacts.apis.io/unifonic/conformance/unifonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unifonic-conformance.yml
- group: build
  href: https://artifacts.apis.io/unifonic/packages/unifonic-packages.yml
  title: ''
  type: Packages
  url: packages/unifonic-packages.yml
- group: build
  href: https://artifacts.apis.io/unifonic/packages/unifonic-packages.yml
  title: ''
  type: SDKs
  url: packages/unifonic-packages.yml
- group: design
  href: https://artifacts.apis.io/unifonic/components/unifonic-components.yml
  title: ''
  type: Components
  url: components/unifonic-components.yml
- group: design
  href: https://artifacts.apis.io/unifonic/data-model/unifonic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unifonic-data-model.yml
- group: start
  href: https://artifacts.apis.io/unifonic/sandbox/unifonic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unifonic-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unifonic/asyncapi/unifonic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unifonic-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/unifonic/mcp/unifonic-mcp.yml
  title: Unifonic MCP manifest (community server + candidate tools)
  type: MCPServer
  url: mcp/unifonic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unifonic/llms/unifonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unifonic-llms.txt
- group: agent
  href: https://artifacts.apis.io/unifonic/well-known/unifonic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unifonic-well-known.yml
- group: agent
  href: https://artifacts.apis.io/unifonic/skills/_index.yml
  title: Unifonic Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/unifonic/security/unifonic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unifonic-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.unifonic.com/en/legal/trust-centre
- group: commercial
  href: https://artifacts.apis.io/unifonic/terms/unifonic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unifonic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unifonic/privacy/unifonic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unifonic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unifonic/compliance/unifonic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unifonic-compliance.yml
- group: other
  href: https://artifacts.apis.io/unifonic/eligibility/unifonic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unifonic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unifonic/data-license/unifonic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unifonic-data-license.yml
created: '2026-07-17'
description: Unifonic is a Saudi Arabia-based customer engagement and CPaaS platform, backed by SoftBank Vision Fund, that powers SMS, WhatsApp, voice, push notification, and OTP-verification communication for enterprises across the Middle East and beyond. Its developer surface spans an SMS (NextGen) REST API, an Authenticate API for multi-channel OTP verification, Voice APIs for calls, IVR, and number masking, and a WhatsApp Conversations API with template, session, and management endpoints, alongside webhooks for delivery status and channel events, mobile push SDKs, a web event-tracking SDK, chatbot and Flow Studio automation products, and a WhatsApp sandbox for testing.
finops:
- has_sources: true
  method: derived
  name: Unifonic Finops
  primary_unit: subscription
  service_category: ''
  slug: unifonic-finops
  template: false
image: https://www.unifonic.com/hubfs/UNI_Logo_RGB-01.png
layout: provider
mcp_servers:
- description: Unifonic publishes no official MCP server (no MCP mention in the docs, no official GitHub organization, nothing in the MCP registry). A community-built MCP server exists on npm — @theyahia/unifonic-mc
  name: Unifonic MCP manifest (community server + candidate tools)
  slug: unifonic-mcp-manifest-community-server-candidate-tools
modified: '2026-07-21'
name: Unifonic
nav: Providers
network: true
overview: 'Unifonic publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Call Management and Status API, Call Queue Management API, Number Masking API, and 5 more. Tagged areas include Company, Enterprise, CPaaS, Messaging, and SMS.


  The Unifonic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unifonic''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, release notes, and 35 more developer resources.'
plans:
- name: Unifonic Plans Pricing
  plan_count: 3
  slug: unifonic-plans-pricing
- name: Unifonic Price Estimates
  plan_count: 0
  slug: unifonic-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Unifonic API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 6
  slug: unifonic-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.44
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 13.6
    contract_quality: 54.1
    developer_ergonomics: 72.7
    discoverability: 71.4
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unifonic/unifonic-2026-08-17T082602.png
security:
- kind: authentication
  name: Unifonic Authentication
  slug: unifonic-authentication
  summary_line: http-basic/apiKey · 4 schemes
- kind: domain-security
  name: Unifonic Domain Security
  slug: unifonic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Unifonic Trust Center
  slug: unifonic-trust-center
  summary_line: ISO 27001, ISO 42001, ISO 27017, ISO 27018, CSA STAR Level 2, SOC 2 Type I, SOC 2 Type II
skill_count: 3
skills:
- name: unifonic-send-sms
  slug: unifonic-send-sms
  url: https://artifacts.apis.io/unifonic/skills/unifonic-send-sms.md
- name: unifonic-verify-otp
  slug: unifonic-verify-otp
  url: https://artifacts.apis.io/unifonic/skills/unifonic-verify-otp.md
- name: unifonic-voice-call
  slug: unifonic-voice-call
  url: https://artifacts.apis.io/unifonic/skills/unifonic-voice-call.md
slug: unifonic
tags:
- Company
- Enterprise
- CPaaS
- Messaging
- SMS
- WhatsApp
- Voice
- Push Notifications
- OTP
- Customer Engagement
- Saudi Arabia
- MENA
website: https://www.unifonic.com/
---
