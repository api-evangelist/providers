---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: wss://stream.aisstream.io/v0/stream
  baseurl_source: declared
  description: Real-time global AIS vessel-tracking stream delivered over a single WebSocket at "wss://stream.aisstream.io/v0/stream". The client connects, sends a JSON subscription message (APIKey plus BoundingBoxe
  name: AISStream AIS Stream API
  slug: aisstream-ais-stream-api
artifact_total: 9
asyncapis:
- description: 'AsyncAPI 2.6 description of **AISStream.io**, a free service that streams global real-time AIS (Automatic Identification System) vessel-tracking data over a **WebSocket**. This is a real, documented, '
  name: AISStream Real-Time AIS Stream (WebSocket)
  slug: aisstream-asyncapi
collections:
- collection_type: open
  name: AISStream AIS Stream API (WebSocket)
  slug: open-aisstream
common:
- group: design
  href: https://artifacts.apis.io/aisstream/rules/aisstream-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aisstream-asyncapi-spectral-rules.yml
- group: other
  href: https://artifacts.apis.io/aisstream/hosts/aisstream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aisstream-hosts.yml
- group: other
  href: https://artifacts.apis.io/aisstream/vendors/aisstream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aisstream-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisstream.io/privacypolicy
- group: auth
  href: https://artifacts.apis.io/aisstream/security/aisstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisstream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aisstream/authentication/aisstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisstream-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aisstream
- group: company
  title: ''
  type: Website
  url: https://aisstream.io
- group: docs
  title: ''
  type: Documentation
  url: https://aisstream.io/documentation
- group: commercial
  href: https://artifacts.apis.io/aisstream/plans/aisstream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisstream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aisstream/rate-limits/aisstream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aisstream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aisstream/finops/aisstream-finops.yml
  title: ''
  type: FinOps
  url: finops/aisstream-finops.yml
coverage:
  detail: Documentation is public but provides no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://aisstream.io/documentation
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-12'
description: AISStream provides a free, real‑time maritime data service that streams global Automatic Identification System (AIS) vessel‑tracking information over a secure WebSocket endpoint. Users obtain an API key, connect to wss://stream.aisstream.io/v0/stream, and subscribe with geographic bounding boxes, optional MMSI filters, and message‑type selections. The platform continuously delivers decoded AIS messages—including position reports, ship static data, and the full suite of ITU‑R M.1371 message types—wrapped in a structured envelope. The service is WebSocket‑only, with no REST API, enabling developers to integrate live ship movement, accident monitoring, and cargo insights into applications.
finops:
- has_sources: true
  method: generated
  name: AISStream Finops
  primary_unit: ''
  service_category: Location and Mapping
  slug: aisstream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aisstream.png
layout: provider
modified: '2026-07-12'
name: AISStream
nav: Providers
network: true
overview: 'AISStream is listed with 1 API on the [APIs.io](https://apis.io/) network: AIS Stream API. Tagged areas include Vessel Tracking, AIS, Maritime, Ship Tracking, and Real-Time Data.


  The AISStream catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AISStream''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: AISStream Plans Pricing
  plan_count: 1
  slug: aisstream-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: AISStream Rate Limits
  slug: aisstream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: AISStream — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: aisstream-asyncapi-spectral-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 15.1
      score: 9.3
      weight: 0.15
    base: 30.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 11.4
    contract_quality: 43.8
    developer_ergonomics: 39.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aisstream/aisstream-2026-07-25T195450.png
security:
- kind: authentication
  name: AISStream Authentication
  slug: aisstream-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: AISStream Domain Security
  slug: aisstream-domain-security
  summary_line: TLSv1.3
slug: aisstream
tags:
- Vessel Tracking
- AIS
- Maritime
- Ship Tracking
- Real-Time Data
- WebSocket
- Streaming
- Ships
- Maritime Data
- Location
- Real-Time
website: https://aisstream.io
---
