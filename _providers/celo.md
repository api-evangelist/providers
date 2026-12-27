---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ethereum-compatible JSON-RPC API for the Celo Layer 2 network, served over the public Forno endpoints. Supports the standard eth_* / net_* / web3_* method set for reading chain state, submitting trans
  name: Celo JSON-RPC API
  slug: celo-json-rpc-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.celo.org/feed
- group: other
  title: ''
  type: Whitepaper
  url: https://celo.org/papers
- group: start
  href: https://artifacts.apis.io/celo/sandbox/celo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/celo-sandbox.yml
- group: company
  title: ''
  type: Website
  url: https://celo.org
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.celo.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.celo.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.celo.org/build-on-celo/network-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.celo.org/build-on-celo/quickstart
- group: company
  title: ''
  type: Blog
  url: https://blog.celo.org
- group: operate
  title: ''
  type: Support
  url: https://forum.celo.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/celo-org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://celo.org/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://celo.org/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.celo.org
- group: build
  href: https://artifacts.apis.io/celo/packages/celo-packages.yml
  title: ''
  type: Packages
  url: packages/celo-packages.yml
- group: build
  href: https://artifacts.apis.io/celo/packages/celo-packages.yml
  title: ''
  type: SDKs
  url: packages/celo-packages.yml
- group: build
  href: https://artifacts.apis.io/celo/cli/celo-cli.yml
  title: ''
  type: CLI
  url: cli/celo-cli.yml
- group: agent
  href: https://artifacts.apis.io/celo/mcp/celo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/celo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/celo/llms/celo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celo-llms.txt
- group: agent
  href: https://artifacts.apis.io/celo/well-known/celo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/celo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/celo/well-known/celo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/celo-security.txt
- group: auth
  href: https://artifacts.apis.io/celo/security/celo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/celo/security/celo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/celo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://celo.org/.well-known/security.txt
- group: design
  href: https://artifacts.apis.io/celo/lifecycle/celo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/celo/lifecycle/celo-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/celo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/celo/conformance/celo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celo-conformance.yml
- group: other
  href: https://artifacts.apis.io/celo/privacy/celo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/celo-privacy-policy.yml
created: '2026-07-17'
description: Celo is a leading Ethereum Layer 2 (L2) blockchain built for real-world usage, mobile-first payments, and stablecoins, run by cLabs and the Celo Foundation. It offers a fully EVM- and Ethereum-JSON-RPC-compatible network reachable through the public Forno RPC endpoints, gas-fee abstraction that lets users pay fees in stablecoins, and a developer stack spanning TypeScript SDKs (ContractKit, @celo/connect, @celo/abis, @celo/identity), the Celo Composer CLI scaffolding tool, a published Model Context Protocol (MCP) server for AI agents, and agent-payment protocols (x402, MPP, ERC-8004). Developers build dApps, MiniPay mini-apps, DeFi, and AI agents against the Celo Mainnet (chain 42220) and the Celo Sepolia testnet.
image: https://framerusercontent.com/assets/vn0V92oZLFWJWDd5ypiVsqJilg.png
layout: provider
mcp_servers:
- description: 'Model Context Protocol server providing AI assistants and IDEs comprehensive access to the Celo blockchain: blockchain data, token operations, NFTs, smart contracts, transactions, and governance. Publ'
  name: Celo MCP Server
  slug: celo-mcp
modified: '2026-10-06'
name: Celo
nav: Providers
network: true
overview: 'Celo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Ethereum L2, Web3, and Stablecoins.


  Celo''s developer surface includes sandbox, documentation, API reference, getting-started guide, engineering blog, support, CLI, and 21 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.91
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 71.7
    operational_transparency: 28.6
  previous_composite: 30.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celo/celo-2026-07-25T204901.png
security:
- kind: domain-security
  name: Celo Domain Security
  slug: celo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Celo Vulnerability Disclosure
  slug: celo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: celo
tags:
- Company
- Blockchain
- Ethereum L2
- Web3
- Stablecoins
- Payments
- JSON-RPC
- Smart Contracts
- AI Agents
- Developer Tools
website: https://celo.org
---
