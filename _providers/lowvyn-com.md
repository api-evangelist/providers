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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lowvyn-com/plans/lowvyn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lowvyn-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lowvyn-com/llms/lowvyn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lowvyn-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lowvyn-com/hosts/lowvyn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lowvyn-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lowvyn.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lowvyn.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://lowvyn.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://lowvyn.com/docs/api
- group: auth
  href: https://artifacts.apis.io/lowvyn-com/security/lowvyn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lowvyn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lowvyn.com/
- group: company
  title: ''
  type: Blog
  url: https://lowvyn.com/blog
created: '2026-11-17'
description: Lowvyn provides a price‑tracking service for Canadian shoppers, aggregating deals from major retailers such as Amazon.ca, Walmart.ca, BestBuy.ca, Canadian Tire and more. Users can paste product links to instantly see price history, compare across stores, and receive price‑protection alerts. The platform offers a free browser extension for automatic price checks, a community forum for deal discussions, and a blog covering shopping tips. Lowvyn aims to help consumers make informed purchasing decisions and save money across over 100,000 products.
image: https://lowvyn.com/og-default.png
layout: provider
modified: '2026-11-17'
name: Lowvyn
nav: Providers
network: true
overview: 'Lowvyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Price Tracking, E-Commerce, Canada, and Deals.


  Lowvyn''s developer surface includes documentation, API reference, engineering blog, and 7 more developer resources.'
plans:
- name: Lowvyn Plans Pricing
  plan_count: 5
  slug: lowvyn-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lowvyn-com/lowvyn-com-2026-12-08T225424.png
security:
- kind: domain-security
  name: Lowvyn Domain Security
  slug: lowvyn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lowvyn-com
tags:
- Company
- Price Tracking
- E-Commerce
- Canada
- Deals
website: https://lowvyn.com/
---
