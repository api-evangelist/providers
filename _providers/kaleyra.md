---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Kaleyra Agentic Access
  operation_count: 7
  slug: kaleyra-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 1
apis:
- description: Send single and batch transactional email (Email API v2) with domain management, templates, webhooks, and delivery statistics.
  name: Kaleyra Email API
  slug: kaleyra-email-api
- description: Account-level platform operations - subaccount management, billing, numbers provisioning, callback profiles, consent, and blocklist management.
  name: Kaleyra Platform API
  slug: kaleyra-platform-api
- baseURL: https://api.kaleyra.io
  baseurl_source: declared
  description: Send SMS, WhatsApp, and RCS messages and read their status.
  name: Kaleyra Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send an SMS, WhatsApp or RCS message
    question: How do I send a text message to a customer's phone number?
  - id: listMessages
    intent: List message logs and delivery status
    question: Which messages did my account send and what was their delivery status?
  - id: getMessageStatus
    intent: Check the delivery status of one message
    question: Did a specific message get delivered to the recipient?
  phrasing_ops: 3
  slug: kaleyra-messages-api
- baseURL: https://api.kaleyra.io
  baseurl_source: declared
  description: Generate and validate one-time passwords (OTP).
  name: Kaleyra Verify API
  phrasing_intents:
  - id: generateOtp
    intent: Send an OTP to a phone number
    question: How do I send a one-time password to a user's phone?
  - id: validateOtp
    intent: Validate an OTP
    question: How do I check that a user's entered code is correct?
  phrasing_ops: 2
  slug: kaleyra-verify-api
- baseURL: https://api.kaleyra.io
  baseurl_source: declared
  description: Kaleyra Video (WebRTC) room orchestration via REST.
  name: Kaleyra Video API
  phrasing_intents:
  - id: createVideoRoom
    intent: Create a WebRTC video room
    question: How do I start a video call with several participants?
  phrasing_ops: 1
  slug: kaleyra-video-api
- baseURL: https://api.kaleyra.io
  baseurl_source: declared
  description: Click-to-call and outbound voice.
  name: Kaleyra Voice API
  phrasing_intents:
  - id: clickToCall
    intent: Place a click-to-call bridged voice call
    question: How do I connect two people with a click-to-call bridge?
  phrasing_ops: 1
  slug: kaleyra-voice-api
artifact_total: 38
asyncapis:
- description: ''
  name: Kaleyra Webhooks
  slug: kaleyra-webhooks
collections:
- collection_type: postman
  name: Kaleyra CPaaS Messages API
  slug: postman-kaleyra-messages-api
- collection_type: postman
  name: Kaleyra CPaaS Messages Verify API
  slug: postman-kaleyra-verify-api
- collection_type: postman
  name: Kaleyra CPaaS Messages Video API
  slug: postman-kaleyra-video-api
- collection_type: postman
  name: Kaleyra CPaaS Messages Voice API
  slug: postman-kaleyra-voice-api
- collection_type: open
  name: Kaleyra CPaaS Messages API
  slug: open-kaleyra-messages-api
- collection_type: open
  name: Kaleyra CPaaS Messages Verify API
  slug: open-kaleyra-verify-api
- collection_type: open
  name: Kaleyra CPaaS Messages Video API
  slug: open-kaleyra-video-api
- collection_type: open
  name: Kaleyra CPaaS Messages Voice API
  slug: open-kaleyra-voice-api
common:
- group: design
  href: https://artifacts.apis.io/kaleyra/rules/kaleyra-rules.yml
  title: ''
  type: Spectral
  url: rules/kaleyra-rules.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/json-ld/kaleyra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaleyra-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaleyra/vocabulary/kaleyra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaleyra-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.kaleyra.io/docs/release-notes-summary
- group: design
  href: https://artifacts.apis.io/kaleyra/errors/kaleyra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaleyra-problem-types.yml
- group: other
  href: https://artifacts.apis.io/kaleyra/hosts/kaleyra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaleyra-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaleyra/integrations/kaleyra-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kaleyra-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kaleyra/vendors/kaleyra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaleyra-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://www.tatacommunications.com/sandbox
- group: company
  title: ''
  type: Newsroom
  url: https://www.tatacommunications.com/knowledge-base/tag/media
- group: start
  title: ''
  type: Login
  url: https://www.tatacommunications.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.tatacommunications.com/about/leadership
- group: other
  href: https://artifacts.apis.io/kaleyra/capabilities/kaleyra-capability-edges.yml
  title: Kaleyra Bu
  type: CapabilityMap
  url: capabilities/kaleyra-capability-edges.yml
- group: company
  title: Kaleyrasiness Capability Map
  type: Website
  url: https://www.tatacommunications.com/kaleyra
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kaleyra/overview
- group: agent
  href: https://artifacts.apis.io/kaleyra/agentic-access/kaleyra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaleyra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kaleyra/security/kaleyra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kaleyra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kaleyra/security/kaleyra-trust-center.yml
  title: ''
  type: Compliance
  url: security/kaleyra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kaleyra/security/kaleyra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kaleyra-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.kaleyra.com/security/
- group: auth
  href: https://artifacts.apis.io/kaleyra/security/kaleyra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaleyra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kaleyra/authentication/kaleyra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaleyra-authentication.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/conformance/kaleyra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaleyra-conformance.yml
- group: build
  href: https://artifacts.apis.io/kaleyra/packages/kaleyra-packages.yml
  title: ''
  type: Packages
  url: packages/kaleyra-packages.yml
- group: build
  href: https://artifacts.apis.io/kaleyra/packages/kaleyra-packages.yml
  title: ''
  type: SDKs
  url: packages/kaleyra-packages.yml
