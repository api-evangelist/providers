---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Polycool Agentic Access
  operation_count: 10
  slug: polycoolapp-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Arbitrage API from Polycool, for arbitrage.
  name: Polycool Arbitrage API
  slug: polycoolapp-com-arbitrage-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Brief API from Polycool, for brief.
  name: Polycool Brief API
  slug: polycoolapp-com-brief-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Leaderboard API from Polycool, for leaderboard.
  name: Polycool Leaderboard API
  slug: polycoolapp-com-leaderboard-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Smart Money API from Polycool, for smart money.
  name: Polycool Smart Money API
  slug: polycoolapp-com-smart-money-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Stats API from Polycool, for stats.
  name: Polycool Stats API
  slug: polycoolapp-com-stats-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Top Traders API from Polycool, for top traders.
  name: Polycool Top Traders API
  slug: polycoolapp-com-top-traders-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Traders API from Polycool, for traders.
  name: Polycool Traders API
  slug: polycoolapp-com-traders-api
- baseURL: https://polycoolapp.com/api/v1
  baseurl_source: declared
  description: The Whale Trades API from Polycool, for whale trades.
  name: Polycool Whale Trades API
  slug: polycoolapp-com-whale-trades-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/polycoolapp-com/agentic-access/polycoolapp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polycoolapp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/polycoolapp-com/plans/polycoolapp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polycoolapp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polycoolapp-com/rules/polycoolapp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/polycoolapp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/polycoolapp-com/errors/polycoolapp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/polycoolapp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/polycoolapp-com/conformance/polycoolapp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polycoolapp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polycoolapp-com/llms/polycoolapp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polycoolapp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/polycoolapp-com/a2a/polycoolapp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/polycoolapp-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/polycoolapp-com/mcp/polycoolapp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polycoolapp-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/polycoolapp-com/well-known/polycoolapp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polycoolapp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/polycoolapp-com/hosts/polycoolapp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polycoolapp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/polycoolapp-com/vendors/polycoolapp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polycoolapp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polycoolapp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polycoolapp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://polycoolapp.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://polycoolapp.com/features/news
- group: company
  title: ''
  type: Blog
  url: https://polycoolapp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://polycoolapp.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/polycoolapp-com/security/polycoolapp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polycoolapp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polycoolapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://polycoolapp.com/polymarket-mcp
- group: agent
  title: ''
  type: llms
  url: https://polycoolapp.com/llms.txt
created: '2026-12-07'
description: Polycool provides a mobile app for trading on Polymarket across iOS, Android, and Telegram. It offers real‑time trader alerts, copy‑trading of top wallets, and a read‑only REST API (MCP server) without requiring an API key. The service is non‑custodial, giving users direct control over their positions while aggregating market data and leaderboards.
image: https://polycoolapp.com/og-image-v2.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at polycoolapp.com.
  name: Polycool MCP Server
  slug: polycoolapp-com-mcp-yml
modified: '2026-12-07'
name: Polycool
nav: Providers
network: true
overview: 'Polycool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Arbitrage API, Brief API, Leaderboard API, and 5 more. Tagged areas include Company, Trading, Mobile App, and Polymarket.


  The Polycool catalog on APIs.io includes 1 Spectral governance ruleset.


  Polycool''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Polycool Plans Pricing
  plan_count: 1
  slug: polycoolapp-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Polycool API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: polycoolapp-com-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.25
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Polycool Domain Security
  slug: polycoolapp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polycoolapp-com
tags:
- Company
- Trading
- Mobile App
- Polymarket
website: https://polycoolapp.com
---
