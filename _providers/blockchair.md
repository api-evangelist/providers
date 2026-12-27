---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Blockchair Agentic Access
  operation_count: 16
  slug: blockchair-agentic-access
  summary_line: 16 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: Per-address balance and transaction dashboards.
  name: Blockchair Address Dashboards API
  slug: blockchair-address-dashboards-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: Parsed block dashboards.
  name: Blockchair Block Dashboards API
  slug: blockchair-block-dashboards-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: Signed transaction broadcasting.
  name: Blockchair Broadcast API
  slug: blockchair-broadcast-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: SQL-like database query interface.
  name: Blockchair Outputs Database API
  slug: blockchair-outputs-database-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: Raw node-level block and transaction data.
  name: Blockchair Raw Data API
  slug: blockchair-raw-data-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  conformant_ops: 1
  description: Network and chain statistics.
  name: Blockchair Stats API
  slug: blockchair-stats-api
- baseURL: https://api.blockchair.com
  baseurl_source: declared
  description: Parsed transaction dashboards.
  name: Blockchair Transaction Dashboards API
  slug: blockchair-transaction-dashboards-api
artifact_total: 22
collections:
- collection_type: open
  name: Blockchair Address Dashboards API
  slug: open-blockchair-address-dashboards-api
- collection_type: open
  name: Blockchair Address Dashboards Block Dashboards API
  slug: open-blockchair-block-dashboards-api
- collection_type: open
  name: Blockchair Address Dashboards Broadcast API
  slug: open-blockchair-broadcast-api
- collection_type: open
  name: Blockchair Address Dashboards Outputs Database API
  slug: open-blockchair-outputs-database-api
- collection_type: open
  name: Blockchair Address Dashboards Raw Data API
  slug: open-blockchair-raw-data-api
- collection_type: open
  name: Blockchair Address Dashboards Stats API
  slug: open-blockchair-stats-api
- collection_type: open
  name: Blockchair Address Dashboards Transaction Dashboards API
  slug: open-blockchair-transaction-dashboards-api
- collection_type: open
  name: Blockchair API
  slug: open-blockchair
common:
- group: agent
  href: https://artifacts.apis.io/blockchair/agentic-access/blockchair-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockchair-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blockchair/security/blockchair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockchair-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blockchair/authentication/blockchair-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockchair-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blockchair
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blockchair
- group: company
  title: ''
  type: Website
  url: https://blockchair.com
- group: docs
  title: ''
  type: Documentation
  url: https://blockchair.com/api/docs
- group: commercial
  href: https://artifacts.apis.io/blockchair/plans/blockchair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockchair-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blockchair/rate-limits/blockchair-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockchair-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blockchair/finops/blockchair-finops.yml
  title: ''
  type: FinOps
  url: finops/blockchair-finops.yml
created: '2026-06-21'
description: Blockchair is a multi-blockchain explorer and data API providing unified access to on-chain data across 40+ blockchains (Bitcoin, Ethereum, Litecoin, Dogecoin, Ripple, Stellar, Monero, Cardano, and more). The REST API at api.blockchair.com exposes per-chain dashboards (address, transaction, block), raw node data, network stats, a SQL-like database query interface over outputs and other tables, and transaction broadcasting, authenticated with a simple key query parameter.
finops:
- has_sources: true
  method: generated
  name: Blockchair Finops
  primary_unit: ''
  service_category: Blockchain and Web3
  slug: blockchair-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blockchair.png
layout: provider
modified: '2026-06-21'
name: Blockchair
nav: Providers
network: true
overview: 'Blockchair publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Address Dashboards API, Block Dashboards API, Broadcast API, and 4 more. Tagged areas include Blockchain, Cryptocurrency, Explorer, Bitcoin, and Ethereum.


  The Blockchair catalog on APIs.io includes 1 Spectral governance ruleset.


  Blockchair''s developer surface includes authentication, documentation, and 8 more developer resources.'
plans:
- name: Blockchair Plans Pricing
  plan_count: 6
  slug: blockchair-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Blockchair Rate Limits
  slug: blockchair-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Blockchair API Rules
  rule_count: 67
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 1
  slug: blockchair-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.7
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 27.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blockchair/blockchair-2026-10-11T183557.png
security:
- kind: authentication
  name: Blockchair Authentication
  slug: blockchair-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Blockchair Domain Security
  slug: blockchair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: blockchair
tags:
- Blockchain
- Cryptocurrency
- Explorer
- Bitcoin
- Ethereum
- On-Chain Data
website: https://blockchair.com
---
