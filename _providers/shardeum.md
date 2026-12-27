---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Standard Ethereum JSON-RPC interface for the Shardeum EVM Layer 1 (mainnet chain ID 8118, WebSocket at wss://api.shardeum.org), used to send transactions, deploy and call smart contracts, and query bl
  name: Shardeum EVM JSON-RPC API
  slug: shardeum-evm-json-rpc
- description: Read-only network-level APIs for validators, delegators and infrastructure services covering balances, validator sets, delegations, rewards and governance proposals, documented as Cosmos-style REST pa
  name: Shardeum Network Interfaces (REST and gRPC)
  slug: shardeum-network-interfaces
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/shardeum/rate-limits/shardeum-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shardeum-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/shardeum/cli/shardeum-cli.yml
  title: ''
  type: CLI
  url: cli/shardeum-cli.yml
- group: operate
  href: https://artifacts.apis.io/shardeum/changelog/shardeum-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shardeum-changelog.yml
- group: design
  href: https://artifacts.apis.io/shardeum/conventions/shardeum-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shardeum-conventions.yml
- group: design
  href: https://artifacts.apis.io/shardeum/conventions/shardeum-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shardeum-conventions.yml
- group: start
  href: https://artifacts.apis.io/shardeum/sandbox/shardeum-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shardeum-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shardeum/lifecycle/shardeum-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shardeum-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shardeum/conformance/shardeum-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shardeum-conformance.yml
- group: other
  href: https://artifacts.apis.io/shardeum/hosts/shardeum-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shardeum-hosts.yml
- group: build
  href: https://artifacts.apis.io/shardeum/integrations/shardeum-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shardeum-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shardeum/vendors/shardeum-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shardeum-vendors.yml
- group: build
  href: https://artifacts.apis.io/shardeum/packages/shardeum-packages.yml
  title: ''
  type: SDKs
  url: packages/shardeum-packages.yml
- group: build
  href: https://artifacts.apis.io/shardeum/packages/shardeum-packages.yml
  title: ''
  type: Packages
  url: packages/shardeum-packages.yml
- group: auth
  href: https://artifacts.apis.io/shardeum/security/shardeum-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shardeum-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shardeum.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shardeum.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shardeum.org/docs/developer
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shardeum.org/docs/overview/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shardeum.org/docs/developer/testnet-quickstart
- group: company
  title: ''
  type: Blog
  url: https://shardeum.org/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://shardeum.org/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shardeum
- group: operate
  title: ''
  type: Support
  url: https://shardeum.org/faq/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/shardeum
- group: other
  title: ''
  type: X
  url: https://x.com/shardeum
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shardeum
- group: other
  title: ''
  type: Explorer
  url: https://explorer.shardeum.org/
- group: other
  title: ''
  type: Whitepaper
  url: https://shardeum.org/Shardeum_Whitepaper.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shardeum.org/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shardeum.org/privacy/
created: '2026-12-21'
description: Shardeum is an EVM-compatible Layer 1 blockchain, developed under the Shardeum Foundation, positioned for real-world asset and rights tokenization with low, predictable fees, fast settlement and dynamic state sharding for linear scalability. Developers interact with the network through public EVM JSON-RPC endpoints and a block explorer, deploy Solidity smart contracts with standard Ethereum tooling, and can run validator nodes; the native token is SHM.
image: https://shardeum.nyc3.cdn.digitaloceanspaces.com/shardeum/2026/08/MRi-Shardeums-Revamped-Positioning.png
layout: provider
modified: '2026-12-24'
name: Shardeum
nav: Providers
network: true
overview: 'Shardeum is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Layer 1, EVM, and Smart Contracts.


  Shardeum''s developer surface includes CLI, changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, and 23 more developer resources.'
plans:
- name: Shardeum Plans Pricing
  plan_count: 0
  slug: shardeum-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 3
  name: Shardeum Rate Limits
  slug: shardeum-rate-limits
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 31.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.35
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 58.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shardeum Authentication
  slug: shardeum-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Shardeum Domain Security
  slug: shardeum-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shardeum
tags:
- Company
- Blockchain
- Layer 1
- EVM
- Smart Contracts
- Tokenization
- Real World Assets
- JSON-RPC
- Web3
website: https://shardeum.org
---
