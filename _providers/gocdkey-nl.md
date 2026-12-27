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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides read‑only JSON endpoints for game price data in EUR.
  name: Game price API
  slug: game-price-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gocdkey-nl/llms/gocdkey-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gocdkey-nl-llms.txt
- group: other
  href: https://artifacts.apis.io/gocdkey-nl/hosts/gocdkey-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gocdkey-nl-hosts.yml
- group: other
  href: https://artifacts.apis.io/gocdkey-nl/vendors/gocdkey-nl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gocdkey-nl-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gocdkey.nl/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://gocdkey.nl/releases/januari-2027
- group: company
  title: ''
  type: Blog
  url: https://gocdkey.nl/blog
- group: auth
  href: https://artifacts.apis.io/gocdkey-nl/security/gocdkey-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocdkey-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gocdkey.nl/
- group: docs
  title: ''
  type: Documentation
  url: https://gocdkey.nl/data
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://gocdkey.nl/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gocdkey.nl is a Dutch online platform that aggregates and compares video game key prices across multiple retailers. It helps users find the cheapest Steam, Origin, or other platform keys by displaying up-to-date offers from dozens of stores, showing price history, discounts, and availability. The site also offers a rewards program, deals, and free game listings, aiming to simplify game purchasing and ensure gamers get the best value.
image: https://gocdkey.nl/og-image.png?v=2
layout: provider
modified: '2026-12-02'
name: Gocdkey.nl
nav: Providers
network: true
overview: 'Gocdkey.nl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Price Comparison, Dutch, and E-Commerce.


  Gocdkey.nl''s developer surface includes changelog, engineering blog, documentation, and 6 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gocdkey-nl/gocdkey-nl-2026-12-08T212644.png
security:
- kind: domain-security
  name: Gocdkey.nl Domain Security
  slug: gocdkey-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gocdkey-nl
tags:
- Company
- Gaming
- Price Comparison
- Dutch
- E-Commerce
website: https://gocdkey.nl/
---
