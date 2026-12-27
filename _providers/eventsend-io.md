---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Reference for POST /api/events — fields, limits, levels, idempotency, rate limits, and every response code.
  name: Events API
  slug: events-api
- description: 'EventSend API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: EventSend API
  slug: eventsend-io-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/eventsend-io/rate-limits/eventsend-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eventsend-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/rules/eventsend-io-rules.yml
  title: ''
  type: Spectral
  url: rules/eventsend-io-rules.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/json-ld/eventsend-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eventsend-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/eventsend-io/vocabulary/eventsend-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eventsend-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/data-model/eventsend-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eventsend-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/conventions/eventsend-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eventsend-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/conventions/eventsend-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eventsend-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eventsend-io/authentication/eventsend-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eventsend-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/eventsend-io/conformance/eventsend-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eventsend-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eventsend-io/llms/eventsend-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eventsend-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/eventsend-io/mcp/eventsend-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eventsend-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eventsend-io/well-known/eventsend-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eventsend-io-security.txt
- group: agent
  href: https://artifacts.apis.io/eventsend-io/well-known/eventsend-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eventsend-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eventsend-io/hosts/eventsend-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eventsend-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/eventsend-io/vendors/eventsend-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eventsend-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://eventsend.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/eventsend-io/security/eventsend-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eventsend-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eventsend-io/security/eventsend-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eventsend-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eventsend.io/
- group: docs
  title: ''
  type: Documentation
  url: https://eventsend.io/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eventsend.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://eventsend.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://eventsend.io/docs
- group: company
  title: ''
  type: Blog
  url: https://eventsend.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eventsend.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eventsend.io/privacy
- group: start
  title: ''
  type: Login
  url: https://eventsend.io/login
- group: commercial
  href: https://artifacts.apis.io/eventsend-io/terms/eventsend-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eventsend-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eventsend-io/privacy/eventsend-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eventsend-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eventsend-io/eligibility/eventsend-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eventsend-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/eventsend-io/data-license/eventsend-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eventsend-io-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is published.
  evidence:
  - status: 200
    url: https://eventsend.io/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: EventSend provides a platform for product teams to capture, store, and analyze application events. It offers a searchable event feed with built-in analytics, and enables routing of events to collaboration tools such as Slack, Discord, Telegram, as well as push notifications and custom webhooks, all via a simple HTTP POST. The service helps teams monitor user behavior, debug issues, and integrate event data into existing workflows.
image: https://eventsend.io/images/social/og-image-528edf786e44324cbdb93787ead42cca.png?vsn=d
json_schemas:
- name: PostApiEventsEsYourTokenRequest
  property_count: 8
  slug: eventsend-io-post-api-events-es-your-token-request
- name: PostApiEventsEsYourTokenResponse
  property_count: 4
  slug: eventsend-io-post-api-events-es-your-token-response
- name: PostApiEventsRequest
  property_count: 8
  slug: eventsend-io-post-api-events-request
- name: PostApiEventsResponse
  property_count: 4
  slug: eventsend-io-post-api-events-response
- name: PostV2EnqueueRequest
  property_count: 4
  slug: eventsend-io-post-v2-enqueue-request
- name: PostYourEndpointRequest
  property_count: 6
  slug: eventsend-io-post-your-endpoint-request
jsonld:
- class_count: 10
  name: Eventsend Io Context
  property_count: 24
  slug: eventsend-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at eventsend.io.
  name: EventSend MCP Server
  slug: eventsend-io-mcp-yml
modified: '2026-11-07'
name: EventSend
nav: Providers
network: true
overview: 'EventSend is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Event Tracking, Analytics, Webhook, Integration, and Product Teams.


  The EventSend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EventSend''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 26 more developer resources.'
plans:
- name: EventSend Plans Pricing
  plan_count: 0
  slug: eventsend-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: EventSend Rate Limits
  slug: eventsend-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: EventSend API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 1
  slug: eventsend-io-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 39.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.73
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 51.2
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EventSend Authentication
  slug: eventsend-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EventSend Domain Security
  slug: eventsend-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EventSend Vulnerability Disclosure
  slug: eventsend-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: eventsend-io
tags:
- Event Tracking
- Analytics
- Webhook
- Integration
- Product Teams
website: https://eventsend.io/
---
