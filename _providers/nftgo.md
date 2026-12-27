---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for NFT data, market analytics, aggregated trading (GoTrading), machine-learning valuations (GoPricing), and webhook notifications (Notify). Authenticates with an X-API-KEY header and is mete
  name: NFTgo Developer API
  slug: nftgo-developer-api
artifact_total: 5
asyncapis:
- description: ''
  name: Nftgo Notify Webhooks
  slug: nftgo-notify-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://nftgo.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nftgo.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nftgo.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nftgo.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nftgo.io/reference/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://nftgo.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.nftgo.io/reference/compute-units
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nftgo.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NFTGo
- group: build
  href: https://artifacts.apis.io/nftgo/packages/nftgo-packages.yml
  title: ''
  type: Packages
  url: packages/nftgo-packages.yml
- group: build
  href: https://artifacts.apis.io/nftgo/packages/nftgo-packages.yml
  title: ''
  type: SDKs
  url: packages/nftgo-packages.yml
- group: agent
  href: https://artifacts.apis.io/nftgo/mcp/nftgo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nftgo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nftgo/llms/nftgo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nftgo-llms.txt
- group: auth
  href: https://artifacts.apis.io/nftgo/authentication/nftgo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nftgo-authentication.yml
- group: design
  href: https://artifacts.apis.io/nftgo/conventions/nftgo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nftgo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nftgo/changelog/nftgo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nftgo-changelog.yml
- group: design
  href: https://artifacts.apis.io/nftgo/lifecycle/nftgo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nftgo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nftgo/asyncapi/nftgo-notify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nftgo-notify-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nftgo/data-model/nftgo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nftgo-data-model.yml
- group: design
  href: https://artifacts.apis.io/nftgo/conformance/nftgo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nftgo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nftgo/well-known/nftgo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nftgo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nftgo/security/nftgo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nftgo-domain-security.yml
created: '2026-07-17'
description: 'NFTgo is an NFT data, analytics, and trading-aggregator platform that lets developers query NFT market data and execute transactions through a single REST API. The NFTgo Developer API spans several products: NFT Data (collection, token, owner, holder, rarity, and trait data across multiple chains), Charts & Market analytics (rankings, volume, market-cap, floor-price and holder charts), GoTrading (an aggregated order book plus create/fulfill/cancel listings and offers across OpenSea, Blur, LooksRare and X2Y2), GoPricing (machine-learning NFT valuations), and Notify (webhook-based real-time notifications). Requests authenticate with an X-API-KEY header against data-api.nftgo.io and are metered in Compute Units. NFTgo serves 3,000+ institutional customers and is backed by 500 Global.'
image: https://nftgo.io/favicon.ico
layout: provider
mcp_servers:
- description: Local (stdio) MCP server.
  name: NFTgo MCP Server
  slug: nftgoapi
modified: '2026-07-20'
name: NFTgo
nav: Providers
network: true
overview: 'NFTgo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, NFT, Blockchain, Web3, and NFT Data.


  The NFTgo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  NFTgo''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, changelog, authentication, and 15 more developer resources.'
random_paper: 22
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 33.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.98
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 32.0
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nftgo/nftgo-2026-08-07T185237.png
security:
- kind: authentication
  name: NFTgo Authentication
  slug: nftgo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NFTgo Domain Security
  slug: nftgo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nftgo
tags:
- Company
- NFT
- Blockchain
- Web3
- NFT Data
- NFT Analytics
- NFT Trading
- Market Data
- Cryptocurrency
- Ethereum
website: https://nftgo.io
---
