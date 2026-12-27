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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Financial Data MCP Agentic Access
  operation_count: 138
  slug: financialdatamcp-com-agentic-access
  summary_line: 138 operations · 66 acting
api_count: 1
apis:
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Earnings: Earnings dates, reported results and call transcripts for public companies.'
  name: Financial Data MCP Earnings API
  slug: financialdatamcp-com-earnings-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Feedback: Report problems or ask for new data.'
  name: Financial Data MCP Feedback API
  slug: financialdatamcp-com-feedback-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Filings: Official company filings, including annual and quarterly reports, current reports and prospectuses.'
  name: Financial Data MCP Filings API
  slug: financialdatamcp-com-filings-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Funds: Exchange-traded funds and mutual funds, their profiles, what they hold, and which funds hold a stock.'
  name: Financial Data MCP Funds API
  slug: financialdatamcp-com-funds-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Exchange rates: Currency conversion, exchange rates and their history for 200 currencies.'
  name: Financial Data MCP Fx API
  slug: financialdatamcp-com-fx-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Insider trades: Buys and sells by a company''s officers and directors, and trades disclosed by members of Congress.'
  name: Financial Data MCP Insider API
  slug: financialdatamcp-com-insider-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Economy: Economic indicators, interest rates and the calendar of official releases.'
  name: Financial Data MCP Macro API
  slug: financialdatamcp-com-macro-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Public statistics: Official statistics for countries, regions and European cities, such as population, income, housing and government spending.'
  name: Financial Data MCP Opendata API
  slug: financialdatamcp-com-opendata-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Prediction markets: Questions people trade on, with the current odds and how those odds have moved.'
  name: Financial Data MCP Prediction API
  slug: financialdatamcp-com-prediction-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Company registers: Legal name, number, status, officers, owners and filings from official company registers.'
  name: Financial Data MCP Registry API
  slug: financialdatamcp-com-registry-api
- baseURL: https://financialdatamcp.com
  baseurl_source: declared
  description: 'Stocks: Share prices and history, dividends and splits, company profiles, financial statements, valuation ratios, analyst estimates and options for listed companies.'
  name: Financial Data MCP Stocks API
  slug: financialdatamcp-com-stocks-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/financialdatamcp-com/agentic-access/financialdatamcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/financialdatamcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/financialdatamcp-com/plans/financialdatamcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/financialdatamcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/rules/financialdatamcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/financialdatamcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/json-ld/financialdatamcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/financialdatamcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/vocabulary/financialdatamcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/financialdatamcp-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/financialdatamcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/data-model/financialdatamcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/financialdatamcp-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/security/financialdatamcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/financialdatamcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/errors/financialdatamcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/financialdatamcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/financialdatamcp-com/conformance/financialdatamcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/financialdatamcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/financialdatamcp-com/llms/financialdatamcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/financialdatamcp-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/well-known/financialdatamcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/financialdatamcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/well-known/financialdatamcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/financialdatamcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/financialdatamcp-com/well-known/financialdatamcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/financialdatamcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/financialdatamcp-com/hosts/financialdatamcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/financialdatamcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/financialdatamcp-com/vendors/financialdatamcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/financialdatamcp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://financialdatamcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://financialdatamcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://financialdatamcp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://financialdatamcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://financialdatamcp.com/login
- group: company
  title: ''
  type: Blog
  url: https://financialdatamcp.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://financialdatamcp.com/connect
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/authentication/financialdatamcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/financialdatamcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/security/financialdatamcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/financialdatamcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/financialdatamcp-com/security/financialdatamcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/financialdatamcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://financialdatamcp.com
- group: docs
  title: ''
  type: Documentation
  url: https://financialdatamcp.com/docs
created: '2026-12-07'
description: Financial Data MCP provides comprehensive market data—including stock prices, financial statements, SEC filings, insider trades, earnings, exchange rates, prediction market odds, and country statistics—through a unified REST or MCP interface designed for AI assistants and developers. Users receive a single API key granting access to all datasets, with free tier credits and transparent pricing for higher usage.
jsonld:
- class_count: 1
  name: Financialdatamcp Com Context
  property_count: 6
  slug: financialdatamcp-com-context
layout: provider
modified: '2026-12-07'
name: Financial Data MCP
nav: Providers
network: true
overview: 'Financial Data MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Earnings API, Feedback API, Filings API, and 8 more. Tagged areas include Market Data, Financial Data, Exchange Rates, and Prediction Markets.


  The Financial Data MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Financial Data MCP''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 23 more developer resources.'
plans:
- name: Financial Data MCP Plans Pricing
  plan_count: 5
  slug: financialdatamcp-com-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Financial Data MCP API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: financialdatamcp-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 20.6
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.34
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 36.6
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Financial Data MCP Authentication
  slug: financialdatamcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Financial Data MCP Domain Security
  slug: financialdatamcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Financial Data MCP Vulnerability Disclosure
  slug: financialdatamcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: financialdatamcp-com-earnings-reporting
  slug: financialdatamcp-com-earnings-reporting
  url: https://artifacts.apis.io/financialdatamcp-com/skills/financialdatamcp-com-earnings-reporting.md
- name: financialdatamcp-com-fund-overview
  slug: financialdatamcp-com-fund-overview
  url: https://artifacts.apis.io/financialdatamcp-com/skills/financialdatamcp-com-fund-overview.md
- name: financialdatamcp-com-fx-conversion-workflow
  slug: financialdatamcp-com-fx-conversion-workflow
  url: https://artifacts.apis.io/financialdatamcp-com/skills/financialdatamcp-com-fx-conversion-workflow.md
- name: financialdatamcp-com-search-and-retrieve-filing
  slug: financialdatamcp-com-search-and-retrieve-filing
  url: https://artifacts.apis.io/financialdatamcp-com/skills/financialdatamcp-com-search-and-retrieve-filing.md
- name: financialdatamcp-com-stocks-get-profile-and-financials
  slug: financialdatamcp-com-stocks-get-profile-and-financials
  url: https://artifacts.apis.io/financialdatamcp-com/skills/financialdatamcp-com-stocks-get-profile-and-financials.md
slug: financialdatamcp-com
tags:
- Market Data
- Financial Data
- Exchange Rates
- Prediction Markets
website: https://financialdatamcp.com
---
