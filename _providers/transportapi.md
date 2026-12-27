---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TransportAPI Agentic Access
  operation_count: 7
  slug: transportapi-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://transportapi.com/v3/uk
  baseurl_source: declared
  description: Real-time and scheduled bus departure and arrival data
  name: TransportAPI Bus Information API
  slug: transportapi-bus-information-api
- baseURL: https://transportapi.com/v3/uk
  baseurl_source: declared
  description: Multimodal journey planning across Great Britain
  name: TransportAPI Journey Planner API
  slug: transportapi-journey-planner-api
- baseURL: https://transportapi.com/v3/uk
  baseurl_source: declared
  description: Transport stops, stations, and points of interest
  name: TransportAPI Places API
  slug: transportapi-places-api
- baseURL: https://transportapi.com/v3/uk
  baseurl_source: declared
  description: Real-time and scheduled rail departure and arrival data
  name: TransportAPI Rail Information API
  slug: transportapi-rail-information-api
artifact_total: 20
collections:
- collection_type: open
  name: Transport Bus Information API
  slug: open-transportapi-bus-information-api
- collection_type: open
  name: Transport Bus Information Journey Planner API
  slug: open-transportapi-journey-planner-api
- collection_type: open
  name: Transport Bus Information Places API
  slug: open-transportapi-places-api
- collection_type: open
  name: Transport Bus Information Rail Information API
  slug: open-transportapi-rail-information-api
- collection_type: open
  name: TransportAPI
  slug: open-transportapi
common:
- group: commercial
  href: https://artifacts.apis.io/transportapi/plans/transportapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transportapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transportapi/rate-limits/transportapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transportapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transportapi/finops/transportapi-finops.yml
  title: ''
  type: FinOps
  url: finops/transportapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/transportapi/agentic-access/transportapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transportapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/transportapi/security/transportapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transportapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transportapi/authentication/transportapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transportapi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transportapi
- group: company
  title: ''
  type: Website
  url: https://www.transportapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.transportapi.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.transportapi.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/transportapi
- group: company
  title: ''
  type: Blog
  url: https://www.transportapi.com/blog/
created: '2025-05-02'
description: TransportAPI is a managed data service provider for UK public transport, offering real-time and scheduled bus, rail, and multimodal transport data via REST and WebSocket APIs to power apps, websites, analytics, and data-mining workflows.
examples:
- key_count: 2
  name: TransportAPI Get Bus Stop Live Departures Example
  slug: transportapi-get-bus-stop-live-departures-example
- key_count: 2
  name: TransportAPI Plan Journey Example
  slug: transportapi-plan-journey-example
finops:
- has_sources: false
  method: generated
  name: TransportAPI Finops
  primary_unit: request
  service_category: API
  slug: transportapi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transportapi.png
json_structures:
- name: TransportAPI Departure Structure
  property_count: 0
  slug: transportapi-departure-structure
jsonld:
- class_count: 29
  name: Transportapi Context
  property_count: 0
  slug: transportapi-context
layout: provider
modified: '2026-05-19'
name: TransportAPI
nav: Providers
network: true
overview: 'TransportAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bus Information API, Journey Planner API, Places API, and 1 more. Tagged areas include Public Transit, Transport, United Kingdom, Real-Time, and Journey Planning.


  The TransportAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TransportAPI''s developer surface includes authentication, documentation, signup flow, GitHub presence, engineering blog, and 7 more developer resources.'
plans:
- name: TransportAPI Plans Pricing
  plan_count: 3
  slug: transportapi-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: TransportAPI Rate Limits
  slug: transportapi-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: TransportAPI API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 3
    info: 1
    warn: 4
  slug: transportapi-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.2
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 61.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/transportapi/transportapi-2026-06-20T195629.png
security:
- kind: authentication
  name: TransportAPI Authentication
  slug: transportapi-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: TransportAPI Domain Security
  slug: transportapi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: transportapi
tags:
- Public Transit
- Transport
- United Kingdom
- Real-Time
- Journey Planning
- Bus
- Rail
website: https://www.transportapi.com/
---
