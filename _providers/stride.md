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
- group: auth
  href: https://artifacts.apis.io/stride/security/stride-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stride-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stride.zone
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stride.zone
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stride.zone/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stride.zone/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stride-Labs
- group: company
  title: ''
  type: Blog
  url: https://stride.zone/blog
- group: operate
  title: ''
  type: Support
  url: https://support.stride.zone
- group: build
  href: https://artifacts.apis.io/stride/packages/stride-packages.yml
  title: ''
  type: Packages
  url: packages/stride-packages.yml
- group: build
  href: https://artifacts.apis.io/stride/packages/stride-packages.yml
  title: ''
  type: SDKs
  url: packages/stride-packages.yml
- group: agent
  href: https://artifacts.apis.io/stride/llms/stride-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stride-llms.txt
- group: agent
  href: https://artifacts.apis.io/stride/well-known/stride-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stride-well-known.yml
created: '2026-07-17'
description: Stride is a multichain liquid staking protocol built as a Cosmos SDK appchain (chain-id stride-1) and secured by Cosmos Hub interchain security. Users stake proof-of-stake assets such as ATOM, TIA, DYDX, OSMO, DYM, SAGA, and LUNA and receive liquid staking receipt tokens (stATOM, stTIA, and others) that keep accruing staking rewards while remaining usable across DeFi for trading, lending, collateral, and liquidity provision. Stride is IBC-connected and uses a Hyperlane bridge for cross-chain reach. Its machine-readable surface is the Cosmos SDK gRPC and REST (LCD) query interface plus IBC, wrapped by the official stridejs TypeScript SDK; Stride does not publish a REST OpenAPI. Backed by Multicoin Capital.
image: https://stride.zone/favicon.png
layout: provider
modified: '2026-07-21'
name: Stride
nav: Providers
network: true
overview: 'Stride is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Liquid Staking, Cosmos, and Blockchain.


  Stride''s developer surface includes documentation, getting-started guide, engineering blog, support, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stride/stride-2026-09-02T161009.png
security:
- kind: domain-security
  name: Stride Domain Security
  slug: stride-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stride
tags:
- Company
- Web3
- Liquid Staking
- Cosmos
- Blockchain
- Staking
- DeFi
- IBC
- SDK
- Cryptocurrency
website: https://stride.zone
---
