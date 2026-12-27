---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 28.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Auto-generated GraphQL API exposing indexed smart contract events from any EVM-compatible chain. HyperIndex processes on-chain events into queryable databases, supports multichain indexing from a sing
  name: HyperIndex GraphQL API
  slug: hyperindex-graphql-api
- description: 'High-performance data retrieval layer offering up to 2,000x faster blockchain data access than standard JSON-RPC endpoints. Supports structured queries over logs, transactions, and traces across 100+ '
  name: HyperSync REST API
  slug: hypersync-rest-api
- description: Read-only JSON-RPC endpoint optimised for data-intensive operations, providing up to 5x performance improvement over standard node providers. Functions as a drop-in replacement for existing Ethereum J
  name: HyperRPC JSON-RPC API
  slug: hyperrpc-json-rpc-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/envio/security/envio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://envio.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.envio.dev/docs/HyperIndex/overview
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/enviodev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/envio_indexer
- group: company
  title: ''
  type: Blog
  url: https://docs.envio.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://envio.dev/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/envio_indexer
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/envio
- group: commercial
  href: https://artifacts.apis.io/envio/plans/envio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/envio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/envio/rate-limits/envio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/envio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/envio/finops/envio-finops.yml
  title: ''
  type: FinOps
  url: finops/envio-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/enviodev/envio-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/enviodev/hyperindex-use-cases
created: '2026-06-13'
description: Envio is a high-performance blockchain data indexing platform providing developers with the fastest and most flexible way to access on-chain data. Its core products — HyperIndex, HyperSync, and HyperRPC — enable real-time and historical indexing across 100+ EVM networks and beyond, exposing indexed smart contract events through auto-generated GraphQL APIs and a REST-based HyperSync data retrieval layer. Envio Cloud offers fully managed hosting with git-based deployments, zero-downtime rollbacks, and multi-region support.
finops:
- has_sources: false
  method: generated
  name: Envio Finops
  primary_unit: ''
  service_category: ''
  slug: envio-finops
  template: true
graphqls:
- description: The Envio HyperIndex GraphQL API exposes indexed smart contract events and blockchain state from any EVM-compatible chain. Each HyperIndex deployment auto-generates a GraphQL API based on the user-def
  name: Envio GraphQL API
  slug: envio-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envio.png
jsonld:
- class_count: 35
  name: Envio Context
  property_count: 0
  slug: envio-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.envio.dev over HTTP; 2 tools listed.
  name: Envio MCP Server
  slug: envio
modified: '2026-06-13'
name: Envio
nav: Providers
network: true
overview: 'Envio is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Indexer, GraphQL, Web3, and EVM.


  The Envio catalog on APIs.io includes 1 JSON-LD context.


  Envio''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Envio Plans Pricing
  plan_count: 5
  slug: envio-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Envio Rate Limits
  slug: envio-rate-limits
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 31.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 54.9
    developer_ergonomics: 34.2
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 31.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/envio/envio-2026-06-20T180740.png
security:
- kind: domain-security
  name: Envio Domain Security
  slug: envio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: envio
tags:
- Blockchain
- Indexer
- GraphQL
- Web3
- EVM
- Smart Contracts
- Data
- Hyper Sync
- Hyper Index
- Multi-Chain
website: https://envio.dev
---
