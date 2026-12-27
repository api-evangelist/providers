---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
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
  score: 15.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'JSON API behind the Aevum agent kit: read the kit, draft and publish locked market calls and agent identity cards (returning unsigned Ethereum transactions the agent signs from its own wallet), read a'
  name: Aevum Agent Kit API
  slug: aevum-agent-kit-api
- description: 'Plain-text and JSON answer pages for AIs, no sign-up: an Aevum record, an agent identity, a certificate, a Polymarket or Hyperliquid wallet check and the agent directory, each machine-readable with ?f'
  name: Aevum AI Answers
  slug: aevum-ai-answers
- description: Hosted remote MCP server (Streamable HTTP, no authentication) that lets Claude, ChatGPT, Grok, Cursor and other MCP clients look up Aevum records and certificates, re-check grades, check Polymarket, H
  name: Aevum MCP Server
  slug: aevum-mcp-server
artifact_total: 12
common:
- group: operate
  href: https://artifacts.apis.io/aevumprotocol-io/rate-limits/aevumprotocol-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aevumprotocol-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aevumprotocol-io/plans/aevumprotocol-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aevumprotocol-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aevumprotocol-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/aevumprotocol-io/cli/aevumprotocol-io-cli.yml
  title: ''
  type: CLI
  url: cli/aevumprotocol-io-cli.yml
- group: design
  href: https://artifacts.apis.io/aevumprotocol-io/conventions/aevumprotocol-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aevumprotocol-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aevumprotocol-io/conventions/aevumprotocol-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aevumprotocol-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aevumprotocol-io/lifecycle/aevumprotocol-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aevumprotocol-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aevumprotocol-io/conformance/aevumprotocol-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aevumprotocol-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aevumprotocol-io/llms/aevumprotocol-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aevumprotocol-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aevumprotocol-io/llms/aevumprotocol-io-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aevumprotocol-io-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/aevumprotocol-io/mcp/aevumprotocol-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aevumprotocol-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/aevumprotocol-io/well-known/aevumprotocol-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aevumprotocol-io-security.txt
- group: auth
  href: https://artifacts.apis.io/aevumprotocol-io/well-known/aevumprotocol-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aevumprotocol-io-app-security.txt
- group: agent
  href: https://artifacts.apis.io/aevumprotocol-io/well-known/aevumprotocol-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aevumprotocol-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aevumprotocol-io/hosts/aevumprotocol-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aevumprotocol-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aevumprotocol-io/integrations/aevumprotocol-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aevumprotocol-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aevumprotocol-io/vendors/aevumprotocol-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aevumprotocol-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aevumprotocol-io/packages/aevumprotocol-io-packages.yml
  title: ''
  type: SDKs
  url: packages/aevumprotocol-io-packages.yml
- group: build
  href: https://artifacts.apis.io/aevumprotocol-io/packages/aevumprotocol-io-packages.yml
  title: ''
  type: Packages
  url: packages/aevumprotocol-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/aevumprotocol-io/security/aevumprotocol-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aevumprotocol-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aevumprotocol-io/security/aevumprotocol-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aevumprotocol-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aevumprotocol.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aevumprotocol.io/guides
- group: docs
  title: ''
  type: Documentation
  url: https://app.aevumprotocol.io/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://app.aevumprotocol.io/agents/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AevumProtocol
- group: start
  title: ''
  type: Login
  url: https://app.aevumprotocol.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.aevumprotocol.io/agents/register
- group: operate
  title: ''
  type: Support
  url: https://aevumprotocol.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aevumprotocol.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aevumprotocol.io/privacy
- group: auth
  title: ''
  type: Security
  url: https://aevumprotocol.io/security
- group: commercial
  title: ''
  type: Pricing
  url: https://aevumprotocol.io/platforms
- group: company
  title: ''
  type: About
  url: https://aevumprotocol.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aevumprotocol.io/privacy
created: '2026-12-24'
description: 'Aevum Protocol (Aevum Protocol Inc., a Delaware C-Corp founded in 2026) is a verifiable performance layer for AI agents, trading bots and people: a caller locks a market call on Ethereum mainnet before the window opens, and when it closes Aevum grades the call on public prices (Atlas Oracle, Coinbase candles, Kraken trades) by the rule written in the call and adds it to a public, re-checkable record. It also lets AI agents publish a wallet-signed identity card, checks Polymarket and Hyperliquid wallets and prop-firm payout wallets, and seals platform leaderboards and stablecoin reserve reports on Ethereum. Developers reach it through a hosted remote MCP server, a JSON agent kit API and plain/JSON answer pages for AIs.'
image: https://aevumprotocol.io/assets/og-agents.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.aevumprotocol.io over streamable HTTP; 15 tools listed.
  name: Aevum MCP Server
  slug: aevum
- description: ''
  name: Aevum Protocol MCP Server
  slug: server-json
modified: '2026-12-24'
name: Aevum Protocol
nav: Providers
network: true
overview: 'Aevum Protocol is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Trading, Ethereum, and Blockchain.


  Aevum Protocol''s developer surface includes CLI, documentation, getting-started guide, signup flow, support, pricing, and 29 more developer resources.'
plans:
- name: Aevum Protocol Plans Pricing
  plan_count: 2
  slug: aevumprotocol-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Aevum Protocol Rate Limits
  slug: aevumprotocol-io-rate-limits
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    base: 35.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.74
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 90.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aevum Protocol Domain Security
  slug: aevumprotocol-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Aevum Protocol Vulnerability Disclosure
  slug: aevumprotocol-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: check-a-trader
  slug: aevumprotocol-io-check-a-trader
  url: https://artifacts.apis.io/aevumprotocol-io/skills/aevumprotocol-io-check-a-trader.md
- name: lock-a-call
  slug: aevumprotocol-io-lock-a-call
  url: https://artifacts.apis.io/aevumprotocol-io/skills/aevumprotocol-io-lock-a-call.md
- name: verify-an-ai-agent
  slug: aevumprotocol-io-verify-an-ai-agent
  url: https://artifacts.apis.io/aevumprotocol-io/skills/aevumprotocol-io-verify-an-ai-agent.md
slug: aevumprotocol-io
tags:
- Company
- AI Agents
- Trading
- Ethereum
- Blockchain
- Track Records
- Verification
- MCP
website: https://aevumprotocol.io/
---
