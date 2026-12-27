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
  url: https://mangata.finance
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mangata.finance/
- group: company
  title: ''
  type: Blog
  url: https://blog.mangata.finance/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gasp-xyz
- group: build
  href: https://artifacts.apis.io/mangata-finance/packages/mangata-finance-packages.yml
  title: ''
  type: Packages
  url: packages/mangata-finance-packages.yml
- group: build
  href: https://artifacts.apis.io/mangata-finance/packages/mangata-finance-packages.yml
  title: ''
  type: SDKs
  url: packages/mangata-finance-packages.yml
- group: agent
  href: https://artifacts.apis.io/mangata-finance/llms/mangata-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mangata-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/mangata-finance/security/mangata-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mangata-finance-domain-security.yml
created: '2026-07-17'
description: Mangata Finance (Mangata X, since rebranded GASP) is a decentralized exchange built as a Substrate parachain in the Polkadot and Kusama ecosystem. It is designed for algorithmic traders and DeFi frontends, offering gas-free swaps, an omnichain ZK-rollup architecture, and a Proof-of-Liquidity consensus model where liquidity providers help secure the network. There is no REST or OpenAPI surface; developers integrate through a TypeScript SDK (@mangata-finance/sdk) that communicates with the Mangata Substrate node over Polkadot.js JSON-RPC/WebSocket, with published type-definition packages and open-source node, bridge, and dev-kit repositories under the gasp-xyz GitHub organization.
image: https://blog.mangata.finance/assets/posts/themis-cover.png
layout: provider
modified: '2026-07-20'
name: Mangata Finance
nav: Providers
network: true
overview: 'Mangata Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, DeFi, Decentralized Exchange, Blockchain, and Polkadot.


  Mangata Finance''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.9
      facet: regulatory
      mean: 20.6
      score: 1.3
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.99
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
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mangata-finance/mangata-finance-2026-07-25T230038.png
security:
- kind: domain-security
  name: Mangata Finance Domain Security
  slug: mangata-finance-domain-security
  summary_line: DMARC
slug: mangata-finance
tags:
- Company
- DeFi
- Decentralized Exchange
- Blockchain
- Polkadot
- Substrate
- Trading
- SDK
website: https://mangata.finance
---
