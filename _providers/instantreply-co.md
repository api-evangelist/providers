---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API for Instant Reply, providing endpoints for messaging automation, lead capture, and booking.
  name: Instant Reply API
  slug: instant-reply-api
- baseURL: https://api.instantreply.co/v1
  baseurl_source: declared
  description: 'Instant Reply API as documented publicly: 72 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Instant Reply API
  slug: instantreply-co-api
artifact_total: 16
asyncapis:
- description: ''
  name: Instantreply Co Webhooks
  slug: instantreply-co-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/instantreply-co/plans/instantreply-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instantreply-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/rules/instantreply-co-rules.yml
  title: ''
  type: Spectral
  url: rules/instantreply-co-rules.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/json-ld/instantreply-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instantreply-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/instantreply-co/vocabulary/instantreply-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instantreply-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/asyncapi/instantreply-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/instantreply-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/data-model/instantreply-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instantreply-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/conventions/instantreply-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/instantreply-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/conventions/instantreply-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instantreply-co-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.instantreply.co/security
- group: auth
  href: https://artifacts.apis.io/instantreply-co/authentication/instantreply-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instantreply-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/instantreply-co/conformance/instantreply-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instantreply-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instantreply-co/llms/instantreply-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instantreply-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/instantreply-co/well-known/instantreply-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instantreply-co-security.txt
- group: auth
  href: https://artifacts.apis.io/instantreply-co/well-known/instantreply-co-instantreply-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/instantreply-co-instantreply-security.txt
- group: agent
  href: https://artifacts.apis.io/instantreply-co/well-known/instantreply-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instantreply-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/instantreply-co/hosts/instantreply-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instantreply-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/instantreply-co/packages/instantreply-co-packages.yml
  title: ''
  type: SDKs
  url: packages/instantreply-co-packages.yml
- group: build
  href: https://artifacts.apis.io/instantreply-co/packages/instantreply-co-packages.yml
  title: ''
  type: Packages
  url: packages/instantreply-co-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.instantreply.co/terms
- group: operate
  title: ''
  type: Support
  url: https://www.instantreply.co/help
- group: auth
  title: ''
  type: Security
  url: https://www.instantreply.co/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.instantreply.co/privacy
- group: start
  title: ''
  type: Login
  url: https://www.instantreply.co/login
- group: company
  title: ''
  type: Blog
  url: https://www.instantreply.co/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.instantreply.co&
- group: auth
  href: https://artifacts.apis.io/instantreply-co/security/instantreply-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/instantreply-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/instantreply-co/security/instantreply-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/instantreply-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/instantreply-co/security/instantreply-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instantreply-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instantreply.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.instantreply.co/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.instantreply.co/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.instantreply.co/developers/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.instantreply.co/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.instantreply.co/mcp
  - status: 401
    url: https://instantreply.co/api/mcp
  - status: 401
    url: https://www.instantreply.co/api/mcp
  - status: 200
    url: https://instantreply.co/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Instant Reply provides AI‑powered chat automation for WhatsApp, Instagram, and Messenger, offering a unified inbox, automated replies, lead capture, smart follow‑ups, and booking hand‑off. Designed for e‑commerce, medical spas, real‑estate, dental clinics, agencies and creators, it helps teams qualify leads, schedule appointments and close sales directly within social messaging platforms.
image: https://www.instantreply.co/og-image.png
json_schemas:
- name: GetV1ConversationsIdResponse
  property_count: 5
  slug: instantreply-co-get-v1-conversations-id-response
- name: GetV1TriggerStatusIdResponse
  property_count: 2
  slug: instantreply-co-get-v1-trigger-status-id-response
- name: PatchV1ConversationsIdRequest
  property_count: 4
  slug: instantreply-co-patch-v1-conversations-id-request
- name: PatchV1TicketsIdRequest
  property_count: 4
  slug: instantreply-co-patch-v1-tickets-id-request
- name: PostV1MessagesRequest
  property_count: 4
  slug: instantreply-co-post-v1-messages-request
- name: PostV1TemplatesIdSendRequest
  property_count: 2
  slug: instantreply-co-post-v1-templates-id-send-request
jsonld:
- class_count: 21
  name: Instantreply Co Context
  property_count: 27
  slug: instantreply-co-context
layout: provider
modified: '2026-11-12'
name: Instant Reply
nav: Providers
network: true
overview: 'Instant Reply is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Chatbots, Social Messaging, Lead Generation, and Automation.


  The Instant Reply catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Instant Reply''s developer surface includes authentication, support, engineering blog, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Instant Reply Plans Pricing
  plan_count: 10
  slug: instantreply-co-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Instant Reply API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: instantreply-co-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 17.9
      score: 34.1
      weight: 0.15
    base: 49.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instantreply-co/instantreply-co-2026-12-08T220816.png
security:
- kind: authentication
  name: Instant Reply Authentication
  slug: instantreply-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Instant Reply Domain Security
  slug: instantreply-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Instant Reply Vulnerability Disclosure
  slug: instantreply-co-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Instant Reply Trust Center
  slug: instantreply-co-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: instantreply-co
tags:
- Artificial Intelligence
- Chatbots
- Social Messaging
- Lead Generation
- Automation
website: https://instantreply.co/
---
