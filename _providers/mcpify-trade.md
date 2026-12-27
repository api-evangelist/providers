---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mcpify-trade/llms/mcpify-trade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpify-trade-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcpify-trade/well-known/mcpify-trade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcpify-trade-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcpify-trade/hosts/mcpify-trade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpify-trade-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpify-trade/vendors/mcpify-trade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpify-trade-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcpify.trade/terms
- group: auth
  title: ''
  type: Security
  url: https://mcpify.trade/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpify.trade/privacy
- group: auth
  href: https://artifacts.apis.io/mcpify-trade/security/mcpify-trade-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcpify-trade-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcpify-trade/security/mcpify-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpify-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpify.trade/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://mcpify.trade/
  reason: no-developer-program
  state: none
created: '2026-11-18'
description: MCPify provides a non-custodial trading terminal for Hyperliquid perpetual contracts. Users can trade on-chain leveraged positions directly from their wallets, with AI assistants like Claude or ChatGPT optionally managing trades. Funding is supported via Binance, Arbitrum, or Solana, ensuring balances remain under user control. The platform emphasizes security, transparency, and seamless integration with decentralized finance ecosystems.
image: https://mcpify.trade/og.jpg
layout: provider
modified: '2026-11-18'
name: MCPify
nav: Providers
network: true
overview: MCPify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, DeFi, Artificial Intelligence, and Non-custodial.
random_paper: 21
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 20.6
      score: 25.2
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpify-trade/mcpify-trade-2026-12-08T230443.png
security:
- kind: domain-security
  name: MCPify Domain Security
  slug: mcpify-trade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MCPify Vulnerability Disclosure
  slug: mcpify-trade-vulnerability-disclosure
  summary_line: no policy recorded
slug: mcpify-trade
tags:
- Company
- Trading
- DeFi
- Artificial Intelligence
- Non-custodial
website: https://mcpify.trade/
---
