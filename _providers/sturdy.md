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
- group: company
  title: ''
  type: Website
  url: https://sturdy.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sturdy.finance/
- group: agent
  href: https://artifacts.apis.io/sturdy/llms/sturdy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sturdy-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sturdyfinance.medium.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sturdyfi
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/tRVHp6Vx5N
- group: auth
  href: https://artifacts.apis.io/sturdy/security/sturdy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sturdy-domain-security.yml
created: '2026-07-17'
description: 'Sturdy is a decentralized liquid money market protocol for on-chain lending and borrowing. Sturdy V2 uses a two-tier architecture: a base layer of risk-isolated lending pairs, where each siloed market consists of a single lending asset and a single collateral asset, and an aggregation layer on top that lets lenders choose acceptable collateral types while avoiding liquidity fragmentation. The protocol is oracle-agnostic (using RedStone, API3, and eOracle feeds depending on the market), is governed by the $STRDY token and the Sturdy DAO, and has been audited by Zellic, ChainSecurity, Spearbit, Certik, Code4rena, and Quantstamp. Sturdy is an on-chain smart-contract protocol rather than a hosted REST API: its developer surface is the published smart contracts, oracle integrations, and the Sturdy Subnet, with no first-party web API, SDK, or OpenAPI. This profile was surfaced as a portfolio company of Pantera Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sturdy.png
layout: provider
modified: '2026-07-21'
name: Sturdy
nav: Providers
network: true
overview: 'Sturdy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Lending, and Money Market.


  Sturdy''s developer surface includes documentation, engineering blog, support, and 4 more developer resources.'
random_paper: 3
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
    artifact_dirs: 6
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
screenshot: https://apis.io/screenshots/sturdy/sturdy-2026-09-02T161042.png
security:
- kind: domain-security
  name: Sturdy Domain Security
  slug: sturdy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sturdy
tags:
- Company
- Cryptocurrency
- DeFi
- Lending
- Money Market
- Web3
- Smart Contracts
- Blockchain
website: https://sturdy.finance/
---