- group: agent
  href: https://artifacts.apis.io/kaleyra/well-known/kaleyra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaleyra-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kaleyra/mcp/kaleyra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kaleyra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kaleyra/llms/kaleyra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaleyra-llms.txt
- group: other
  href: https://artifacts.apis.io/kaleyra/overlays/kaleyra-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaleyra-overlay.yaml
- group: design
  href: https://artifacts.apis.io/kaleyra/errors/kaleyra-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/kaleyra-error-codes.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/lifecycle/kaleyra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kaleyra-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaleyra.io/
- group: design
  href: https://artifacts.apis.io/kaleyra/conventions/kaleyra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kaleyra-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kaleyra/changelog/kaleyra-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kaleyra-changelog.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/components/kaleyra-components.yml
  title: ''
  type: Components
  url: components/kaleyra-components.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/data-model/kaleyra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaleyra-data-model.yml
- group: design
  href: https://artifacts.apis.io/kaleyra/asyncapi/kaleyra-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kaleyra-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kaleyra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kaleyra.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.kaleyra.io/docs/kcloud-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kaleyra.io/reference/api-reference-overview
- group: operate
  title: ''
  type: Support
  url: https://support.kaleyra.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kaleyra
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaleyra.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaleyra.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/kaleyra/collections/kaleyra.postman_collection.json
  title: ''
  type: Postman
  url: collections/kaleyra.postman_collection.json
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaleyra
- group: company
  title: ''
  type: Website
  url: https://www.kaleyra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kaleyra.io/
- group: commercial
  href: https://artifacts.apis.io/kaleyra/plans/kaleyra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaleyra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaleyra/rate-limits/kaleyra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaleyra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kaleyra/finops/kaleyra-finops.yml
  title: ''
  type: FinOps
  url: finops/kaleyra-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kaleyra.com/blog/
- group: other
  href: https://artifacts.apis.io/kaleyra/privacy/kaleyra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaleyra-privacy-policy.yml
coverage:
  detail: Documentation pages return HTML shells and require JS rendering, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.kaleyra.io/llms.txt
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Kaleyra is a global omnichannel CPaaS provider (a Tata Communications company since October 2023) offering SMS, WhatsApp, RCS, Voice, Email, Verify (OTP), and Video communication APIs. Its REST APIs authenticate with an api-key header, address accounts by SID in the path, and are served from region-specific hosts for India, APAC, and EU data residency.
finops:
- has_sources: true
  method: generated
  name: Kaleyra Finops
  primary_unit: ''
  service_category: Communication and Messaging
  slug: kaleyra-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kaleyra.png
json_schemas:
- name: ClickToCallRequest
  property_count: 4
  slug: kaleyra-click-to-call-request
- name: CreateRoomRequest
  property_count: 3
  slug: kaleyra-create-room-request
- name: GenerateOtpRequest
  property_count: 3
  slug: kaleyra-generate-otp-request
- name: MessageLogResponse
  property_count: 1
  slug: kaleyra-message-log-response
- name: MessageResponse
  property_count: 4
  slug: kaleyra-message-response
- name: RoomResponse
  property_count: 3
  slug: kaleyra-room-response
- name: SendMessageRequest
  property_count: 7
  slug: kaleyra-send-message-request
- name: VerifyResponse
  property_count: 3
  slug: kaleyra-verify-response
- name: VoiceResponse
  property_count: 2
  slug: kaleyra-voice-response
jsonld:
- class_count: 10
  name: Kaleyra Context
  property_count: 23
  slug: kaleyra-context
layout: provider
modified: '2026-07-17'
name: Kaleyra
nav: Providers
network: true
overview: 'Kaleyra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Messages API, Verify API, Video API, and 3 more. Tagged areas include CPaaS, Messaging, SMS, WhatsApp, and Voice.


  The Kaleyra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Kaleyra''s developer surface includes sandbox, authentication, changelog, getting-started guide, API reference, support, documentation, and 47 more developer resources.'
plans:
- name: Kaleyra Plans Pricing
  plan_count: 2
  slug: kaleyra-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Kaleyra Rate Limits
  slug: kaleyra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Kaleyra API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: kaleyra-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 20.4
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.79
  coverage:
    artifact_dirs: 43
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 72.7
    discoverability: 76.8
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kaleyra/kaleyra-2026-07-25T223430.png
security:
- kind: authentication
  name: Kaleyra Authentication
  slug: kaleyra-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kaleyra Domain Security
  slug: kaleyra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kaleyra Vulnerability Disclosure
  slug: kaleyra-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kaleyra Trust Center
  slug: kaleyra-trust-center
  summary_line: ISO 27001, SOC 2, GDPR, HIPAA, PCI DSS
skill_count: 4
skills:
- name: Place a click-to-call bridged call
  slug: kaleyra-click-to-call
  url: https://artifacts.apis.io/kaleyra/skills/kaleyra-click-to-call.md
- name: Create a Kaleyra Video room
  slug: kaleyra-create-video-room
  url: https://artifacts.apis.io/kaleyra/skills/kaleyra-create-video-room.md
- name: send-an-sms-and-track-delivery
  slug: kaleyra-send-sms
  url: https://artifacts.apis.io/kaleyra/skills/kaleyra-send-sms.md
- name: verify-a-user-with-an-otp
  slug: kaleyra-verify-otp
  url: https://artifacts.apis.io/kaleyra/skills/kaleyra-verify-otp.md
slug: kaleyra
tags:
- CPaaS
- Messaging
- SMS
- WhatsApp
- Voice
- OTP
- India
website: https://www.tatacommunications.com/kaleyra
---
