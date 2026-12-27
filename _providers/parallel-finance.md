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
- description: Substrate/Polkadot JSON-RPC interface to the Parallel Finance parachain, accessed over WebSocket with the polkadot.js API and Parallel's @parallel-finance/api SDK. Exposes chain state, extrinsics (len
  name: Parallel Finance JSON-RPC (polkadot.js)
  slug: parallel-finance-json-rpc-polkadotjs
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/parallel-finance/parallel-js/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/parallel-finance/parallel-js/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/parallel-finance/security/parallel-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallel-finance-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parallel-finance
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/parallel-finance/parallel
- group: build
  href: https://artifacts.apis.io/parallel-finance/packages/parallel-finance-packages.yml
  title: ''
  type: Packages
  url: packages/parallel-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/parallel-finance/packages/parallel-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/parallel-finance-packages.yml
- group: agent
  href: https://artifacts.apis.io/parallel-finance/well-known/parallel-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parallel-finance-well-known.yml
- group: agent
  href: https://artifacts.apis.io/parallel-finance/llms/parallel-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallel-finance-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/ParallelFi
- group: commercial
  href: https://artifacts.apis.io/parallel-finance/terms/parallel-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/parallel-finance-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/parallel-finance/data-license/parallel-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/parallel-finance-data-license.yml
created: '2026-07-17'
description: Parallel Finance is a decentralized money-market protocol built on the Polkadot ecosystem, offering lending, staking, and borrowing where depositors can lend and stake simultaneously to earn combined yield and borrowers can post collateral to borrow. It runs as a Substrate/Polkadot parachain (Parallel mainnet and the Heiko canary network on Kusama). Rather than a REST API, developers integrate through a JSON-RPC node over WebSocket (wss://rpc.parallel.fi) using polkadot.js, aided by Parallel's first-party @parallel-finance TypeScript SDK packages on npm that supply the chain types, RPC definitions, and connection options. Source, chain specs, and the auction toolkit are published under the parallel-finance GitHub organization.
image: https://avatars.githubusercontent.com/u/79623569?v=4
layout: provider
modified: '2026-07-20'
name: Parallel Finance
nav: Providers
network: true
overview: Parallel Finance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Blockchain, Polkadot, and Lending.
random_paper: 14
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    - against: base
      contribution: -1.06
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/parallel-finance/parallel-finance-2026-08-07T191423.png
security:
- kind: domain-security
  name: Parallel Finance Domain Security
  slug: parallel-finance-domain-security
  summary_line: DNSSEC · DMARC
slug: parallel-finance
tags:
- Company
- DeFi
- Blockchain
- Polkadot
- Lending
- Staking
- Money Market
- Substrate
- Web3
- Cryptocurrency
---
