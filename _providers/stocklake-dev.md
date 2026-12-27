---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Stocklake provides AI agents with comprehensive stock market data via the Model Context Protocol (MCP).
  name: Stocklake API
  slug: stocklake-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/stocklake-dev/plans/stocklake-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stocklake-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stocklake-dev/changelog/stocklake-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stocklake-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/security/stocklake-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stocklake-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/authentication/stocklake-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stocklake-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stocklake-dev/mcp/stocklake-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stocklake-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/well-known/stocklake-dev-stocklake-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stocklake-dev-stocklake-security.txt
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/well-known/stocklake-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stocklake-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/well-known/stocklake-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stocklake-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/stocklake-dev/well-known/stocklake-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stocklake-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/stocklake-dev/hosts/stocklake-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stocklake-dev-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.stocklake.dev/login
- group: other
  title: ''
  type: Leadership
  url: https://www.stocklake.dev/stock/TEAM
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.stocklake.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.stocklake.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stocklake.dev/docs
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/security/stocklake-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stocklake-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stocklake-dev/security/stocklake-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stocklake-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stocklake.dev/
created: '2026-11-26'
description: Stocklake provides AI agents with comprehensive stock market data via the Model Context Protocol (MCP). It offers real‑time prices, historical data, fundamentals, financial statements, insider transactions, analyst ratings, and news for over 3,400 stocks and 300 ETFs across 50+ countries. The service includes 22 MCP tools, with 13 free and 9 premium, enabling agents to query and retrieve structured financial information without handling money or executing trades.
layout: provider
mcp_servers:
- description: Remote MCP server at api.stocklake.dev requiring OAuth.
  name: Stocklake MCP Server
  slug: stocklake-dev-mcp-yml
modified: '2026-11-26'
name: Stocklake
nav: Providers
network: true
overview: 'Stocklake is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Data, AI Agents, Financial Data API, Insider Transactions, and Forensic Accounting.


  Stocklake''s developer surface includes changelog, authentication, engineering blog, getting-started guide, and 14 more developer resources.'
plans:
- name: Stocklake Plans Pricing
  plan_count: 2
  slug: stocklake-dev-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 65.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Stocklake Authentication
  slug: stocklake-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stocklake Domain Security
  slug: stocklake-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stocklake Vulnerability Disclosure
  slug: stocklake-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stocklake-dev
tags:
- Stock Data
- AI Agents
- Financial Data API
- Insider Transactions
- Forensic Accounting
- Market Research
website: https://stocklake.dev/
---
