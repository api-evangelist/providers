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
- description: Provides statistical data and APIs for interest rates, exchange rates, and financial market statistics.
  name: Riksbank API
  slug: riksbank-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/riksbank/hosts/riksbank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riksbank-hosts.yml
- group: other
  href: https://artifacts.apis.io/riksbank/vendors/riksbank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riksbank-vendors.yml
- group: build
  href: https://artifacts.apis.io/riksbank/packages/riksbank-packages.yml
  title: ''
  type: SDKs
  url: packages/riksbank-packages.yml
- group: build
  href: https://artifacts.apis.io/riksbank/packages/riksbank-packages.yml
  title: ''
  type: Packages
  url: packages/riksbank-packages.yml
- group: auth
  href: https://artifacts.apis.io/riksbank/security/riksbank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riksbank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.riksbank.se/
- group: docs
  title: ''
  type: Documentation
  url: https://www.riksbank.se/sv/statistik/
coverage:
  checked: '2026-10-15'
  detail: The API reference page returns 404 for OpenAPI JSON and no machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://www.riksbank.se/sv/statistik/hamta-rantor-och-valutakurser-via-api/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: Riksbank, Sveriges Riksbank, is Sweden's central bank responsible for monetary policy, financial stability, and issuing currency. It provides statistical data and APIs for interest rates, exchange rates, and financial market statistics, supporting developers and researchers with programmatic access to economic indicators.
image: https://www.riksbank.se/cdn-cgi/image/format=auto,width=1200,height=630,quality=85,fit=cover/contentassets/147e6b2ace2145218db03f2c9c11128d/riksbankshuset-open-graph.jpg
layout: provider
modified: '2026-10-15'
name: Riksbank
nav: Providers
network: true
overview: 'Riksbank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Central Bank, Sweden, and Economics.


  Riksbank''s developer surface includes documentation and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 8.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riksbank Domain Security
  slug: riksbank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: riksbank
tags:
- Company
- Finance
- Central Bank
- Sweden
- Economics
website: https://www.riksbank.se/
---
