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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: RateHawk Agentic Access
  operation_count: 13
  slug: ratehawk-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Booking API from RateHawk — 3 operation(s) for booking.
  name: RateHawk Booking API
  slug: ratehawk-booking-api
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Cancellation API from RateHawk — 1 operation(s) for cancellation.
  name: RateHawk Cancellation API
  slug: ratehawk-cancellation-api
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Hotel Content API from RateHawk — 2 operation(s) for hotel content.
  name: RateHawk Hotel Content API
  slug: ratehawk-hotel-content-api
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Hotel Search API from RateHawk — 4 operation(s) for hotel search.
  name: RateHawk Hotel Search API
  slug: ratehawk-hotel-search-api
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Orders API from RateHawk — 2 operation(s) for orders.
  name: RateHawk Orders API
  slug: ratehawk-orders-api
- baseURL: https://api.worldota.net/api/b2b/v3
  baseurl_source: declared
  description: The Prebook API from RateHawk — 1 operation(s) for prebook.
  name: RateHawk Prebook API
  slug: ratehawk-prebook-api
artifact_total: 20
collections:
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking API
  slug: open-ratehawk-booking-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking Cancellation API
  slug: open-ratehawk-cancellation-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking Hotel Content API
  slug: open-ratehawk-hotel-content-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking Hotel Search API
  slug: open-ratehawk-hotel-search-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking Orders API
  slug: open-ratehawk-orders-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3) Booking Prebook API
  slug: open-ratehawk-prebook-api
- collection_type: open
  name: RateHawk / ETG API (WorldOta APIv3)
  slug: open-ratehawk
common:
- group: agent
  href: https://artifacts.apis.io/ratehawk/agentic-access/ratehawk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ratehawk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ratehawk/security/ratehawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratehawk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ratehawk/authentication/ratehawk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ratehawk-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EmergingTravel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ratehawk-com
- group: company
  title: ''
  type: Website
  url: https://www.ratehawk.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.emergingtravel.com/
- group: commercial
  href: https://artifacts.apis.io/ratehawk/plans/ratehawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ratehawk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ratehawk/rate-limits/ratehawk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ratehawk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ratehawk/finops/ratehawk-finops.yml
  title: ''
  type: FinOps
  url: finops/ratehawk-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.ratehawk.com/feed/
created: '2026-06-25'
description: RateHawk is the B2B hotel and travel booking brand of Emerging Travel Group (ETG). Its Partner API (pAPI v3, served from api.worldota.net) gives OTAs, travel platforms, and agencies programmatic access to 2.5M+ properties with net rates, covering hotel search, prebook, the asynchronous order booking flow, static hotel content, and cancellation over a JSON REST interface secured with HTTP Basic auth.
finops:
- has_sources: true
  method: generated
  name: RateHawk Finops
  primary_unit: ''
  service_category: Travel and Booking
  slug: ratehawk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ratehawk.png
layout: provider
modified: '2026-06-25'
name: RateHawk
nav: Providers
network: true
overview: 'RateHawk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Booking API, Cancellation API, Hotel Content API, and 3 more. Tagged areas include Travel, Hotels, Booking, B2B, and Reservations.


  The RateHawk catalog on APIs.io includes 1 Spectral governance ruleset.


  RateHawk''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: RateHawk Plans Pricing
  plan_count: 3
  slug: ratehawk-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: RateHawk Rate Limits
  slug: ratehawk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: RateHawk API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: ratehawk-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ratehawk/ratehawk-2026-09-02T152918.png
security:
- kind: authentication
  name: RateHawk Authentication
  slug: ratehawk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RateHawk Domain Security
  slug: ratehawk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ratehawk
tags:
- Travel
- Hotels
- Booking
- B2B
- Reservations
website: https://www.ratehawk.com
---
