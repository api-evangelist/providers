---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: The Coupang Open API is a RESTful seller (vendor) API for managing the full marketplace lifecycle including product catalog creation, order processing, return and cancellation handling, settlement que
  name: Coupang Open API
  slug: coupang-open-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/coupang/plans/coupang-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coupang-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coupang/rate-limits/coupang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupang-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coupang/finops/coupang-finops.yml
  title: ''
  type: FinOps
  url: finops/coupang-finops.yml
- group: auth
  href: https://artifacts.apis.io/coupang/security/coupang-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coupang-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coupang/security/coupang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupang-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coupang
- group: company
  title: ''
  type: Website
  url: https://www.coupang.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.coupangcorp.com/
- group: start
  title: ''
  type: SellerPortal
  url: https://wing.coupang.com/
- group: company
  title: ''
  type: About
  url: https://www.aboutcoupang.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coupang.com/np/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coupang.com/np/policies/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coupang
created: '2024-01-01'
description: Coupang is a South Korean e-commerce company offering rapid delivery of a wide range of products including groceries, electronics, fashion, and household goods through its mobile app and website. Coupang exposes an Open API platform for marketplace sellers (vendors) to integrate product catalog, order, return, cancellation, settlement, and inquiry workflows.
finops:
- has_sources: false
  method: generated
  name: Coupang Finops
  primary_unit: request
  service_category: API
  slug: coupang-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coupang.png
layout: provider
modified: '2026-04-28'
name: Coupang
nav: Providers
network: true
overview: Coupang is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cancellation, E-Commerce, South Korea, Marketplace, and OpenAPI.
plans:
- name: Coupang Plans Pricing
  plan_count: 3
  slug: coupang-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Coupang Rate Limits
  slug: coupang-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 20.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.0
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coupang/coupang-2026-06-20T175107.png
security:
- kind: domain-security
  name: Coupang Domain Security
  slug: coupang-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coupang Vulnerability Disclosure
  slug: coupang-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coupang
tags:
- Cancellation
- E-Commerce
- South Korea
- Marketplace
- OpenAPI
- Order
- Product
- Returns
- Sellers
- Settlement
- Vendors
website: https://www.coupang.com
---
