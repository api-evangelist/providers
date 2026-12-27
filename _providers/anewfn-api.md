---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: aNewFN Agentic Access
  operation_count: 35
  slug: anewfn-api-agentic-access
  summary_line: 35 operations · 10 acting
api_count: 1
apis:
- baseURL: https://market-data.anewfn.com
  baseurl_source: declared
  description: Read-only market data over HTTP for aNewFN account holders, covering markets and trading sessions, quotes, trades, Level 2 order books, intraday series and OHLCV bars, toplists, symbol, issuer and ins
  name: aNewFN Market Data API
  slug: anewfn-market-data-api
- description: 'Remote MCP server that lets ChatGPT, Claude or another MCP host read the same prices, bars, news and rankings as the HTTP API after the user signs in to aNewFN and approves access through OAuth. Tool '
  name: aNewFN Market Data MCP
  slug: anewfn-market-data-mcp
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/anewfn-api/agentic-access/anewfn-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/anewfn-api-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/anewfn-api/rate-limits/anewfn-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anewfn-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/anewfn-api/plans/anewfn-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anewfn-api-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anewfn-api/rules/anewfn-api-rules.yml
  title: ''
  type: Spectral
  url: rules/anewfn-api-rules.yml
- group: design
  href: https://artifacts.apis.io/anewfn-api/vocabulary/anewfn-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anewfn-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anewfn-api/errors/anewfn-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anewfn-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anewfn-api/conformance/anewfn-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anewfn-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anewfn-api/mcp/anewfn-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anewfn-api-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anewfn-api/authentication/anewfn-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anewfn-api-authentication.yml
- group: agent
  href: https://artifacts.apis.io/anewfn-api/llms/anewfn-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anewfn-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/anewfn-api/well-known/anewfn-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anewfn-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/anewfn-api/hosts/anewfn-api-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anewfn-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/anewfn-api/vendors/anewfn-api-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/anewfn-api-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anewfn.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://anewfn.com/help
- group: start
  title: ''
  type: SignUp
  url: https://anewfn.com/register?reg_source=front_image
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anewfn.com/privacy
- group: auth
  href: https://artifacts.apis.io/anewfn-api/security/anewfn-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anewfn-api-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anewfn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://anewfn.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://anewfn.com/api/docs.md
- group: commercial
  title: ''
  type: Pricing
  url: https://anewfn.com/api/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://anewfn.com/help/api
created: '2026-12-14'
description: aNewFN provides free real-time share prices, Level 2 order books, charts, news, watchlists, and portfolio tracking for private investors. It offers market data for London Stock Exchange, US exchanges, forex, gold, precious metals, and Bitcoin, without brokerage services or financial advice. The site includes API documentation, a knowledge base, and video tutorials to help users get started with its free data services.
image: https://anewfn.com/images/clem-knowledge-base.jpg
layout: provider
mcp_servers:
- description: Remote MCP server giving MCP hosts (ChatGPT, Claude and others) the same prices, bars, news and rankings as the HTTP API. The host opens aNewFN sign-in and the user approves access; no API key is past
  name: aNewFN Market Data MCP
  slug: anewfn-market-data-mcp
modified: '2026-12-21'
name: aNewFN
nav: Providers
network: true
overview: 'aNewFN publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Market Data API, and 1 more. Tagged areas include Company, Finance, Market Data, Real-Time, and Free.


  The aNewFN catalog on APIs.io includes 1 Spectral governance ruleset.


  aNewFN''s developer surface includes authentication, support, signup flow, documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: aNewFN Plans Pricing
  plan_count: 1
  slug: anewfn-api-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: aNewFN Rate Limits
  slug: anewfn-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: aNewFN API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: anewfn-api-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.85
  coverage:
    artifact_dirs: 18
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 33.6
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: aNewFN Authentication
  slug: anewfn-api-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: aNewFN Domain Security
  slug: anewfn-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anewfn-api
tags:
- Company
- Finance
- Market Data
- Real-Time
- Free
website: https://anewfn.com/
---
