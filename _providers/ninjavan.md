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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Ninja Van Agentic Access
  operation_count: 12
  slug: ninjavan-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.ninjavan.co/{countryCode}
  baseurl_source: declared
  description: OAuth2 client-credentials token issuance.
  name: Ninja Van OAuth API
  slug: ninjavan-oauth-api-api
- baseURL: https://api.ninjavan.co/{countryCode}
  baseurl_source: declared
  description: Create and cancel delivery orders and generate waybills.
  name: Ninja Van Order API
  slug: ninjavan-order-api-api
- baseURL: https://api.ninjavan.co/{countryCode}
  baseurl_source: declared
  conformant_ops: 1
  description: Ninja Point pick-up / drop-off locations and shipper drop-off.
  name: Ninja Van PUDO API
  slug: ninjavan-pudo-api-api
- baseURL: https://api.ninjavan.co/{countryCode}
  baseurl_source: declared
  description: Estimate shipping price.
  name: Ninja Van Tariff API
  slug: ninjavan-tariff-api-api
- baseURL: https://api.ninjavan.co/{countryCode}
  baseurl_source: declared
  description: Pull tracking events for parcels.
  name: Ninja Van Tracking API
  slug: ninjavan-tracking-api-api
artifact_total: 18
collections:
- collection_type: open
  name: Ninja Van API (ninjaAPI) OAuth API API
  slug: open-ninjavan-oauth-api-api
- collection_type: open
  name: Ninja Van API (ninjaAPI) OAuth API Order API API
  slug: open-ninjavan-order-api-api
- collection_type: open
  name: Ninja Van API (ninjaAPI) OAuth API PUDO API API
  slug: open-ninjavan-pudo-api-api
- collection_type: open
  name: Ninja Van API (ninjaAPI) OAuth API Tariff API API
  slug: open-ninjavan-tariff-api-api
- collection_type: open
  name: Ninja Van API (ninjaAPI) OAuth API Tracking API API
  slug: open-ninjavan-tracking-api-api
- collection_type: open
  name: Ninja Van API (ninjaAPI)
  slug: open-ninjavan
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.ninjavan.co:443/en-my/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.ninjavan.co/en-my/feed/
- group: other
  href: https://artifacts.apis.io/ninjavan/capabilities/ninjavan-capability-edges.yml
  title: Ninja Van Business Capability Map
  type: CapabilityMap
  url: capabilities/ninjavan-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ninjavan/agentic-access/ninjavan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ninjavan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ninjavan/security/ninjavan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ninjavan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ninjavan/authentication/ninjavan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ninjavan-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ninja-van
- group: company
  title: ''
  type: Website
  url: https://www.ninjavan.co/en-sg
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.ninjavan.co/
- group: commercial
  href: https://artifacts.apis.io/ninjavan/plans/ninjavan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ninjavan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ninjavan/rate-limits/ninjavan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ninjavan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ninjavan/finops/ninjavan-finops.yml
  title: ''
  type: FinOps
  url: finops/ninjavan-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.ninjavan.co/en-sg/
created: '2026-07-12'
description: Ninja Van is a Southeast Asian last-mile logistics and parcel-delivery company operating across Singapore, Malaysia, Indonesia, Philippines, Vietnam, and Thailand. Its ninjaAPI lets merchants and e-commerce platforms integrate shipping programmatically - create and cancel delivery orders, generate waybills (AWB), estimate tariffs, look up Ninja Point (PUDO) drop-off locations, receive parcel status updates via webhooks, and pull tracking events. The API is country-scoped (the country code is part of the path, e.g. https://api.ninjavan.co/SG/...) and authenticated with OAuth2 client credentials; access is granted per merchant after an onboarding and integration audit.
finops:
- has_sources: true
  method: generated
  name: Ninja Van Finops
  primary_unit: ''
  service_category: Logistics and Shipping
  slug: ninjavan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ninjavan.png
layout: provider
modified: '2026-10-06'
name: Ninja Van
nav: Providers
network: true
overview: 'Ninja Van publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including OAuth API, Order API, PUDO API, and 2 more. Tagged areas include Logistics, Last Mile Delivery, Shipping, Southeast Asia, and Parcel.


  The Ninja Van catalog on APIs.io includes 1 Spectral governance ruleset.


  Ninja Van''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: Ninja Van Plans Pricing
  plan_count: 3
  slug: ninjavan-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 4
  name: Ninja Van Rate Limits
  slug: ninjavan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Ninja Van API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: ninjavan-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.6
    developer_ergonomics: 31.4
    discoverability: 68.3
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ninjavan/ninjavan-2026-08-07T185328.png
security:
- kind: authentication
  name: Ninja Van Authentication
  slug: ninjavan-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Ninja Van Domain Security
  slug: ninjavan-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ninjavan
tags:
- Logistics
- Last Mile Delivery
- Shipping
- Southeast Asia
- Parcel
- Tracking
- Fulfillment
- E-commerce Logistics
- Waybill
- Software-as-a-Service
website: https://www.ninjavan.co/en-sg
---
