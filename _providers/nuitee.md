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
    pagination_ratio: paginated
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
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Nuitée (LiteAPI) Agentic Access
  operation_count: 20
  slug: nuitee-agentic-access
  summary_line: 20 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.liteapi.travel/v3.0
  baseurl_source: declared
  description: Prebook, book, retrieve, list, and cancel reservations.
  name: Nuitée (LiteAPI) Booking API
  slug: nuitee-booking-api
- baseURL: https://api.liteapi.travel/v3.0
  baseurl_source: declared
  description: Static hotel content, reviews, and reference data.
  name: Nuitée (LiteAPI) Hotel Data API
  slug: nuitee-hotel-data-api
- baseURL: https://api.liteapi.travel/v3.0
  baseurl_source: declared
  description: Loyalty program configuration, points, and vouchers.
  name: Nuitée (LiteAPI) Loyalty API
  slug: nuitee-loyalty-api
- baseURL: https://api.liteapi.travel/v3.0
  baseurl_source: declared
  description: Real-time room rates and availability search.
  name: Nuitée (LiteAPI) Rates API
  slug: nuitee-rates-api
artifact_total: 16
collections:
- collection_type: open
  name: LiteAPI (Nuitée) Hotel Booking API
  slug: open-nuitee-booking-api
- collection_type: open
  name: LiteAPI (Nuitée) Hotel Booking Hotel Data API
  slug: open-nuitee-hotel-data-api
- collection_type: open
  name: LiteAPI (Nuitée) Hotel Booking Loyalty API
  slug: open-nuitee-loyalty-api
- collection_type: open
  name: LiteAPI (Nuitée) Hotel Booking Rates API
  slug: open-nuitee-rates-api
- collection_type: open
  name: LiteAPI (Nuitée) Hotel Booking API
  slug: open-nuitee
common:
- group: company
  title: ''
  type: Blog
  url: https://www.liteapi.travel/blog/
- group: other
  href: https://artifacts.apis.io/nuitee/capabilities/nuitee-capability-edges.yml
  title: Nuitée (LiteAPI) Business Capability Map
  type: CapabilityMap
  url: capabilities/nuitee-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nuitee/agentic-access/nuitee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuitee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuitee/security/nuitee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuitee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nuitee/authentication/nuitee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuitee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liteapi-travel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nuitee
- group: company
  title: ''
  type: Website
  url: https://www.liteapi.travel
- group: docs
  title: ''
  type: Documentation
  url: https://docs.liteapi.travel
- group: commercial
  href: https://artifacts.apis.io/nuitee/plans/nuitee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuitee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuitee/rate-limits/nuitee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuitee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuitee/finops/nuitee-finops.yml
  title: ''
  type: FinOps
  url: finops/nuitee-finops.yml
created: '2026-06-25'
description: Nuitée is the travel technology company behind LiteAPI, a hotel-booking and distribution API platform. LiteAPI exposes a unified REST interface over 2M+ hotels for static content, real-time rates and availability, the prebook/book/cancel reservation flow, loyalty and vouchers, and booking webhooks, with a commission/markup revenue model and a free sandbox.
finops:
- has_sources: true
  method: generated
  name: Nuitée (LiteAPI) Finops
  primary_unit: ''
  service_category: Travel and Hospitality
  slug: nuitee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nuitee.png
layout: provider
modified: '2026-10-06'
name: Nuitée (LiteAPI)
nav: Providers
network: true
overview: 'Nuitée (LiteAPI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Booking API, Hotel Data API, Loyalty API, and 1 more. Tagged areas include Travel, Hotels, Booking, Distribution, and Hospitality.


  The Nuitée (LiteAPI) catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuitée (LiteAPI)''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Nuitée (LiteAPI) Plans Pricing
  plan_count: 3
  slug: nuitee-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Nuitée (LiteAPI) Rate Limits
  slug: nuitee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Nuitée (LiteAPI) API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: nuitee-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 27.4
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
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuitee/nuitee-2026-08-07T185721.png
security:
- kind: authentication
  name: Nuitée (LiteAPI) Authentication
  slug: nuitee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nuitée (LiteAPI) Domain Security
  slug: nuitee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuitee
tags:
- Travel
- Hotels
- Booking
- Distribution
- Hospitality
website: https://www.liteapi.travel
---
