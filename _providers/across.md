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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The unified REST entry point for all crosschain operations on Across — request swap/bridge quotes and approval data, execute embedded crosschain actions on the destination chain, run gasless flows, en
  name: Across Swap API
  slug: across-swap-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/across/security/across-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/across-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://across.to
- group: docs
  title: ''
  type: Documentation
  url: https://docs.across.to
- group: docs
  title: ''
  type: APIReference
  url: https://docs.across.to/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.across.to/introduction
- group: company
  title: ''
  type: Blog
  url: https://across.to/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/across-protocol
- group: start
  title: ''
  type: SignUp
  url: https://docs.across.to/introduction/api-keys
- group: agent
  href: https://artifacts.apis.io/across/mcp/across-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/across-mcp.yml
- group: build
  href: https://artifacts.apis.io/across/packages/across-packages.yml
  title: ''
  type: SDKs
  url: packages/across-packages.yml
- group: build
  href: https://artifacts.apis.io/across/packages/across-packages.yml
  title: ''
  type: Packages
  url: packages/across-packages.yml
- group: agent
  href: https://artifacts.apis.io/across/llms/across-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/across-llms.txt
- group: auth
  href: https://artifacts.apis.io/across/authentication/across-authentication.yml
  title: ''
  type: Authentication
  url: authentication/across-authentication.yml
- group: design
  href: https://artifacts.apis.io/across/conventions/across-conventions.yml
  title: ''
  type: Conventions
  url: conventions/across-conventions.yml
- group: auth
  href: https://artifacts.apis.io/across/security/across-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/across-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/across/security/across-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/across-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/across/security/across-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/across-trust-center.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/across-protocol/skills
created: '2026-07-17'
description: Across is a crosschain interoperability protocol powering fast, low-cost token transfers and swaps across 20+ EVM chains and Solana. Built on an intents-based design with a permissionless relayer network and UMA optimistic oracle settlement, Across fills crosschain transfers in roughly two seconds with no custodial risk. Developers integrate a single unified Swap API (plus embedded crosschain actions, gasless flows, and deposit tracking) to move native USDC, USDT, ETH, and other assets between Ethereum, Arbitrum, Base, Optimism, Polygon, Solana, and more. The protocol has facilitated over $36 billion in volume for 5M+ users. Across is a Paradigm portfolio company in the crypto-infrastructure sector.
image: https://across.to/logo.svg
layout: provider
mcp_servers:
- description: Official Across MCP server that indexes the Across documentation and exposes live Swap API operations as tools. Works with Claude Desktop, Claude Code, Cursor, Codex, and Windsurf. A production instan
  name: Across Protocol MCP Server
  slug: across-protocol-mcp-server
modified: '2026-07-17'
name: Across
nav: Providers
network: true
overview: 'Across is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crypto Infrastructure, Cross-Chain, Bridge, and Interoperability.


  Across'' developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    base: 23.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 24.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/across/across-2026-07-25T181521.png
security:
- kind: authentication
  name: Across Authentication
  slug: across-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Across Domain Security
  slug: across-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Across Vulnerability Disclosure
  slug: across-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Across Trust Center
  slug: across-trust-center
  summary_line: trust center published
slug: across
tags:
- Company
- Crypto Infrastructure
- Cross-Chain
- Bridge
- Interoperability
- Blockchain
- DeFi
- Web3
- Swap
- Payments
website: https://across.to
---
