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
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: TrackCourier.io Agentic Access
  operation_count: 22
  slug: trackcourier-io-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 2
apis:
- baseURL: https://api.trackcourier.io
  baseurl_source: declared
  description: The Couriers API from TrackCourier.io, for couriers.
  name: TrackCourier.io Couriers API
  slug: trackcourier-io-couriers-api
- baseURL: https://api.trackcourier.io
  baseurl_source: declared
  description: The Tracking API from TrackCourier.io, for tracking.
  name: TrackCourier.io Tracking API
  slug: trackcourier-io-tracking-api
- baseURL: https://api.trackcourier.io
  baseurl_source: declared
  description: The Webhooks API from TrackCourier.io, for webhooks.
  name: TrackCourier.io Webhooks API
  slug: trackcourier-io-webhooks-api
artifact_total: 16
asyncapis:
- description: ''
  name: Trackcourier Io Webhooks
  slug: trackcourier-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/trackcourier-io/agentic-access/trackcourier-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trackcourier-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/json-ld/trackcourier-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trackcourier-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/trackcourier-io/asyncapi/trackcourier-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trackcourier-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/data-model/trackcourier-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trackcourier-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/errors/trackcourier-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trackcourier-io-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/trackcourier-io/authentication/trackcourier-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trackcourier-io-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/trackcourier-io/plans/trackcourier-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trackcourier-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/rules/trackcourier-io-rules.yml
  title: ''
  type: Spectral
  url: rules/trackcourier-io-rules.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/vocabulary/trackcourier-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trackcourier-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/trackcourier-io/changelog/trackcourier-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trackcourier-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/trackcourier-io/conformance/trackcourier-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trackcourier-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trackcourier-io/llms/trackcourier-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trackcourier-io-llms.txt
- group: other
  href: https://artifacts.apis.io/trackcourier-io/hosts/trackcourier-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trackcourier-io-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.trackcourier.io/privacy
- group: start
  title: ''
  type: Login
  url: https://api.trackcourier.io/auth/login
- group: company
  title: ''
  type: Blog
  url: https://trackcourier.io/blog
- group: auth
  href: https://artifacts.apis.io/trackcourier-io/security/trackcourier-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trackcourier-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.trackcourier.io
- group: docs
  title: ''
  type: Documentation
  url: https://api.trackcourier.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://api.trackcourier.io/pricing
coverage:
  checked: '2026-12-08'
  detail: Documentation is provided as HTML pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://api.trackcourier.io/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: Track shipments from Speed Post, DTDC, Delhivery, Blue Dart and many more couriers with a single API.
json_schemas:
- name: Error
  property_count: 3
  slug: trackcourier-io-error
- name: WebhookCreateRequest
  property_count: 5
  slug: trackcourier-io-webhook-create-request
- name: Webhook
  property_count: 11
  slug: trackcourier-io-webhook
- name: WebhookSigningSecret
  property_count: 2
  slug: trackcourier-io-webhook-signing-secret
- name: WebhookUpdateRequest
  property_count: 5
  slug: trackcourier-io-webhook-update-request
- name: WebhookWithItsSigningSecret
  property_count: 12
  slug: trackcourier-io-webhook-with-its-signing-secret
jsonld:
- class_count: 22
  name: Trackcourier Io Context
  property_count: 50
  slug: trackcourier-io-context
layout: provider
modified: '2026-12-08'
name: TrackCourier.io
nav: Providers
network: true
overview: 'TrackCourier.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Couriers API, Tracking API, and Webhooks API. Tagged areas include Shipment Tracking, Tracking API, Logistics, and Tracking History.


  The TrackCourier.io catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TrackCourier.io''s developer surface includes authentication, changelog, engineering blog, documentation, pricing, and 15 more developer resources.'
plans:
- name: TrackCourier.io Plans Pricing
  plan_count: 3
  slug: trackcourier-io-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TrackCourier.io API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 2
  slug: trackcourier-io-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.73
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.7
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 70.2
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 21.4
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 25.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TrackCourier.io Authentication
  slug: trackcourier-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TrackCourier.io Domain Security
  slug: trackcourier-io-domain-security
  summary_line: TLSv1.3
slug: trackcourier-io
tags:
- Shipment Tracking
- Tracking API
- Logistics
- Tracking History
website: https://api.trackcourier.io
---
