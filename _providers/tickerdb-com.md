---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TickerDB Agentic Access
  operation_count: 23
  slug: tickerdb-com-agentic-access
  summary_line: 23 operations
api_count: 1
apis:
- baseURL: https://api.tickerdb.com
  baseurl_source: declared
  description: The X402 API from TickerDB — 23 operation(s) for x402.
  name: TickerDB X402 API
  slug: tickerdb-com-x402-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/tickerdb-com/capabilities/tickerdb-com-capability-edges.yml
  title: TickerDB Business Capability Map
  type: CapabilityMap
  url: capabilities/tickerdb-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickerdb-com/agentic-access/tickerdb-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickerdb-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tickerdb-com/rate-limits/tickerdb-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tickerdb-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tickerdb-com/plans/tickerdb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tickerdb-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tickerdb-com/rules/tickerdb-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tickerdb-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/tickerdb-com/authentication/tickerdb-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickerdb-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tickerdb-com/errors/tickerdb-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickerdb-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickerdb-com/conformance/tickerdb-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickerdb-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickerdb-com/llms/tickerdb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickerdb-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tickerdb-com/hosts/tickerdb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickerdb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickerdb-com/vendors/tickerdb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickerdb-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/tickerdb-com/packages/tickerdb-com-packages.yml
  title: ''
  type: SDKs
  url: packages/tickerdb-com-packages.yml
- group: build
  href: https://artifacts.apis.io/tickerdb-com/packages/tickerdb-com-packages.yml
  title: ''
  type: Packages
  url: packages/tickerdb-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickerdb.com/terms
- group: operate
  title: ''
  type: Support
  url: https://tickerdb.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickerdb.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tickerdb.com/pricing
- group: start
  title: ''
  type: Login
  url: https://tickerdb.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tickerdb
- group: docs
  title: ''
  type: Documentation
  url: https://tickerdb.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://tickerdb.com/docs/status/releases
- group: company
  title: ''
  type: Blog
  url: https://tickerdb.com/blog
- group: auth
  href: https://artifacts.apis.io/tickerdb-com/security/tickerdb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickerdb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickerdb.com/
created: '2026-11-26'
description: TickerDB provides actionable market data for AI agents, offering technicals, fundamentals, SEC filings, insider trades, and macro information. The API enables search, summary, historical data, and model endpoints, supporting daily and weekly timeframes across US stocks, crypto, and ETFs. It is designed to improve reasoning and reduce token usage for agents like Claude, ChatGPT, and Cursor.
image: https://tickerdb.com/share.png
layout: provider
modified: '2026-11-26'
name: TickerDB
nav: Providers
network: true
overview: 'TickerDB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: X402 API. Tagged areas include Finance, Artificial Intelligence, Market Data, Stocks, and Cryptocurrency.


  The TickerDB catalog on APIs.io includes 1 Spectral governance ruleset.


  TickerDB''s developer surface includes authentication, support, pricing, documentation, changelog, engineering blog, and 18 more developer resources.'
plans:
- name: TickerDB Plans Pricing
  plan_count: 4
  slug: tickerdb-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: TickerDB Rate Limits
  slug: tickerdb-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: TickerDB API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: tickerdb-com-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 20.6
      score: 23.4
      weight: 0.15
    base: 47.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 56.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: TickerDB Authentication
  slug: tickerdb-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TickerDB Domain Security
  slug: tickerdb-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tickerdb-com
tags:
- Finance
- Artificial Intelligence
- Market Data
- Stocks
- Cryptocurrency
website: https://tickerdb.com/
---
