---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that connects an AI assistant such as Claude Desktop to AlgoTest to fetch market data (candles and option Greeks for the last three months) and to write, validate '
  name: AlgoTest MCP
  slug: algotest-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/algotest/rate-limits/algotest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algotest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/algotest/plans/algotest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algotest-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/algotest/conventions/algotest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algotest-conventions.yml
- group: auth
  href: https://artifacts.apis.io/algotest/authentication/algotest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algotest-authentication.yml
- group: design
  href: https://artifacts.apis.io/algotest/errors/algotest-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/algotest-error-codes.yml
- group: design
  href: https://artifacts.apis.io/algotest/conformance/algotest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algotest-conformance.yml
- group: agent
  href: https://artifacts.apis.io/algotest/llms/algotest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algotest-llms.txt
- group: agent
  href: https://artifacts.apis.io/algotest/mcp/algotest-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/algotest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/algotest/well-known/algotest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/algotest-well-known.yml
- group: other
  href: https://artifacts.apis.io/algotest/hosts/algotest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algotest-hosts.yml
- group: build
  href: https://artifacts.apis.io/algotest/integrations/algotest-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/algotest-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/algotest/packages/algotest-packages.yml
  title: ''
  type: SDKs
  url: packages/algotest-packages.yml
- group: build
  href: https://artifacts.apis.io/algotest/packages/algotest-packages.yml
  title: ''
  type: Packages
  url: packages/algotest-packages.yml
- group: start
  title: ''
  type: Login
  url: https://algotest.in/courses/login
- group: auth
  href: https://artifacts.apis.io/algotest/security/algotest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algotest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algotest.in
- group: docs
  title: ''
  type: Documentation
  url: https://docs.algotest.in/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.algotest.in/getting-started/
- group: commercial
  title: ''
  type: Pricing
  url: https://algotest.in/pricing
- group: company
  title: ''
  type: Blog
  url: https://algotest.in/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://algotest.in/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://algotest.in/tnc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://algotest.in/pp
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AlgoTest_in
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/algotest
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AlgoTest
created: '2026-12-09'
description: AlgoTest (operated by Oraph Private Limited) is a no-code algorithmic trading platform for retail traders in India. It lets users build, backtest, forward test, paper trade and automate options, futures, MCX and crypto trading strategies, with a strategy builder, option simulator, indicator-based signals, option chain and charting tools, broker integrations for live execution, and learning resources documented on its docs site. The company is backed by Y Combinator.
image: https://algotest.in/logo300.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.algotest.in over HTTP requiring OAuth; 21 tools listed.
  name: AlgoTest MCP
  slug: algotest-mcp
modified: '2026-12-09'
name: AlgoTest
nav: Providers
network: true
overview: 'AlgoTest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Algorithmic Trading, Backtesting, Options Trading, and Paper Trading.


  AlgoTest''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, YouTube channel, and 20 more developer resources.'
plans:
- name: AlgoTest Plans Pricing
  plan_count: 2
  slug: algotest-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: AlgoTest Rate Limits
  slug: algotest-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 20.6
      score: 25.9
      weight: 0.15
    base: 32.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.89
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AlgoTest Authentication
  slug: algotest-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AlgoTest Domain Security
  slug: algotest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: algotest
tags:
- Company
- Algorithmic Trading
- Backtesting
- Options Trading
- Paper Trading
- Fintech
- India
website: https://algotest.in
---
