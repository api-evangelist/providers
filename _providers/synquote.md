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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/synquote/security/synquote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synquote-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synquote.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.synquote.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.synquote.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synquote
created: '2026-07-17'
description: Synquote is a decentralized crypto options trading platform that lets traders obtain options quotes directly from market makers using a request-for-quote (RFQ) model. Founded in 2021 by former Google engineer Ahmed Attia and based in San Francisco, the platform offers European-style options across ETH, BTC, AVAX, LINK and MATIC with liquidity spanning 500+ instruments. It pairs a centralized-exchange-like experience (social/Google logins, two-click trading, zero-gas trading, maker rebates and low taker fees) with DeFi self-custody, and supports undercollateralized margin trading for liquidity providers to improve capital efficiency. Backed by Initialized Capital and Polygon, Synquote raised $2.8M and launched publicly in June 2023 after a beta exceeding $25M in notional volume. Added to the API Evangelist network as a crypto/DeFi portfolio profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synquote.png
layout: provider
modified: '2026-07-21'
name: Synquote
nav: Providers
network: true
overview: 'Synquote is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Options, and Trading.


  Synquote''s developer surface includes signup flow, engineering blog, and 3 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.04
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synquote/synquote-2026-09-02T161507.png
security:
- kind: domain-security
  name: Synquote Domain Security
  slug: synquote-domain-security
  summary_line: TLSv1.3 · HSTS
slug: synquote
tags:
- Company
- Cryptocurrency
- DeFi
- Options
- Trading
- Derivatives
- Web3
website: https://synquote.com/
---
