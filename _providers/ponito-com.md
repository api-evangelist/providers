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
    agentic_commerce: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for product data and price comparison as described on the developer page.
  name: Ponito Product Intelligence API
  slug: ponito-product-intelligence-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ponito.com/de-ch/rechtliches/datenschutz
- group: other
  href: https://artifacts.apis.io/ponito-com/hosts/ponito-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ponito-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ponito-com/vendors/ponito-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ponito-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ponito.com/de-ch/categories/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ponito-dev
- group: auth
  href: https://artifacts.apis.io/ponito-com/security/ponito-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ponito-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ponito.com/
coverage:
  checked: '2026-11-21'
  detail: Developer page lists API but provides no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.ponito.com/de-ch
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Ponito is a Swiss-based price comparison platform that aggregates product listings, price histories, and independent reviews across a wide range of categories including electronics, home appliances, fashion, and baby products. It helps consumers find the best deals by comparing shops, tracking price changes, and providing detailed product information. The service operates primarily in the Swiss market, offering multilingual support and a comprehensive catalog of items for online shoppers.
image: https://www.ponito.com/logo.png
layout: provider
modified: '2026-11-21'
name: Ponito
nav: Providers
network: true
overview: Ponito is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Price Comparison, E-Commerce, Consumer Tools, Swiss Market, and Product Reviews.
random_paper: 29
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 15.1
      score: 5.1
      weight: 0.15
    base: 8.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ponito Domain Security
  slug: ponito-com-domain-security
  summary_line: DMARC
slug: ponito-com
tags:
- Price Comparison
- E-Commerce
- Consumer Tools
- Swiss Market
- Product Reviews
website: https://ponito.com/
---
