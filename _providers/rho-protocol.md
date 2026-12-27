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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Rho Protocol Agentic Access
  operation_count: 23
  slug: rho-protocol-agentic-access
  summary_line: 23 operations · 4 acting
api_count: 1
apis:
- baseURL: https://x.rho.trading/api/v1
  baseurl_source: declared
  description: The Market Data API from Rho Protocol — 7 operation(s) for market data.
  name: Rho Protocol Market Data API
  slug: rho-protocol-market-data-api
- baseURL: https://x.rho.trading/api/v1
  baseurl_source: declared
  description: The Stats API from Rho Protocol — 1 operation(s) for stats.
  name: Rho Protocol Stats API
  slug: rho-protocol-stats-api
- baseURL: https://x.rho.trading/api/v1
  baseurl_source: declared
  description: The Trading API from Rho Protocol — 3 operation(s) for trading.
  name: Rho Protocol Trading API
  slug: rho-protocol-trading-api
- baseURL: https://x.rho.trading/api/v1
  baseurl_source: declared
  description: The User Data API from Rho Protocol — 12 operation(s) for user data.
  name: Rho Protocol User Data API
  slug: rho-protocol-user-data-api
artifact_total: 18
asyncapis:
- description: Real-time streaming of market data, order updates, and account state for Rho X (Rho Exchange). Private channels require a WS session token (POST /auth-api/v1/ws-session).
  name: Rho X WebSocket API
  slug: rho-protocol-ws-asyncapi
collections:
- collection_type: open
  name: Rho Exchange Market Data API
  slug: open-rho-protocol-market-data-api
- collection_type: open
  name: Rho Exchange Market Data Stats API
  slug: open-rho-protocol-stats-api
- collection_type: open
  name: Rho Exchange Market Data Trading API
  slug: open-rho-protocol-trading-api
- collection_type: open
  name: Rho Exchange Market Data User Data API
  slug: open-rho-protocol-user-data-api
common:
- group: other
  href: https://artifacts.apis.io/rho-protocol/capabilities/rho-protocol-capability-edges.yml
  title: Rho Protocol Business Capability Map
  type: CapabilityMap
  url: capabilities/rho-protocol-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/rho-protocol/security/rho-protocol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rho-protocol-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rho.trading/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rho.trading/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rho.trading/api-reference/rest-api-reference.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rho.trading/getting-started/quick-start-first-trade.md
- group: auth
  href: https://artifacts.apis.io/rho-protocol/authentication/rho-protocol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rho-protocol-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://x.rho.trading/
- group: company
  title: ''
  type: Blog
  url: https://docs.rho.trading/
- group: operate
  title: ''
  type: Support
  url: https://docs.rho.trading/faq-and-support/contact-support.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RhoLabs
- group: docs
  href: https://artifacts.apis.io/rho-protocol/openapi/_original/rho-protocol-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/rho-protocol-openapi-original.json
- group: other
  href: https://artifacts.apis.io/rho-protocol/overlays/rho-protocol-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rho-protocol-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/rho-protocol/asyncapi/rho-protocol-ws-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/rho-protocol-ws-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/asyncapi/rho-protocol-ws-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/rho-protocol-ws-asyncapi.yml
- group: build
  href: https://artifacts.apis.io/rho-protocol/packages/rho-protocol-packages.yml
  title: ''
  type: Packages
  url: packages/rho-protocol-packages.yml
- group: build
  href: https://artifacts.apis.io/rho-protocol/packages/rho-protocol-packages.yml
  title: ''
  type: SDKs
  url: packages/rho-protocol-packages.yml
- group: agent
  href: https://artifacts.apis.io/rho-protocol/mcp/rho-protocol-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rho-protocol-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rho-protocol/llms/rho-protocol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rho-protocol-llms.txt
- group: agent
  href: https://artifacts.apis.io/rho-protocol/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/conventions/rho-protocol-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rho-protocol-conventions.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/errors/rho-protocol-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rho-protocol-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/lifecycle/rho-protocol-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rho-protocol-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rho-protocol/lifecycle/rho-protocol-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/rho-protocol-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/conformance/rho-protocol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rho-protocol-conformance.yml
- group: design
  href: https://artifacts.apis.io/rho-protocol/data-model/rho-protocol-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rho-protocol-data-model.yml
- group: operate
  href: https://artifacts.apis.io/rho-protocol/rate-limits/rho-protocol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rho-protocol-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/rho-protocol/agentic-access/rho-protocol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rho-protocol-agentic-access.yml
created: '2026-07-17'
description: Rho Protocol (Rho Labs) operates Rho X, a decentralized multi-asset trading and settlement layer for on-chain capital markets — interest-rate futures, perpetuals, and tokenized real-world assets tradable from a single cross-margined account. It offers off-exchange collateral custody (BitGo OES or self-custody), zero-gas settlement, and a private cross-chain RFQ swap service (Rho Relay) bridging Ethereum and Canton Network assets. Rho X exposes a REST API, a WebSocket streaming API, an npm SDK, and an official Model Context Protocol (MCP) server for programmatic trading, market data, and account management. Backed by Speedinvest.
image: https://github.com/RhoLabs.png
layout: provider
mcp_servers:
- description: Remote MCP server at x.rho.trading over HTTP; 26 tools listed.
  name: Rho Protocol MCP Server
  slug: rho-mcp
modified: '2026-07-21'
name: Rho Protocol
nav: Providers
network: true
overview: 'Rho Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Market Data API, Stats API, Trading API, and 1 more. Tagged areas include Company, Trading, DeFi, Derivatives, and Capital Markets.


  The Rho Protocol catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rho Protocol''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, and 22 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: Rho Protocol Rate Limits
  slug: rho-protocol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Rho Protocol API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: rho-protocol-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.6
      score: 11.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rho-protocol/rho-protocol-2026-09-02T153758.png
security:
- kind: authentication
  name: Rho Protocol Authentication
  slug: rho-protocol-authentication
  summary_line: apiKey/http-bearer · 1 scheme
- kind: domain-security
  name: Rho Protocol Domain Security
  slug: rho-protocol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Monitor a Rho X account
  slug: rho-protocol-account-monitoring
  url: https://artifacts.apis.io/rho-protocol/skills/rho-protocol-account-monitoring.md
- name: Read Rho X market data
  slug: rho-protocol-market-data
  url: https://artifacts.apis.io/rho-protocol/skills/rho-protocol-market-data.md
- name: Place and manage Rho X orders
  slug: rho-protocol-trading
  url: https://artifacts.apis.io/rho-protocol/skills/rho-protocol-trading.md
slug: rho-protocol
tags:
- Company
- Trading
- DeFi
- Derivatives
- Capital Markets
- Blockchain
- Market Data
- WebSocket
- MCP
- Real-Time
website: https://x.rho.trading/
---
