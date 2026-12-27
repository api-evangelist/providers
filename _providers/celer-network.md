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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public gRPC-Web / REST gateway (sgn.gateway.v1.Web) for the cBridge cross-chain bridge: chain and token discovery, transfer fee estimation, transfer status, transfer history, and signed liquidity with'
  name: cBridge Gateway API
  slug: cbridge-gateway-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.celer.network/feed/
- group: company
  title: ''
  type: Website
  url: https://www.celer.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cbridge-docs.celer.network/developer/cbridge-sdk
- group: docs
  title: ''
  type: Documentation
  url: https://cbridge-docs.celer.network/developer/cbridge-sdk
- group: docs
  title: ''
  type: APIReference
  url: https://cbridge-docs.celer.network/developer/cbridge-sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/celer-network
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/Trhab5w
- group: other
  href: https://artifacts.apis.io/celer-network/grpc/celer-network-gateway.proto
  title: ''
  type: Protobuf
  url: grpc/celer-network-gateway.proto
- group: build
  href: https://artifacts.apis.io/celer-network/packages/celer-network-packages.yml
  title: ''
  type: Packages
  url: packages/celer-network-packages.yml
- group: build
  href: https://artifacts.apis.io/celer-network/packages/celer-network-packages.yml
  title: ''
  type: SDKs
  url: packages/celer-network-packages.yml
- group: agent
  href: https://artifacts.apis.io/celer-network/mcp/celer-network-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/celer-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/celer-network/llms/celer-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/celer-network-llms.txt
- group: design
  href: https://artifacts.apis.io/celer-network/errors/celer-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/celer-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/celer-network/conventions/celer-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/celer-network-conventions.yml
- group: auth
  href: https://artifacts.apis.io/celer-network/authentication/celer-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/celer-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/celer-network/conformance/celer-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/celer-network-conformance.yml
- group: design
  href: https://artifacts.apis.io/celer-network/lifecycle/celer-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/celer-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/celer-network/data-model/celer-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/celer-network-data-model.yml
- group: auth
  href: https://artifacts.apis.io/celer-network/security/celer-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/celer-network-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/celer-network/security/celer-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/celer-network-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://immunefi.com/bounty/celer/
- group: agent
  href: https://artifacts.apis.io/celer-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/celer-network/x402-polymarket-agentpay-buyer
created: '2026-07-17'
description: Celer Network is a blockchain interoperability protocol that enables seamless cross-chain experiences for dApps, assets, and users. Its flagship cBridge is a decentralized cross-chain asset bridge supporting 40+ blockchains with over $14B in cumulative transfer volume, and Celer IM (Inter-chain Messaging) is a framework for building multi-blockchain applications with efficient liquidity, coherent logic, and shared state. For developers, the cBridge gateway exposes a public gRPC-Web / REST API (sgn.gateway.v1.Web) for discovering supported chains and tokens, estimating cross-chain transfer fees, tracking transfer status, and withdrawing liquidity. Celer was surfaced as a portfolio company of Pantera Capital.
image: https://www.celer.network/favicon.ico
layout: provider
modified: '2026-10-06'
name: Celer Network
nav: Providers
network: true
overview: 'Celer Network is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Interoperability, and Cross-Chain.


  Celer Network''s developer surface includes documentation, API reference, support, authentication, and 19 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 26.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 28.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/celer-network/celer-network-2026-07-25T204846.png
security:
- kind: authentication
  name: Celer Network Authentication
  slug: celer-network-authentication
  summary_line: none/signature · 2 schemes
- kind: domain-security
  name: Celer Network Domain Security
  slug: celer-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Celer Network Vulnerability Disclosure
  slug: celer-network-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: Estimate and track a cBridge cross-chain transfer
  slug: celer-network-cross-chain-transfer
  url: https://artifacts.apis.io/celer-network/skills/celer-network-cross-chain-transfer.md
slug: celer-network
tags:
- Company
- Cryptocurrency
- Blockchain
- Interoperability
- Cross-Chain
- Bridge
- DeFi
- Web3
website: https://www.celer.network/
---
