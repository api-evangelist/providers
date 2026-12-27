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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable MCP endpoint providing tool list and other metadata.
  name: YallaDeals MCP
  slug: yalladeals-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yalladeals-io/llms/yalladeals-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yalladeals-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/yalladeals-io/well-known/yalladeals-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yalladeals-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/yalladeals-io/hosts/yalladeals-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yalladeals-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/yalladeals-io/vendors/yalladeals-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yalladeals-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://yalladeals.io/login
- group: auth
  href: https://artifacts.apis.io/yalladeals-io/security/yalladeals-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yalladeals-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yalladeals.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yalladeals.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yalladeals.io/terms
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts and documentation pages.
  evidence:
  - status: 200
    url: https://yalladeals.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YallaDeals is a UAE‑based price‑comparison platform that aggregates product listings from major online retailers such as Amazon.ae and Noon. It provides shoppers with up‑to‑date price information, discounts, and deals across categories like electronics, fashion, beauty, and home goods. The site earns commissions through affiliate links while ensuring customers see the same price at checkout. YallaDeals aims to help users find the best deals quickly and conveniently.
image: https://yalladeals.io/og-default.png
layout: provider
modified: '2026-11-28'
name: YallaDeals
nav: Providers
network: true
overview: YallaDeals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Price Comparison, United Arab Emirates, and Affiliates.
random_paper: 33
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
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
security:
- kind: domain-security
  name: YallaDeals Domain Security
  slug: yalladeals-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yalladeals-io
tags:
- Company
- E-Commerce
- Price Comparison
- United Arab Emirates
- Affiliates
- Retail
website: https://yalladeals.io/
---
