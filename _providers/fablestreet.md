---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: false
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Fablestreet's Shopify integration
  name: Fablestreet API
  slug: fablestreet-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fablestreet/vendors/fablestreet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fablestreet-vendors.yml
- group: agent
  href: https://artifacts.apis.io/fablestreet/llms/fablestreet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fablestreet-llms.txt
- group: agent
  href: https://artifacts.apis.io/fablestreet/well-known/fablestreet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fablestreet-well-known.yml
- group: other
  href: https://artifacts.apis.io/fablestreet/hosts/fablestreet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fablestreet-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fablestreet/security/fablestreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fablestreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fablestreet.com/
created: '2026-12-01'
description: Fablestreet is a fashion e‑commerce company based in Gurugram, India, offering premium western wear for women. The business operates an online storefront with a wide range of clothing collections, including tops, dresses, trousers, and accessories. It provides customers with detailed product pages, size guides, and a secure checkout experience, along with support channels such as email and phone. While primarily a retail brand, it does not expose public APIs for developers, and its online presence is focused on shopping and brand promotion.
image: https://www.fablestreet.com/logo.svg
layout: provider
modified: '2026-12-01'
name: Fablestreet
nav: Providers
network: true
overview: Fablestreet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, E-Commerce, Retail, and Women's Clothing.
random_paper: 9
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.22
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 4.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fablestreet Domain Security
  slug: fablestreet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fablestreet
tags:
- Company
- Fashion
- E-Commerce
- Retail
- Women's Clothing
website: https://fablestreet.com/
---
