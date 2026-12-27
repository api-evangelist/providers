---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: gRPC service that streams raw Ethereum mempool transactions. StreamService.StreamRawTransactions accepts filters, includes, and an auth header, returning a server stream of RLP-encoded raw transaction
  name: Eden Mempool Streaming Service
  slug: eden-mempool-streaming-service
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://edennetwork.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eden-network
- group: build
  href: https://artifacts.apis.io/eden-network/packages/eden-network-packages.yml
  title: ''
  type: Packages
  url: packages/eden-network-packages.yml
- group: build
  href: https://artifacts.apis.io/eden-network/packages/eden-network-packages.yml
  title: ''
  type: SDKs
  url: packages/eden-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/eden-network/llms/eden-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eden-network-llms.txt
created: '2026-07-17'
description: Eden Network is an Ethereum MEV, block-building, and orderflow infrastructure project (EDEN token, launched 2021, evolving from the earlier Archer DAO relay). It operated a gRPC mempool streaming service, an Eden block builder and reverse proxy (eden-geth / eden-proxy), subgraph-backed data tooling, and a DEX API for the Ethereum ecosystem. The original edennetwork.io web property has since lapsed; the canonical, still-live developer surface is the eden-network GitHub organization and the published npm and Go packages. Surfaced as a portfolio company of Multicoin Capital and enriched from those public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eden-network.png
layout: provider
modified: '2026-07-19'
name: Eden Network
nav: Providers
network: true
overview: Eden Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Ethereum, MEV, and Blockchain.
random_paper: 35
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 15.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eden-network/eden-network-2026-07-25T212818.png
slug: eden-network
tags:
- Company
- Web3
- Ethereum
- MEV
- Blockchain
- DeFi
- Mempool
- gRPC
website: https://edennetwork.io
---
