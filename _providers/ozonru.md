---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RPC-over-HTTP JSON API for OZON marketplace sellers to manage products, prices, stock, warehouses, orders (FBO/FBS), returns, analytics, and finances. POST-only endpoints under a per-operation version
  name: OZON Seller API
  slug: ozon-seller-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: http://ozon.ru
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ozon.ru/api/seller/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ozon.ru/api/seller/
- group: operate
  href: https://artifacts.apis.io/ozonru/lifecycle/ozonru-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ozonru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ozonru/lifecycle/ozonru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ozonru-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/ozonru/security/ozonru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ozonru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ozonru/security/ozonru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ozonru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ozonru/security/ozonru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ozonru-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ozonru/well-known/ozonru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ozonru-security.txt
- group: agent
  href: https://artifacts.apis.io/ozonru/well-known/ozonru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ozonru-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ozonru/llms/ozonru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ozonru-llms.txt
created: '2026-07-17'
description: OZON is one of Russia's largest e-commerce marketplaces, offering retail across electronics, apparel, groceries, and more, plus its own logistics and fulfillment network (FBO/FBS). For developers, OZON exposes the OZON Seller API, a POST-based RPC-over-HTTP JSON API at https://api-seller.ozon.ru that lets marketplace sellers manage products, prices, stock, warehouses, orders, returns, analytics, and finances programmatically. Authentication uses two headers, a numeric Client-Id and a secret Api-Key issued in the seller cabinet. OZON was surfaced as a portfolio company of Index Ventures and enriched by the API Evangelist pipeline from live probes of its API host and public developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ozonru.png
layout: provider
modified: '2026-07-20'
name: OZON.ru
nav: Providers
network: true
overview: 'OZON.ru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Marketplace, and Seller API.


  OZON.ru''s developer surface includes documentation and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 14.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 15.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ozonru/ozonru-2026-10-11T192112.png
security:
- kind: authentication
  name: OZON.ru Authentication
  slug: ozonru-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OZON.ru Domain Security
  slug: ozonru-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OZON.ru Vulnerability Disclosure
  slug: ozonru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ozonru
tags:
- Company
- Retail
- E-Commerce
- Marketplace
- Seller API
- Russia
- Logistics
website: http://ozon.ru
---
