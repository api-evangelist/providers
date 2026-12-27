---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vesper Finance Agentic Access
  operation_count: 6
  slug: vesper-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Smart contract interface reference for Vesper pools, strategies, PoolAccountant, PoolRewards, and related on-chain components enabling direct DeFi integration via Web3.
  name: Vesper Contracts API Reference
  slug: vesper-contracts-api-reference
- description: GraphQL subgraph for querying Vesper Finance on-chain events, pool history, strategy performance, and token metrics via The Graph protocol.
  name: Vesper Subgraph API
  slug: vesper-subgraph-api
- baseURL: https://api.vesper.finance
  baseurl_source: declared
  conformant_ops: 0
  description: Vesper Grow Pool data and metadata
  name: Vesper Finance Pools API
  slug: vesper-pools-api
- baseURL: https://api.vesper.finance
  baseurl_source: declared
  conformant_ops: 1
  description: APY, APR, and lending rate data
  name: Vesper Finance Rates API
  slug: vesper-rates-api
- baseURL: https://api.vesper.finance
  baseurl_source: declared
  conformant_ops: 1
  description: Total value locked metrics
  name: Vesper Finance TVL API
  slug: vesper-tvl-api
- baseURL: https://api.vesper.finance
  baseurl_source: declared
  conformant_ops: 1
  description: VSP token statistics and staking data
  name: Vesper Finance VSP API
  slug: vesper-vsp-api
artifact_total: 26
collections:
- collection_type: open
  name: Vesper Finance Pools API
  slug: open-vesper-pools-api
- collection_type: open
  name: Vesper Finance Pools Rates API
  slug: open-vesper-rates-api
- collection_type: open
  name: Vesper Finance Pools TVL API
  slug: open-vesper-tvl-api
- collection_type: open
  name: Vesper Finance Pools VSP API
  slug: open-vesper-vsp-api
common:
- group: commercial
  href: https://artifacts.apis.io/vesper/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/vesper/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vesper/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vesperfi/vesper-contracts/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/vesperfi/vesper-contracts/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/vesper/agentic-access/vesper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vesper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vesper/security/vesper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vesper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vesper.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vesper.finance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vesperfi
- group: build
  title: ''
  type: JavaScriptLibrary
  url: https://github.com/vesperfi/lib-js
- group: company
  title: ''
  type: Blog
  url: https://medium.com/vesperfinance
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/vesperfinance
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VesperFi
- group: design
  title: ''
  type: PoolMetadata
  url: https://github.com/vesperfi/metadata
created: '2026-06-14'
description: Vesper Finance is a DeFi yield aggregator that enables users to deposit assets into managed pools where yield strategies automatically optimize returns across decentralized finance protocols. The platform provides REST APIs for querying pool performance metrics, APY data, strategy information, VSP token statistics, and historical value-locked data across Ethereum, Polygon, Avalanche, and Optimism.
examples:
- key_count: 1
  name: Getloanrates Response
  slug: getLoanRates-response
- key_count: 7
  name: Getvspstats Response
  slug: getVspStats-response
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: The Vesper Finance subgraph is deployed on The Graph protocol and provides a GraphQL API for querying on-chain pool data, revenue metrics, and token statistics for Vesper pools on Ethereum Mainnet.
  name: Vesper Finance GraphQL Subgraph
  slug: vesper-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vesper.png
json_schemas:
- name: DataPoint
  property_count: 6
  slug: DataPoint
- name: LoanRatesResponse
  property_count: 1
  slug: LoanRatesResponse
- name: Pool
  property_count: 13
  slug: Pool
- name: PoolDashboard
  property_count: 8
  slug: PoolDashboard
- name: ValueLocked
  property_count: 3
  slug: ValueLocked
- name: VspStats
  property_count: 7
  slug: VspStats
jsonld:
- class_count: 19
  name: context Context
  property_count: 31
  slug: context
layout: provider
modified: '2026-06-14'
name: Vesper Finance
nav: Providers
network: true
overview: 'Vesper Finance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Pools API, Rates API, TVL API, and 3 more. Tagged areas include DeFi, Yield Aggregator, Liquidity Pools, APY, and Staking.


  The Vesper Finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vesper Finance''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 21
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vesper Finance — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vesper-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: -2.76
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 27.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.57
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 60.1
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/vesper/vesper-2026-06-20T201000.png
security:
- kind: domain-security
  name: Vesper Finance Domain Security
  slug: vesper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vesper
tags:
- DeFi
- Yield Aggregator
- Liquidity Pools
- APY
- Staking
- VSP Token
- Ethereum
- Polygon
- Avalanche
- Optimism
website: https://vesper.finance/
---
