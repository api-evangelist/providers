---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    auth_clarity: false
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ethosx/plans/ethosx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ethosx-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ethosx/mcp/ethosx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ethosx-mcp.yml
- group: other
  href: https://artifacts.apis.io/ethosx/hosts/ethosx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ethosx-hosts.yml
- group: build
  href: https://artifacts.apis.io/ethosx/integrations/ethosx-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ethosx-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ethosx/vendors/ethosx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ethosx-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.ethosx.finance/
- group: auth
  href: https://artifacts.apis.io/ethosx/security/ethosx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ethosx-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ethosx.finance/get-started/
- group: docs
  title: ''
  type: Documentation
  url: https://ethosx.gitbook.io/ethosx-kanalabs-operps
- group: operate
  title: ''
  type: Support
  url: https://ethosx.finance/contact-us/
- group: company
  title: ''
  type: Newsroom
  url: https://ethosx.finance/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.ethosx.finance/team/
- group: other
  title: ''
  type: X
  url: https://x.com/ethosx_finance
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/rseKBcHRg6
created: '2026-12-15'
description: EthosX (EthosX Finance) is a Y Combinator-backed decentralized derivatives trading platform that lets traders trade options and perpetuals without centralised exchanges, clearing houses, depositories or banks. Its flagship product, OPerps, offers perpetual options with no expiration constraints, built with Kana Labs and supported by on-chain clearing, liquidation protection and analytics. The site publishes a getting-started guide and GitBook documentation for OPerps; no public developer API is advertised.
image: https://www.ethosx.finance/wp-content/uploads/2024/08/Full_Logo.svg
layout: provider
mcp_servers:
- description: Documentation-search MCP server for the EthosX-KanaLabs OPerps GitBook docs, advertised by the provider's own llms.txt ("Agents can also search and read this documentation through its MCP server"). It
  name: EthosX-KanaLabs OPerps Docs MCP Server
  slug: ethosx-kanalabs-operps-docs-mcp-server
modified: '2026-12-15'
name: EthosX
nav: Providers
network: true
overview: 'EthosX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decentralized Finance, Derivatives, Options, and Perpetual Futures.


  EthosX''s developer surface includes getting-started guide, documentation, support, and 11 more developer resources.'
plans:
- name: EthosX Plans Pricing
  plan_count: 1
  slug: ethosx-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: EthosX Rate Limits
  slug: ethosx-rate-limits
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 20.6
      score: 7.9
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EthosX Domain Security
  slug: ethosx-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ethosx
tags:
- Company
- Decentralized Finance
- Derivatives
- Options
- Perpetual Futures
- Web3
- Crypto Trading
website: https://www.ethosx.finance/
---
