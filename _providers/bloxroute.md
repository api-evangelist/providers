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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: platform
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://uk.solana.dex.blxrbdn.com
  baseurl_source: declared
  description: Low-latency Solana trading API (gRPC, HTTP/REST with per-region Swagger UI, WebSocket, and QUIC) for transaction submission, batching, sniping, bundle execution, DEX quoting/swaps (Jupiter, Raydium, P
  name: bloXroute Solana Trader API
  slug: bloxroute-solana-trader-api
artifact_total: 9
asyncapis:
- description: Event surface for the bloXroute Blockchain Distribution Network and Solana Trader API. Captured by the API Evangelist enrichment pipeline from the provider's published stream documentation and protobu
  name: bloXroute Streams (BDN + Solana Trader API)
  slug: bloxroute-streams-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/bloxroute/security/bloxroute-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloxroute-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloxroute.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bloxroute.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bloxroute.com/
- group: docs
  title: ''
  type: APIReference
  url: https://uk.solana.dex.blxrbdn.com/swagger/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bloxroute.com/getting-started/register-an-account
- group: start
  title: ''
  type: SignUp
  url: https://portal.bloxroute.com/
- group: operate
  title: ''
  type: Support
  url: https://docs.bloxroute.com/getting-started/technical-support
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.bloxroute.com/getting-started/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.bloxroute.com/getting-started/technical-support/cloud-api-health
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloXroute-Labs
- group: auth
  href: https://artifacts.apis.io/bloxroute/authentication/bloxroute-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloxroute-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bloxroute/mcp/bloxroute-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bloxroute-mcp.yml
- group: other
  href: https://artifacts.apis.io/bloxroute/grpc/bloxroute-solana-trader.proto
  title: ''
  type: Protobuf
  url: grpc/bloxroute-solana-trader.proto
- group: build
  href: https://artifacts.apis.io/bloxroute/packages/bloxroute-packages.yml
  title: ''
  type: Packages
  url: packages/bloxroute-packages.yml
- group: build
  href: https://artifacts.apis.io/bloxroute/packages/bloxroute-packages.yml
  title: ''
  type: SDKs
  url: packages/bloxroute-packages.yml
- group: build
  href: https://artifacts.apis.io/bloxroute/cli/bloxroute-cli.yml
  title: ''
  type: CLI
  url: cli/bloxroute-cli.yml
- group: agent
  href: https://artifacts.apis.io/bloxroute/llms/bloxroute-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloxroute-llms.txt
- group: operate
  href: https://artifacts.apis.io/bloxroute/changelog/bloxroute-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bloxroute-changelog.yml
- group: design
  href: https://artifacts.apis.io/bloxroute/lifecycle/bloxroute-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bloxroute-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bloxroute/conventions/bloxroute-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bloxroute-conventions.yml
- group: design
  href: https://artifacts.apis.io/bloxroute/conformance/bloxroute-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloxroute-conformance.yml
- group: operate
  href: https://artifacts.apis.io/bloxroute/rate-limits/bloxroute-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloxroute-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/bloxroute/asyncapi/bloxroute-streams-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/bloxroute-streams-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/bloxroute/data-model/bloxroute-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloxroute-data-model.yml
- group: agent
  href: https://artifacts.apis.io/bloxroute/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: bloXroute operates the Blockchain Distribution Network (BDN), a high-capacity, low-latency global relay network that speeds up transaction and block propagation for blockchain traders, builders, and validators. Its developer surface spans the BDN Gateway and Cloud API, the Solana Trader API (gRPC/HTTP/WebSocket/QUIC) for low-latency transaction submission, bundles, sniping, and DEX routing across Pump.fun, Jupiter, and Raydium, real-time mempool/block/event streams (newTxs, pendingTxs, txReceipts, newBlocks), the Optimized Feed Relay (OFR) shred stream, MEV relay and BackRunMe programs, and Protect/Fast RPC services. Supported chains include Solana, BNB Chain, Base, Ethereum, Polygon, Hyperliquid, Robinhood, Monad, and X Layer. Added to the API Evangelist network as a crypto-infrastructure provider.
image: https://avatars.githubusercontent.com/u/36855910?v=4
layout: provider
mcp_servers:
- description: Official bloXroute hosted MCP server. Provides read-only access to bloXroute's public documentation and integration knowledge so agents can find endpoints, understand services, and generate integratio
  name: bloXroute MCP Server
  slug: bloxroute
modified: '2026-07-18'
name: bloXroute
nav: Providers
network: true
overview: 'bloXroute is listed with 1 API on the [APIs.io](https://apis.io/) network: Solana Trader API. Tagged areas include Company, Cryptocurrency, Blockchain, Trading, and MEV.


  The bloXroute catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  bloXroute''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, pricing, authentication, and 19 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 0
  name: bloXroute Rate Limits
  slug: bloxroute-rate-limits
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    base: 40.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 4.5
    contract_quality: 47.9
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 39.0
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloxroute/bloxroute-2026-07-25T203421.png
security:
- kind: authentication
  name: bloXroute Authentication
  slug: bloxroute-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: bloXroute Domain Security
  slug: bloxroute-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Quote and execute a Jupiter swap
  slug: bloxroute-jupiter-swap
  url: https://artifacts.apis.io/bloxroute/skills/bloxroute-jupiter-swap.md
- name: Subscribe to a bloXroute mempool or event stream
  slug: bloxroute-stream-mempool
  url: https://artifacts.apis.io/bloxroute/skills/bloxroute-stream-mempool.md
- name: Submit a Solana transaction with low latency
  slug: bloxroute-submit-solana-transaction
  url: https://artifacts.apis.io/bloxroute/skills/bloxroute-submit-solana-transaction.md
slug: bloxroute
tags:
- Company
- Cryptocurrency
- Blockchain
- Trading
- MEV
- Solana
- Ethereum
- Low Latency
- Streaming
- Infrastructure
- Real-Time
website: https://bloxroute.com/
---
