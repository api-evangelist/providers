---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Financial Datasets Agentic Access
  operation_count: 92
  slug: financial-datasets-agentic-access
  summary_line: 92 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Activist stakes from SEC Schedule 13D filings, in real time
  name: Financial Datasets Activist Ownership API
  slug: financial-datasets-activist-ownership-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Self-serve account creation and funding for AI agents.
  name: Financial Datasets Agent Account API
  slug: financial-datasets-agent-account-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Holders of more than 5% of a company's shares, from SEC Schedules 13D and 13G
  name: Financial Datasets Beneficial Ownership API
  slug: financial-datasets-beneficial-ownership-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Company facts like ticker, name, and description
  name: Financial Datasets Company Information API
  slug: financial-datasets-company-information-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Earnings data and related information
  name: Financial Datasets Earnings API
  slug: financial-datasets-earnings-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Financial ratios, metrics, and key performance indicators
  name: Financial Datasets Financial Metrics API
  slug: financial-datasets-financial-metrics-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Access to income statements, balance sheets, and cash flow statements
  name: Financial Datasets Financial Statements API
  slug: financial-datasets-financial-statements-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: ETF and index-fund holdings, weights, and the funds that hold a given security
  name: Financial Datasets Index Funds API
  slug: financial-datasets-index-funds-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Insider ownership statements from SEC Forms 3 and 5
  name: Financial Datasets Insider Ownership API
  slug: financial-datasets-insider-ownership-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: SEC Form 144 notices of proposed insider stock sales
  name: Financial Datasets Insider Sale Notices API
  slug: financial-datasets-insider-sale-notices-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Insider trading activity and transactions
  name: Financial Datasets Insider Trades API
  slug: financial-datasets-insider-trades-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Stock trading plans of officers and directors, from annual and quarterly reports
  name: Financial Datasets Insider Trading Plans API
  slug: financial-datasets-insider-trading-plans-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: SEC-direct 13F equity holdings of institutional investment managers
  name: Financial Datasets Institutional Holdings API
  slug: financial-datasets-institutional-holdings-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Upcoming IPOs from SEC registration statements (Form S-1), with extracted pre-IPO financial statements
  name: Financial Datasets IPOs API
  slug: financial-datasets-ipos-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: The KPIs companies report in their earnings releases.
  name: Financial Datasets KPIs API
  slug: financial-datasets-kpis-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Real-time and historical macroeconomic data like interest rates
  name: Financial Datasets Macroeconomics API
  slug: financial-datasets-macroeconomics-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Real-time and historical price data
  name: Financial Datasets Market Data API
  slug: financial-datasets-market-data-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Real-time and historical news articles
  name: Financial Datasets News API
  slug: financial-datasets-news-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Stock trades disclosed by members of Congress
  name: Financial Datasets Politician Trades API
  slug: financial-datasets-politician-trades-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: Search financial documents with one question and get cited passages back
  name: Financial Datasets Search API
  slug: financial-datasets-search-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: SEC filings and regulatory documents
  name: Financial Datasets SEC Filings API
  slug: financial-datasets-sec-filings-api
- baseURL: https://api.financialdatasets.ai/
  baseurl_source: declared
  description: The price of a stock token on Base
  name: Financial Datasets Tokenized Stocks API
  slug: financial-datasets-tokenized-stocks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Financial Datasets Webhooks
  slug: financial-datasets-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/financial-datasets/agentic-access/financial-datasets-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/financial-datasets-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/financial-datasets/plans/financial-datasets-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/financial-datasets-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/rules/financial-datasets-rules.yml
  title: ''
  type: Spectral
  url: rules/financial-datasets-rules.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/json-ld/financial-datasets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/financial-datasets-context.jsonld
- group: design
  href: https://artifacts.apis.io/financial-datasets/vocabulary/financial-datasets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/financial-datasets-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/financial-datasets/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/asyncapi/financial-datasets-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/financial-datasets-webhooks.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/data-model/financial-datasets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/financial-datasets-data-model.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/conventions/financial-datasets-conventions.yml
  title: ''
  type: Conventions
  url: conventions/financial-datasets-conventions.yml
- group: auth
  href: https://artifacts.apis.io/financial-datasets/authentication/financial-datasets-authentication.yml
  title: ''
  type: Authentication
  url: authentication/financial-datasets-authentication.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/errors/financial-datasets-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/financial-datasets-problem-types.yml
