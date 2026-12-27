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
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/atomicfinance/node-dlc/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/atomicfinance/node-dlc/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://atomic.finance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atomicfinance
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/atomicfinance/node-dlc
- group: build
  href: https://artifacts.apis.io/atomic-finance/packages/atomic-finance-packages.yml
  title: ''
  type: Packages
  url: packages/atomic-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/atomic-finance/packages/atomic-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/atomic-finance-packages.yml
- group: design
  href: https://artifacts.apis.io/atomic-finance/conformance/atomic-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atomic-finance-conformance.yml
- group: auth
  href: https://artifacts.apis.io/atomic-finance/security/atomic-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-finance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atomic-finance/llms/atomic-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomic-finance-llms.txt
created: '2026-07-17'
description: 'Atomic.Finance was a non-custodial, Bitcoin-native financial platform based in Toronto, Canada (founded 2018) that built options-trading and hedging products directly on Bitcoin using Discreet Log Contracts (DLCs) — with no custody, no wrapping, and no swapping. Rather than a hosted REST API, the company''s public developer surface is a body of open-source Bitcoin and DLC tooling published to GitHub (the atomicfinance organization, 34 repositories) and to npm under two first-party scopes: @atomicfinance/* (the Bitcoin Abstraction Layer SDK) and @node-dlc/* (a Node.js implementation of the DLC and Lightning wire protocols). The company is reported out of business, but the libraries remain published and implement DLC, BIP-340 Schnorr/adaptor signatures, and BOLT Lightning standards.'
image: https://avatars.githubusercontent.com/u/70004651?v=4
layout: provider
modified: '2026-07-18'
name: Atomic Finance
nav: Providers
network: true
overview: Atomic Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Bitcoin, Discreet Log Contracts, and DLC.
random_paper: 6
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 20.6
      score: 4.4
      weight: 0.15
    - against: base
      contribution: -0.81
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 0.0
  previous_composite: 4.9
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atomic Finance Domain Security
  slug: atomic-finance-domain-security
  summary_line: TLSv1.3
slug: atomic-finance
tags:
- Company
- Cryptocurrency
- Bitcoin
- Discreet Log Contracts
- DLC
- Non-custodial
- Options Trading
- Open Source
- Lightning Network
website: https://atomic.finance/
---
