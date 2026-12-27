---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public GraphQL subgraph indexing the Perpetual Protocol Curie (v2) perpetual futures protocol on Optimism (positions, markets, trades, liquidations, funding). Served via The Graph hosted service and S
  name: Perpetual Protocol Curie v2 Subgraph
  slug: perpetual-protocol-curie-v2-subgraph
- description: 'Signed, high-performance interface for connecting trading bots to the perp.com V1 matching engine: a private WebSocket trading channel, a public WebSocket market-data channel, and a secondary REST rea'
  name: Perp V1 Market Maker API
  slug: perp-v1-market-maker-api
artifact_total: 6
asyncapis:
- description: ''
  name: Perp Market Maker Webhooks
  slug: perp-market-maker-webhooks
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/perpetual-protocol/perp-curie-subgraph/issues
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/perpetual-protocol/perp-curie-subgraph/blob/develop/LICENSE
- group: company
  title: ''
  type: Website
  url: https://perp.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://perp.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://perp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://perp.com/docs/market-maker-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perpetual-protocol
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/perpdotcom
- group: other
  title: ''
  type: X
  url: https://x.com/perpdotcom
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/perpetual-protocol/sdk-curie
- group: build
  href: https://artifacts.apis.io/perp/packages/perp-packages.yml
  title: ''
  type: Packages
  url: packages/perp-packages.yml
- group: build
  href: https://artifacts.apis.io/perp/packages/perp-packages.yml
  title: ''
  type: SDKs
  url: packages/perp-packages.yml
- group: auth
  href: https://artifacts.apis.io/perp/security/perp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/perp/llms/perp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perp-llms.txt
- group: auth
  href: https://artifacts.apis.io/perp/authentication/perp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perp-authentication.yml
- group: design
  href: https://artifacts.apis.io/perp/conventions/perp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perp-conventions.yml
- group: design
  href: https://artifacts.apis.io/perp/conventions/perp-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/perp-conventions.yml
- group: design
  href: https://artifacts.apis.io/perp/errors/perp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/perp-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/perp/rate-limits/perp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perp-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/perp/asyncapi/perp-market-maker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/perp-market-maker-webhooks.yml
- group: start
  href: https://artifacts.apis.io/perp/sandbox/perp-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/perp-sandbox.yml
- group: design
  href: https://artifacts.apis.io/perp/lifecycle/perp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perp-lifecycle.yml
created: '2026-07-17'
description: Perp (Perpetual Protocol) is a decentralized derivatives protocol backed by Multicoin Capital. Its Curie (v2) generation ran on-chain perpetual futures on Optimism via audited smart contracts, a public GraphQL subgraph on The Graph, and an official TypeScript SDK (@perp/sdk-curie). The team has since pivoted to perp.com, a leveraged on-chain prediction-market platform ("perpetual futures for your predictions") offering up to 5x leverage on elections, macro, sports, and cultural outcomes with orderbook-driven, no-expiry positions and funding-rate rebalancing. The perp.com V1 Market Maker API is now documented in detail (a signed WebSocket + REST interface with HMAC-SHA256 auth, bulk order commands, a dead-man switch, private/public WebSocket streams, per-key rate limits, and a full MM_* error registry) though the api.perp.com host is not yet publicly reachable (V1 testnet). The other concrete developer surface is the Curie (v2) GraphQL subgraph, the TypeScript SDK, and the on-chain
  contract packages published to npm under the @perp scope.
image: https://user-images.githubusercontent.com/5022617/167766554-055c9785-00ec-4a5a-86ac-a4b3e1a42e76.png
layout: provider
modified: '2026-07-20'
name: Perp
nav: Providers
network: true
overview: 'Perp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DeFi, Derivatives, and Perpetual Futures.


  The Perp catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Perp''s developer surface includes documentation, API reference, support, authentication, sandbox, and 17 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 4
  name: Perp Rate Limits
  slug: perp-rate-limits
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 20.6
      score: 7.4
      weight: 0.15
    - against: base
      contribution: -3.35
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 28.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/perp/perp-2026-09-02T151101.png
security:
- kind: authentication
  name: Perp Authentication
  slug: perp-authentication
  summary_line: apiKey/hmac · 3 schemes
- kind: domain-security
  name: Perp Domain Security
  slug: perp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: perp
tags:
- Company
- Web3
- DeFi
- Derivatives
- Perpetual Futures
- Prediction Markets
- Optimism
- GraphQL
- Blockchain
- SDK
- Cryptocurrency
website: https://perp.com
---
