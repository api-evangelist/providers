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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://feather-prod.tristero.com
  baseurl_source: contract
  conformant_ops: 1
  description: The Assets API from Tristero — 1 operation(s) for assets.
  name: Tristero Assets API
  slug: tristero-assets-api
- baseURL: https://api.tristero.com/v2
  baseurl_source: declared
  description: Submit and manage orders
  name: Tristero Orders API
  slug: tristero-orders-api
- baseURL: https://feather-prod.tristero.com
  baseurl_source: contract
  conformant_ops: 1
  description: The Pricing API from Tristero — 1 operation(s) for pricing.
  name: Tristero Pricing API
  slug: tristero-pricing-api
- baseURL: https://api.tristero.com/v2
  baseurl_source: declared
  description: Request quotes for swaps and margin positions
  name: Tristero Quotes API
  slug: tristero-quotes-api
- baseURL: https://feather-prod.tristero.com
  baseurl_source: contract
  description: The Trading API from Tristero — 2 operation(s) for trading.
  name: Tristero Trading API
  slug: tristero-trading-api
- baseURL: https://api.tristero.com/v2
  baseurl_source: declared
  description: Wallet and position queries
  name: Tristero Wallets API
  slug: tristero-wallets-api
artifact_total: 20
collections:
- collection_type: open
  name: Tristero Assets API
  slug: open-tristero-assets-api
- collection_type: open
  name: Tristero Assets Margin API
  slug: open-tristero-margin-api
- collection_type: open
  name: Tristero Assets Orders API
  slug: open-tristero-orders-api
- collection_type: open
  name: Tristero Assets Pricing API
  slug: open-tristero-pricing-api
- collection_type: open
  name: Tristero Assets Quotes API
  slug: open-tristero-quotes-api
- collection_type: open
  name: Tristero Assets Trading API
  slug: open-tristero-trading-api
- collection_type: open
  name: Tristero Assets Wallets API
  slug: open-tristero-wallets-api
common:
- group: other
  href: https://artifacts.apis.io/tristero/capabilities/tristero-capability-edges.yml
  title: Tristero Business Capability Map
  type: CapabilityMap
  url: capabilities/tristero-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tristero/overlays/tristero-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tristero-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tristero/security/tristero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tristero-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tristero/authentication/tristero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tristero-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tristero.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tristero.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tristero.com/docs/tristero
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tristero.com/docs/tristero/api/getQuote
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tristero.com/docs/feather/quickstart
- group: company
  title: ''
  type: Blog
  url: https://tristero.substack.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tristeroresearch
- group: start
  title: ''
  type: Login
  url: https://app.tristero.com
- group: operate
  title: ''
  type: Support
  url: mailto:outreach@tristero.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/0xtristero
- group: build
  href: https://artifacts.apis.io/tristero/packages/tristero-packages.yml
  title: ''
  type: Packages
  url: packages/tristero-packages.yml
- group: build
  href: https://artifacts.apis.io/tristero/packages/tristero-packages.yml
  title: ''
  type: SDKs
  url: packages/tristero-packages.yml
- group: agent
  href: https://artifacts.apis.io/tristero/well-known/tristero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tristero-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tristero/mcp/tristero-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tristero-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tristero/llms/tristero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tristero-llms.txt
- group: design
  href: https://artifacts.apis.io/tristero/conformance/tristero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tristero-conformance.yml
- group: design
  href: https://artifacts.apis.io/tristero/errors/tristero-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tristero-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tristero/lifecycle/tristero-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tristero-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tristero/sandbox/tristero-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tristero-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tristero/conventions/tristero-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tristero-conventions.yml
- group: design
  href: https://artifacts.apis.io/tristero/data-model/tristero-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tristero-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tristero/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Tristero is a trustless, cross-chain trading protocol backed by General Catalyst. On-chain traders use its API and Python/TypeScript SDKs to access deep liquidity across DEXs and CEXs for spot swaps of ERC-20 tokens across EVM chains (via Permit2 / EIP-712 signed orders), leveraged margin positions up to 10x, and cross-VM swaps into non-EVM assets like Bitcoin, Monero, and Litecoin through its Feather balance-sheet swap relay. Execution is non-custodial and MEV-protected, with real-time quote streaming over WebSocket, and the company's research roots are in on-chain dark pools and encrypted order matching.
image: https://docs.tristero.com/tristero.png
layout: provider
mcp_servers:
- description: 'No official Tristero MCP server was found (no MCP mention in docs.tristero.com, no @tristero/* or tristero MCP package on npm, none of the tristeroresearch GitHub repos ship one). This is a CANDIDATE '
  name: Tristero MCP Server
  slug: tristero
modified: '2026-07-21'
name: Tristero
nav: Providers
network: true
overview: 'Tristero publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Assets API, Orders API, Pricing API, and 3 more. Tagged areas include Company, Cryptocurrency, Trading, DeFi, and Cross-Chain.


  The Tristero catalog on APIs.io includes 1 Spectral governance ruleset.


  Tristero''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, support, sandbox, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tristero API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: tristero-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 20.6
      score: 10.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 56.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tristero/tristero-2026-09-02T164259.png
security:
- kind: authentication
  name: Tristero Authentication
  slug: tristero-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tristero Domain Security
  slug: tristero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Swap into non-EVM assets with Feather
  slug: tristero-feather-swap
  url: https://artifacts.apis.io/tristero/skills/tristero-feather-swap.md
- name: Open, inspect, and close a margin position on Tristero
  slug: tristero-margin-position
  url: https://artifacts.apis.io/tristero/skills/tristero-margin-position.md
- name: Execute a cross-chain spot swap on Tristero
  slug: tristero-spot-swap
  url: https://artifacts.apis.io/tristero/skills/tristero-spot-swap.md
slug: tristero
tags:
- Company
- Cryptocurrency
- Trading
- DeFi
- Cross-Chain
- Web3
- Margin Trading
- Dark Pools
website: https://tristero.com
---
