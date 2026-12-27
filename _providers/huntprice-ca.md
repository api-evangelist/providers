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
- description: Grocery prices, product search, and multi-store basket comparison across major Canadian supermarket chains.
  name: HuntPrice API
  slug: huntprice-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/huntprice-ca/conformance/huntprice-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/huntprice-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/huntprice-ca/llms/huntprice-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/huntprice-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/huntprice-ca/hosts/huntprice-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huntprice-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/huntprice-ca/vendors/huntprice-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huntprice-ca-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huntprice.ca/privacy
- group: auth
  href: https://artifacts.apis.io/huntprice-ca/security/huntprice-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huntprice-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huntprice.ca/
created: '2026-11-11'
description: HuntPrice is a Canadian grocery price comparison platform that aggregates pricing data from major supermarkets across 14 Canadian cities, including Walmart, Loblaws, No Frills, Metro, Food Basics, Sobeys, Save-On-Foods, Super C, and Costco. Users can build a shopping list and instantly see the cheapest store for each item, track weekly cheapest store rankings, and view inflation trends. The service offers a free tier with no cost and provides an OpenAPI 3.1 specification for developers to integrate price data into applications.
image: https://huntprice.ca/static/logo.webp
layout: provider
modified: '2026-11-11'
name: HuntPrice
nav: Providers
network: true
overview: HuntPrice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Price Comparison, Canada, and OpenAPI.
random_paper: 19
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 9.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huntprice-ca/huntprice-ca-2026-12-08T215502.png
security:
- kind: domain-security
  name: HuntPrice Domain Security
  slug: huntprice-ca-domain-security
  summary_line: TLSv1.3
slug: huntprice-ca
tags:
- Company
- Grocery
- Price Comparison
- Canada
- OpenAPI
website: https://huntprice.ca/
---
