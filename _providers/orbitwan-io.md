---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Free, keyless, read-only remote MCP server over streamable HTTP giving AI agents live Wanchain data from OrbitWan''s own node and index: chain status, addresses, transactions, tokens, verified contract'
  name: OrbitWan MCP Server
  slug: orbitwan-mcp-server
- description: 'Premium bulk Wanchain datasets served as web routes under orbitwan.io/idx: cross-chain transfer history, economics series, token supplies and the address tags export. Unpaid calls answer HTTP 402 with'
  name: OrbitPay Premium Data API
  slug: orbitpay-premium-data
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/orbitwan-io/integrations/orbitwan-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orbitwan-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/orbitwan-io/rate-limits/orbitwan-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orbitwan-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orbitwan-io/plans/orbitwan-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbitwan-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/orbitwan-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orbitwan-io/conventions/orbitwan-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orbitwan-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orbitwan-io/authentication/orbitwan-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbitwan-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/orbitwan-io/lifecycle/orbitwan-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orbitwan-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orbitwan-io/errors/orbitwan-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbitwan-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orbitwan-io/conformance/orbitwan-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbitwan-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbitwan-io/llms/orbitwan-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitwan-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbitwan-io/llms/orbitwan-io-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitwan-io-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbitwan-io/mcp/orbitwan-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orbitwan-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/orbitwan-io/hosts/orbitwan-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orbitwan-io-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orbitwan.io/
- group: company
  title: ''
  type: Website
  url: https://orbitwan.io/
- group: auth
  href: https://artifacts.apis.io/orbitwan-io/security/orbitwan-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitwan-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orbitwan.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OrbitWan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.orbitwan.io/about/privacy/
- group: operate
  title: ''
  type: Support
  url: https://docs.orbitwan.io/about/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.orbitwan.io/developers/orbitpay/
created: '2026-12-25'
description: OrbitWan is an independent Wanchain blockchain explorer run on its own archive node and indexer, covering addresses, transactions, tokens, blocks, validators, verified contracts, cross-chain bridge activity, bridge solvency, staking, DeFi and governance. For AI agents it runs a free, keyless, read-only remote MCP server listed in the official MCP Registry as io.orbitwan/orbitwan, publishes open agent skills for Wanchain tasks, and sells premium bulk datasets through OrbitPay, paid per request with x402 in USDC on Base or with prepaid on-chain credit authorized by an EIP-191 wallet signature. It also operates Wanchain dapps including xWAN Express, xLend and xOTC.
image: https://orbitwan.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.orbitwan.io over streamable HTTP; 41 tools listed.
  name: OrbitWan MCP Server
  slug: orbitwan
modified: '2026-12-25'
name: OrbitWan
nav: Providers
network: true
overview: 'OrbitWan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Wanchain, Block Explorer, and Cross-Chain.


  OrbitWan''s developer surface includes authentication, documentation, support, pricing, and 17 more developer resources.'
plans:
- name: OrbitWan Plans Pricing
  plan_count: 2
  slug: orbitwan-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: OrbitWan Rate Limits
  slug: orbitwan-io-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 27.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OrbitWan Authentication
  slug: orbitwan-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: OrbitWan Domain Security
  slug: orbitwan-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: wanchain-bridge-to-earn
  slug: orbitwan-io-wanchain-bridge-to-earn
  url: https://artifacts.apis.io/orbitwan-io/skills/orbitwan-io-wanchain-bridge-to-earn.md
- name: wanchain-xwan-express
  slug: orbitwan-io-wanchain-xwan-express
  url: https://artifacts.apis.io/orbitwan-io/skills/orbitwan-io-wanchain-xwan-express.md
slug: orbitwan-io
tags:
- Company
- Blockchain
- Wanchain
- Block Explorer
- Cross-Chain
- MCP
- x402
- Web3
- Cryptocurrency
website: https://orbitwan.io/
---