- group: design
  href: https://artifacts.apis.io/financial-datasets/conformance/financial-datasets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/financial-datasets-conformance.yml
- group: agent
  href: https://artifacts.apis.io/financial-datasets/llms/financial-datasets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/financial-datasets-llms.txt
- group: other
  href: https://artifacts.apis.io/financial-datasets/a2a/financial-datasets-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/financial-datasets-a2a.yml
- group: agent
  href: https://artifacts.apis.io/financial-datasets/well-known/financial-datasets-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/financial-datasets-well-known.yml
- group: other
  href: https://artifacts.apis.io/financial-datasets/hosts/financial-datasets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/financial-datasets-hosts.yml
- group: other
  href: https://artifacts.apis.io/financial-datasets/vendors/financial-datasets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/financial-datasets-vendors.yml
- group: build
  href: https://artifacts.apis.io/financial-datasets/packages/financial-datasets-packages.yml
  title: ''
  type: SDKs
  url: packages/financial-datasets-packages.yml
- group: build
  href: https://artifacts.apis.io/financial-datasets/packages/financial-datasets-packages.yml
  title: ''
  type: Packages
  url: packages/financial-datasets-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.financialdatasets.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.financialdatasets.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.financialdatasets.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.financialdatasets.ai/news
- group: start
  title: ''
  type: Login
  url: https://www.financialdatasets.ai/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/virattt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.financialdatasets.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.financialdatasets.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.financialdatasets.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.financialdatasets.ai/introduction
- group: auth
  href: https://artifacts.apis.io/financial-datasets/security/financial-datasets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/financial-datasets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://financialdatasets.ai/
created: '2026-12-16'
description: Financial Datasets provides a comprehensive collection of financial data APIs, offering access to market data, company fundamentals, economic indicators, and alternative datasets. Their platform aggregates data from multiple sources, delivering it via RESTful endpoints with consistent JSON responses. Designed for developers, analysts, and fintech applications, the service emphasizes reliability, up-to-date information, and flexible licensing options. Financial Datasets aims to empower data-driven decision making across investment, research, and product development.
image: https://www.financialdatasets.ai/og-homepage-hero.png
json_schemas:
- name: FinancialMetricsResponse
  property_count: 49
  slug: financial-datasets-financial-metrics-response
- name: FinancialsScreenerResponse
  property_count: 3
  slug: financial-datasets-financials-screener-response
- name: IndexFundHoldingsResponse
  property_count: 3
  slug: financial-datasets-index-fund-holdings-response
- name: SearchFiltersRequest
  property_count: 5
  slug: financial-datasets-search-filters-request
- name: SearchRequest
  property_count: 3
  slug: financial-datasets-search-request
- name: SegmentedFinancialsResponse
  property_count: 2
  slug: financial-datasets-segmented-financials-response
jsonld:
- class_count: 120
  name: Financial Datasets Context
  property_count: 380
  slug: financial-datasets-context
layout: provider
modified: '2026-12-16'
name: Financial Datasets
nav: Providers
network: true
overview: 'Financial Datasets publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Activist Ownership API, Agent Account API, Beneficial Ownership API, and 19 more. Tagged areas include Company, Finance, Data, Fintech, and Stock Market.


  The Financial Datasets catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Financial Datasets'' developer surface includes authentication, pricing, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Financial Datasets Plans Pricing
  plan_count: 4
  slug: financial-datasets-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Financial Datasets API Rules
  rule_count: 72
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 10
  slug: financial-datasets-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.09
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Financial Datasets Authentication
  slug: financial-datasets-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Financial Datasets Domain Security
  slug: financial-datasets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: financial-datasets-agent-onboard
  slug: financial-datasets-agent-onboard
  url: https://artifacts.apis.io/financial-datasets/skills/financial-datasets-agent-onboard.md
- name: financial-datasets-get-income-statement-with-segments
  slug: financial-datasets-get-income-statement-with-segments
  url: https://artifacts.apis.io/financial-datasets/skills/financial-datasets-get-income-statement-with-segments.md
slug: financial-datasets
tags:
- Company
- Finance
- Data
- Fintech
- Stock Market
website: https://financialdatasets.ai/
---
