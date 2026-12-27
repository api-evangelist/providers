---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Local stdio Model Context Protocol server published on npm as @cryptoslip/mcp. It provisions an agent with a bounded CryptoSLIP pocket-funds URL instead of a wallet private key, enforces per-call, dai
  name: CryptoSLIP PocketSlip MCP
  slug: cryptoslip-pocketslip-mcp
- description: Public read-only HTTP endpoints on naraprotocol.io, documented in the project's llms.txt, that return the live on-chain NARA token supply breakdown as JSON, the circulating and total supply as plain d
  name: NARA Supply and Quote API
  slug: supply-and-quote-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/naraprotocol-io/conformance/naraprotocol-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naraprotocol-io-conformance.yml
- group: operate
  href: https://artifacts.apis.io/naraprotocol-io/rate-limits/naraprotocol-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/naraprotocol-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/naraprotocol-io/plans/naraprotocol-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naraprotocol-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/naraprotocol-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/naraprotocol-io/changelog/naraprotocol-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/naraprotocol-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/naraprotocol-io/conventions/naraprotocol-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/naraprotocol-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/naraprotocol-io/conventions/naraprotocol-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naraprotocol-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/NARAProtocol/nara_protocol/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/naraprotocol-io/llms/naraprotocol-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naraprotocol-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/naraprotocol-io/mcp/naraprotocol-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/naraprotocol-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/naraprotocol-io/well-known/naraprotocol-io-slip-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/naraprotocol-io-slip-security.txt
- group: auth
  href: https://artifacts.apis.io/naraprotocol-io/well-known/naraprotocol-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/naraprotocol-io-security.txt
- group: agent
  href: https://artifacts.apis.io/naraprotocol-io/well-known/naraprotocol-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/naraprotocol-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/naraprotocol-io/hosts/naraprotocol-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/naraprotocol-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/naraprotocol-io/integrations/naraprotocol-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/naraprotocol-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/naraprotocol-io/vendors/naraprotocol-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/naraprotocol-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/naraprotocol-io/packages/naraprotocol-io-packages.yml
  title: ''
  type: SDKs
  url: packages/naraprotocol-io-packages.yml
- group: build
  href: https://artifacts.apis.io/naraprotocol-io/packages/naraprotocol-io-packages.yml
  title: ''
  type: Packages
  url: packages/naraprotocol-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/naraprotocol-io/security/naraprotocol-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/naraprotocol-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/naraprotocol-io/security/naraprotocol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naraprotocol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naraprotocol.io/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/NARAProtocol/nara_protocol
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NARAProtocol
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/NARAProtocol/cryptoslip-sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naraprotocol.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naraprotocol.io/terms
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://naraprotocol.io/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://naraprotocol.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://naraprotocol.io/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/NARA_protocol
- group: operate
  title: ''
  type: Community
  url: https://t.me/NARAProtocol
- group: other
  title: ''
  type: X-Farcaster
  url: https://farcaster.xyz/naraprotocol
- group: other
  title: ''
  type: X-WebApp
  url: https://slip.naraprotocol.io/
created: '2026-12-25'
description: NARA Protocol is an open-source, non-custodial DeFi and bearer-payment ecosystem deployed on Base Mainnet (chain 8453), published by the NARA Protocol & CryptoSLIP Open-Source Contributors. Its CryptoSLIP product turns USDC, cbBTC, ETH or NARA into asset-backed payment links (slips) that can be sent in any chat app and claimed gaslessly, and the CryptoSLIP PocketSlip MCP server (@cryptoslip/mcp, a local stdio server listed in the official MCP Registry as io.github.NARAProtocol/cryptoslip) lets AI agents pay HTTP 402 endpoints, send human bounties, run batch payouts and verify payment receipts under a bounded spend policy. The project also documents public read-only JSON endpoints for live NARA token supply and Uniswap v4 quote data on naraprotocol.io.
image: https://naraprotocol.io/cards/nara-og-main.jpg?v=20261103
layout: provider
mcp_servers:
- description: Non-custodial Base (8453) PocketSlip settlement, Multicall3 payouts & HTTP 402 MCP for AI agents.
  name: io.github.NARAProtocol/cryptoslip
  slug: io-github-naraprotocol-cryptoslip
modified: '2026-12-25'
name: NARA Protocol
nav: Providers
network: true
overview: 'NARA Protocol is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Payments, and Base.


  NARA Protocol''s developer surface includes changelog, documentation, and 31 more developer resources.'
plans:
- name: NARA Protocol Plans Pricing
  plan_count: 1
  slug: naraprotocol-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: NARA Protocol Rate Limits
  slug: naraprotocol-io-rate-limits
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 19.5
      score: 34.4
      weight: 0.15
    base: 29.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.3
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NARA Protocol Domain Security
  slug: naraprotocol-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NARA Protocol Vulnerability Disclosure
  slug: naraprotocol-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: cryptoslip-pocket-slip
  slug: naraprotocol-io-cryptoslip-pocket-slip
  url: https://artifacts.apis.io/naraprotocol-io/skills/naraprotocol-io-cryptoslip-pocket-slip.md
slug: naraprotocol-io
tags:
- Company
- Cryptocurrency
- DeFi
- Payments
- Base
- Stablecoins
- MCP
- AI Agents
- x402
- Blockchain
website: https://naraprotocol.io/
---
