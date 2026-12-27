---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/givemetap/security/givemetap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/givemetap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.givemetap.com/
- group: agent
  href: https://artifacts.apis.io/givemetap/well-known/givemetap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/givemetap-well-known.yml
coverage:
  checked: '2026-08-04'
  detail: consumer physical-products e-commerce brand (Shopify storefront); no developer API surface
  migrated: true
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: GiveMeTap is a UK-based social-enterprise consumer brand that designs and sells reusable, BPA-free stainless-steel and insulated water bottles (500ml and 700ml, plus custom co-branded bottles for businesses). For every bottle sold, GiveMeTap funds five years of clean drinking water for a person in Ghana, giving 20% of its revenue to water projects in Africa; the company reports 116,391 people reached with clean water for life. It operates a direct-to-consumer e-commerce storefront on the Shopify platform. GiveMeTap is a physical-products company with no first-party developer API, developer portal, or public API documentation; it was surfaced as a Y Combinator portfolio lead and added to the API Evangelist network as a stub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/givemetap.png
layout: provider
modified: '2026-07-19'
name: Givemetap
nav: Providers
network: true
overview: Givemetap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Products, E-Commerce, Sustainability, and Social Enterprise.
random_paper: 2
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.28
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/givemetap/givemetap-2026-08-07T165725.png
security:
- kind: domain-security
  name: Givemetap Domain Security
  slug: givemetap-domain-security
  summary_line: TLSv1.3 · HSTS
slug: givemetap
tags:
- Company
- Consumer Products
- E-Commerce
- Sustainability
- Social Enterprise
- Water
- Retail
website: https://www.givemetap.com/
---
