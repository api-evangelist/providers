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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 4
  name: Orderly Network Agentic Access
  operation_count: 248
  slug: orderly-network-agentic-access
  summary_line: 248 operations · 66 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.orderly.org
  baseurl_source: declared
  description: The admin API from Orderly Network — 1 operation(s) for admin.
  name: Orderly Network Admin API
  slug: orderly-network-admin-api
- baseURL: https://api.orderly.org
  baseurl_source: declared
  description: The client API from Orderly Network — 1 operation(s) for client.
  name: Orderly Network Client API
  slug: orderly-network-client-api
- baseURL: https://api.orderly.org
  baseurl_source: declared
  description: The private API from Orderly Network — 137 operation(s) for private.
  name: Orderly Network Private API
  slug: orderly-network-private-api
- baseURL: https://api.orderly.org
  baseurl_source: declared
  description: The public API from Orderly Network — 97 operation(s) for public.
  name: Orderly Network Public API
  slug: orderly-network-public-api
artifact_total: 17
asyncapis:
- description: Real-time WebSocket streams for Orderly Network. Public streams carry market data (orderbook, trades, ticker, klines); private streams carry authenticated account, balance, position, and execution-rep
  name: Orderly Network WebSocket API
  slug: orderly-network-websocket-asyncapi
collections:
- collection_type: open
  name: EVM admin API
  slug: open-orderly-network-admin-api
- collection_type: open
  name: EVM admin client API
  slug: open-orderly-network-client-api
- collection_type: open
  name: EVM admin private API
  slug: open-orderly-network-private-api
- collection_type: open
  name: EVM admin public API
  slug: open-orderly-network-public-api
common:
- group: other
  href: https://artifacts.apis.io/orderly-network/capabilities/orderly-network-capability-edges.yml
  title: Orderly Network Business Capability Map
  type: CapabilityMap
  url: capabilities/orderly-network-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/orderly-network/overlays/orderly-network-evm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orderly-network-evm-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://orderly.network/docs/sdks/overview
- group: docs
  title: ''
  type: Documentation
  url: https://orderly.network/docs/introduction/getting-started/what-is-orderly
- group: docs
  title: ''
  type: APIReference
  url: https://orderly.network/docs/build-on-omnichain/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://orderly.network/docs/introduction/getting-started/builder-onboarding
- group: company
  title: ''
  type: Blog
  url: https://orderly.network/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrderlyNetwork
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/OrderlyNetwork
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orderly.network/docs/introduction/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orderly.network/docs/introduction/privacy-policy
- group: agent
  href: https://artifacts.apis.io/orderly-network/llms/orderly-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orderly-network-llms.txt
- group: build
  href: https://artifacts.apis.io/orderly-network/packages/orderly-network-packages.yml
  title: ''
  type: Packages
  url: packages/orderly-network-packages.yml
- group: build
  href: https://artifacts.apis.io/orderly-network/packages/orderly-network-packages.yml
  title: ''
  type: SDKs
  url: packages/orderly-network-packages.yml
- group: build
  href: https://artifacts.apis.io/orderly-network/cli/orderly-network-cli.yml
  title: ''
  type: CLI
  url: cli/orderly-network-cli.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/components/orderly-network-components.yml
  title: ''
  type: Components
  url: components/orderly-network-components.yml
- group: agent
  href: https://artifacts.apis.io/orderly-network/mcp/orderly-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orderly-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orderly-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/orderly-network/authentication/orderly-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orderly-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/conventions/orderly-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orderly-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/errors/orderly-network-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orderly-network-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/data-model/orderly-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orderly-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/conformance/orderly-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orderly-network-conformance.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/lifecycle/orderly-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orderly-network-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/orderly-network/changelog/orderly-network-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orderly-network-changelog.yml
- group: start
  href: https://artifacts.apis.io/orderly-network/sandbox/orderly-network-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orderly-network-sandbox.yml
- group: docs
  href: https://artifacts.apis.io/orderly-network/asyncapi/orderly-network-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/orderly-network-websocket-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/orderly-network/asyncapi/orderly-network-websocket-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/orderly-network-websocket-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/orderly-network/agentic-access/orderly-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orderly-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orderly-network/security/orderly-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orderly-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orderly.network/
- group: commercial
  href: https://artifacts.apis.io/orderly-network/terms/orderly-network-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orderly-network-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orderly-network/privacy/orderly-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orderly-network-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orderly-network/eligibility/orderly-network-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orderly-network-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/orderlynetwork/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/orderlynetwork/orderly-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://orderly.network/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Orderly Network is an omnichain, orderbook-based trading infrastructure that provides perpetual-futures liquidity for decentralized exchanges and builders. It exposes a full EVM REST API and WebSocket streams for order management, account and sub-account handling, cross-chain deposits/withdrawals, positions, settlement, and market data, plus a Strategy Vault API and a zero-auth Public Info API aimed at AI agents and analytics. Authentication uses ed25519 request signing with registered Orderly Keys. Builders integrate via React component and hooks SDKs, a devkit CLI, a Builders Marketplace plugin system, and an official MCP server. Markets use the PERP_<TOKEN>_USDC symbol format across a public mainnet and testnet.
image: https://raw.githubusercontent.com/OrderlyNetwork/documentation-public/main/logo/light.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orderly.network; 10 tools listed.
  name: Orderly Network MCP Server
  slug: orderly
modified: '2026-07-20'
name: Orderly Network
nav: Providers
network: true
overview: 'Orderly Network publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Admin API, Client API, Private API, and 1 more. Tagged areas include Company, Cryptocurrency, DeFi, Trading, and Perpetual Futures.


  The Orderly Network catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Orderly Network''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, CLI, authentication, and 30 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Orderly Network API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 10
  slug: orderly-network-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 52.2
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orderly-network/orderly-network-2026-08-07T190918.png
security:
- kind: authentication
  name: Orderly Network Authentication
  slug: orderly-network-authentication
  summary_line: signature · 1 scheme
- kind: domain-security
  name: Orderly Network Domain Security
  slug: orderly-network-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Register an account and Orderly Key
  slug: orderly-network-account-onboarding
  url: https://artifacts.apis.io/orderly-network/skills/orderly-network-account-onboarding.md
- name: Read market data and positions
  slug: orderly-network-market-data
  url: https://artifacts.apis.io/orderly-network/skills/orderly-network-market-data.md
- name: Place and manage a perpetual-futures order
  slug: orderly-network-place-and-manage-order
  url: https://artifacts.apis.io/orderly-network/skills/orderly-network-place-and-manage-order.md
slug: orderly-network
tags:
- Company
- Cryptocurrency
- DeFi
- Trading
- Perpetual Futures
- Derivatives
- Order Book
- Web3
- Blockchain
- Liquidity
- Real-Time
website: https://orderly.network/
---
