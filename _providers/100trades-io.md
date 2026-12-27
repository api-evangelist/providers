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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only remote MCP connector (streamable HTTP, OAuth 2.0) that lets an AI assistant such as Claude or ChatGPT read a 100Trades user's accounts, closed trades with fills, stops and R results, notes a
  name: 100Trades MCP Server
  slug: 100trades-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/100trades-io/mcp/100trades-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/100trades-io-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/100trades-io/plans/100trades-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/100trades-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/100trades-io/conventions/100trades-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/100trades-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/100trades-io/authentication/100trades-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/100trades-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/100trades-io/llms/100trades-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/100trades-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/100trades-io/well-known/100trades-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/100trades-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/100trades-io/hosts/100trades-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/100trades-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/100trades-io/integrations/100trades-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/100trades-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/100trades-io/security/100trades-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/100trades-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://100trades.io/
- group: docs
  title: ''
  type: Documentation
  url: https://100trades.io/#/about
- group: company
  title: ''
  type: Blog
  url: https://100trades.io/articles/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://100trades.io/#/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://100trades.io/#/privacy
- group: start
  title: ''
  type: SignUp
  url: https://100trades.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://100trades.io/#/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://100trades.io/#/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://100trades.io/#/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://100trades.io/mcp
  - status: 200
    url: https://100trades.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 100Trades is a trading platform for prop-firm traders, run by 100trades.io ApS (Denmark). Traders connect a prop firm account through cTrader and trade it with risk-based position sizing, a stop on every order and a live check of the firm's daily-loss and maximum-drawdown limits, or practise free in a simulator on real historical market days. Every trade is kept for journaling and analytics, and a read-only remote MCP connector (OAuth) lets Claude or ChatGPT read a user's trading record and analytics.
image: https://100trades.io/og-image.png
layout: provider
mcp_servers:
- description: 'Read your 100Trades day-trading simulator record: trades, R, stops, notes and analytics.'
  name: 100Trades MCP server
  slug: io-100trades-trading-record
modified: '2026-12-24'
name: 100Trades
nav: Providers
network: true
overview: '100Trades is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Prop Trading, Fintech, and Analytics.


  100Trades'' developer surface includes authentication, documentation, engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: 100Trades Plans Pricing
  plan_count: 2
  slug: 100trades-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: 100Trades Rate Limits
  slug: 100trades-io-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 20.6
      score: 30.2
      weight: 0.15
    base: 21.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: 100Trades Authentication
  slug: 100trades-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: 100Trades Domain Security
  slug: 100trades-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: 100trades-io
tags:
- Company
- Trading
- Prop Trading
- Fintech
- Analytics
- MCP
- Risk Management
- Simulation
website: https://100trades.io/
---
