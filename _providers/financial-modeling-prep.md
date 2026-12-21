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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Financial Modeling Prep Agentic Access
  operation_count: 10
  slug: financial-modeling-prep-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Balance Sheet Statement API from Financial Modeling Prep — 1 operation(s) for balance sheet statement.
  name: Financial Modeling Prep Balance Sheet Statement API
  phrasing_intents:
  - id: getBalanceSheet
    intent: Get a company's balance sheet
    question: What are a company's assets, liabilities and equity over time?
  phrasing_ops: 1
  slug: financial-modeling-prep-balance-sheet-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Cash Flow Statement API from Financial Modeling Prep — 1 operation(s) for cash flow statement.
  name: Financial Modeling Prep Cash Flow Statement API
  phrasing_intents:
  - id: getCashFlowStatement
    intent: Get a company's cash flow statement
    question: What were Apple's cash flows from operating, investing and financing activities last year?
  phrasing_ops: 1
  slug: financial-modeling-prep-cash-flow-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Historical Price Full API from Financial Modeling Prep — 1 operation(s) for historical price full.
  name: Financial Modeling Prep Historical Price Full API
  phrasing_intents:
  - id: getHistoricalPrice
    intent: Get a stock's historical daily prices
    question: What were the daily open, high, low and close prices for a stock last year?
  phrasing_ops: 1
  slug: financial-modeling-prep-historical-price-full-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Income Statement API from Financial Modeling Prep — 1 operation(s) for income statement.
  name: Financial Modeling Prep Income Statement API
  phrasing_intents:
  - id: getIncomeStatement
    intent: Get a company's income statement
    question: What were Apple's revenues and net income over the last few years?
  phrasing_ops: 1
  slug: financial-modeling-prep-income-statement-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Insider Trading API from Financial Modeling Prep — 1 operation(s) for insider trading.
  name: Financial Modeling Prep Insider Trading API
  phrasing_intents:
  - id: getInsiderTrading
    intent: Get insider transactions
    question: Who is buying or selling shares in a company?
  phrasing_ops: 1
  slug: financial-modeling-prep-insider-trading-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Profile API from Financial Modeling Prep — 1 operation(s) for profile.
  name: Financial Modeling Prep Profile API
  phrasing_intents:
  - id: getCompanyProfile
    intent: Get a company's profile
    question: What is the full company profile for a stock ticker?
  phrasing_ops: 1
  slug: financial-modeling-prep-profile-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Quote API from Financial Modeling Prep — 1 operation(s) for quote.
  name: Financial Modeling Prep Quote API
  phrasing_intents:
  - id: getQuote
    intent: Get the latest price for a stock
    question: What is the current price of a stock?
  phrasing_ops: 1
  slug: financial-modeling-prep-quote-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Ratios API from Financial Modeling Prep — 1 operation(s) for ratios.
  name: Financial Modeling Prep Ratios API
  phrasing_intents:
  - id: getFinancialRatios
    intent: Get a company's financial ratios
    question: What is the P/E, P/B and ROE of a company?
  phrasing_ops: 1
  slug: financial-modeling-prep-ratios-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Search API from Financial Modeling Prep — 1 operation(s) for search.
  name: Financial Modeling Prep Search API
  phrasing_intents:
  - id: searchSymbols
    intent: Search ticker symbols
    question: How do I find the ticker symbol for a company by name?
  phrasing_ops: 1
  slug: financial-modeling-prep-search-api
- baseURL: https://financialmodelingprep.com/stable
  baseurl_source: declared
  description: The Stock API from Financial Modeling Prep — 1 operation(s) for stock.
  name: Financial Modeling Prep Stock API
  phrasing_intents:
  - id: listStocks
    intent: List all available stock symbols
    question: Which stock symbols are available to query?
  phrasing_ops: 1
  slug: financial-modeling-prep-stock-api
artifact_total: 60
asyncapis:
- description: AsyncAPI 2.6 description of Financial Modeling Prep's real-time market data WebSocket surface, documented at https://site.financialmodelingprep.com/datasets/websocket and https://site.financialmodelin
  name: Financial Modeling Prep Real-Time WebSocket API
  slug: financial-modeling-prep-asyncapi
- description: Real-time market data streaming from Financial Modeling Prep. Authenticate with a login event carrying your API key, then subscribe to tickers or predefined market streams. Derived from the Websockets
  name: Financial Modeling Prep WebSocket API
  slug: financial-modeling-prep-websocket-asyncapi
collections:
- collection_type: postman
  name: Financial Modeling Prep Balance Sheet Statement API
  slug: postman-financial-modeling-prep-balance-sheet-statement-api
- collection_type: postman
  name: Financial Modeling Prep Cash Flow Statement API
  slug: postman-financial-modeling-prep-cash-flow-statement-api
- collection_type: postman
  name: Financial Modeling Prep Historical Price Full API
  slug: postman-financial-modeling-prep-historical-price-full-api
- collection_type: postman
  name: Financial Modeling Prep Income Statement API
  slug: postman-financial-modeling-prep-income-statement-api
- collection_type: postman
  name: Financial Modeling Prep Insider Trading API
  slug: postman-financial-modeling-prep-insider-trading-api
- collection_type: postman
  name: Financial Modeling Prep Profile API
  slug: postman-financial-modeling-prep-profile-api
- collection_type: postman
  name: Financial Modeling Prep Quote API
  slug: postman-financial-modeling-prep-quote-api
- collection_type: postman
  name: Financial Modeling Prep Ratios API
  slug: postman-financial-modeling-prep-ratios-api
- collection_type: postman
  name: Financial Modeling Prep Search API
  slug: postman-financial-modeling-prep-search-api
- collection_type: postman
  name: Financial Modeling Prep Stock API
  slug: postman-financial-modeling-prep-stock-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates API
  slug: open-financial-modeling-prep-analyst-estimates-api
- collection_type: open
  name: Financial Modeling Prep Balance Sheet Statement API
  slug: open-financial-modeling-prep-balance-sheet-statement-api
- collection_type: open
  name: Financial Modeling Prep Cash Flow Statement API
  slug: open-financial-modeling-prep-cash-flow-statement-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Economic Data API
  slug: open-financial-modeling-prep-economic-data-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Financial Statements API
  slug: open-financial-modeling-prep-financial-statements-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Fundamentals API
  slug: open-financial-modeling-prep-fundamentals-api
- collection_type: open
  name: Financial Modeling Prep Historical Price Full API
  slug: open-financial-modeling-prep-historical-price-full-api
- collection_type: open
  name: Financial Modeling Prep Income Statement API
  slug: open-financial-modeling-prep-income-statement-api
- collection_type: open
  name: Financial Modeling Prep Insider Trading API
  slug: open-financial-modeling-prep-insider-trading-api
- collection_type: open
  name: Financial Modeling Prep Profile API
  slug: open-financial-modeling-prep-profile-api
- collection_type: open
  name: Financial Modeling Prep Quote API
  slug: open-financial-modeling-prep-quote-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates Quotes and Prices API
  slug: open-financial-modeling-prep-quotes-and-prices-api
- collection_type: open
  name: Financial Modeling Prep Ratios API
  slug: open-financial-modeling-prep-ratios-api
- collection_type: open
  name: Financial Modeling Prep Search API
  slug: open-financial-modeling-prep-search-api
- collection_type: open
  name: Financial Modeling Prep Analyst Estimates SEC Filings API
  slug: open-financial-modeling-prep-sec-filings-api
- collection_type: open
  name: Financial Modeling Prep Stock API
  slug: open-financial-modeling-prep-stock-api
- collection_type: open
  name: Financial Modeling Prep API
  slug: open-financial-modeling-prep
- collection_type: open
  name: Financial Modeling Prep API
  slug: open-financialmodelingprep
common:
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/packages/financial-modeling-prep-packages.yml
  title: ''
  type: SDKs
  url: packages/financial-modeling-prep-packages.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/packages/financial-modeling-prep-packages.yml
  title: ''
  type: Packages
  url: packages/financial-modeling-prep-packages.yml
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/security/financial-modeling-prep-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/financial-modeling-prep-trust-center.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/capabilities/financial-modeling-prep-capability-edges.yml
  title: Financial Modeling Prep Business Capability Map
  type: CapabilityMap
  url: capabilities/financial-modeling-prep-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/rules/financial-modeling-prep-rules.yml
  title: ''
  type: Spectral
  url: rules/financial-modeling-prep-rules.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/rules/financial-modeling-prep-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/financial-modeling-prep-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/json-ld/financial-modeling-prep-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/financial-modeling-prep-context.jsonld
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/vocabulary/financial-modeling-prep-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/financial-modeling-prep-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/financial-modeling-prep/asyncapi/financial-modeling-prep-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/financial-modeling-prep-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/hosts/financial-modeling-prep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/financial-modeling-prep-hosts.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/integrations/financial-modeling-prep-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/financial-modeling-prep-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/vendors/financial-modeling-prep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/financial-modeling-prep-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://site.financialmodelingprep.com/playground
- group: start
  title: ''
  type: Login
  url: https://site.financialmodelingprep.com/login
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/financial-modeling-prep/overview
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/agentic-access/financial-modeling-prep-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/financial-modeling-prep-agentic-access.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.financialmodelingprep.com/
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/security/financial-modeling-prep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/financial-modeling-prep-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/financial-modeling-prep/authentication/financial-modeling-prep-authentication.yml
  title: ''
  type: Authentication
  url: authentication/financial-modeling-prep-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinancialModelingPrep
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/financial-modeling-prep
- group: company
  href: https://site.financialmodelingprep.com/
  title: ''
  type: Website
  url: https://site.financialmodelingprep.com/?utm_source=publicapis&utm_medium=referral&utm_campaign=new-campaign&utm_content=apis-io
- group: docs
  title: ''
  type: Documentation
  url: https://site.financialmodelingprep.com/developer/docs
- group: operate
  title: ''
  type: Support
  url: https://site.financialmodelingprep.com/help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://site.financialmodelingprep.com/developer/docs
- group: start
  title: ''
  type: Signup
  url: https://site.financialmodelingprep.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://site.financialmodelingprep.com/developer/docs/pricing
- group: company
  title: ''
  type: Blog
  url: https://site.financialmodelingprep.com/market-news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://site.financialmodelingprep.com/developer
- group: docs
  title: ''
  type: APIReference
  url: https://site.financialmodelingprep.com/developer/docs
- group: operate
  title: ''
  type: Support
  url: https://site.financialmodelingprep.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://site.financialmodelingprep.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://site.financialmodelingprep.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.financialmodelingprep.com/
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/changelog/financial-modeling-prep-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/financial-modeling-prep-changelog.yml
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/lifecycle/financial-modeling-prep-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/financial-modeling-prep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/lifecycle/financial-modeling-prep-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/financial-modeling-prep-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/conventions/financial-modeling-prep-conventions.yml
  title: ''
  type: Conventions
  url: conventions/financial-modeling-prep-conventions.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/errors/financial-modeling-prep-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/financial-modeling-prep-problem-types.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/conformance/financial-modeling-prep-conformance.yml
  title: ''
  type: Conformance
  url: conformance/financial-modeling-prep-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://site.financialmodelingprep.com/trust
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/well-known/financial-modeling-prep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/financial-modeling-prep-well-known.yml
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/llms/financial-modeling-prep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/financial-modeling-prep-llms.txt
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/mcp/financial-modeling-prep-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/financial-modeling-prep-mcp.yml
- group: docs
  href: https://artifacts.apis.io/financial-modeling-prep/asyncapi/financial-modeling-prep-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/financial-modeling-prep-websocket-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/financial-modeling-prep/data-model/financial-modeling-prep-data-model.yml
  title: ''
  type: DataModel
  url: data-model/financial-modeling-prep-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/plans/financial-modeling-prep-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/financial-modeling-prep-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/financial-modeling-prep/rate-limits/financial-modeling-prep-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/financial-modeling-prep-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/finops/financial-modeling-prep-finops.yml
  title: ''
  type: FinOps
  url: finops/financial-modeling-prep-finops.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/collections/financial-modeling-prep.postman_collection.json
  title: ''
  type: Postman
  url: collections/financial-modeling-prep.postman_collection.json
- group: agent
  title: ''
  type: MCPServer
  url: https://financialmodelingprep.com/mcp
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.financialmodelingprep.com/
- group: agent
  href: https://artifacts.apis.io/financial-modeling-prep/mcp/financial-modeling-prep-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/financial-modeling-prep-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/terms/financial-modeling-prep-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/financial-modeling-prep-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/privacy/financial-modeling-prep-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/financial-modeling-prep-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/financial-modeling-prep/eligibility/financial-modeling-prep-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/financial-modeling-prep-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/financial-modeling-prep/data-license/financial-modeling-prep-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/financial-modeling-prep-data-license.yml
- group: build
  href: https://artifacts.apis.io/financial-modeling-prep/mcp/financial-modeling-prep-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/financial-modeling-prep-tool-crosswalk.yml
coverage:
  checked: '2026-11-04'
  detail: API spec endpoints require authentication, returning 401/403 for OpenAPI files.
  evidence:
  - status: 401
    url: https://api.financialmodelingprep.com/openapi.json
  reason: auth-required
  state: gated
created: '2025-02-24'
description: Financial Modeling Prep (FMP) provides financial market data via REST APIs, including real-time and historical stock quotes, company fundamentals, income statements, balance sheets, cash flow statements, financial ratios, insider transactions, earnings, dividends, ETF and mutual fund data, and economic indicators - with up to 30 years of historical coverage.
finops:
- has_sources: true
  method: derived
  name: Financial Modeling Prep Finops
  primary_unit: subscription
  service_category: ''
  slug: financial-modeling-prep-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/financial-modeling-prep.png
json_schemas:
- name: CompanyProfile
  property_count: 10
  slug: financial-modeling-prep-company-profile
- name: HistoricalPriceResponse
  property_count: 2
  slug: financial-modeling-prep-historical-price-response
- name: IncomeStatement
  property_count: 9
  slug: financial-modeling-prep-income-statement
- name: Quote
  property_count: 20
  slug: financial-modeling-prep-quote
jsonld:
- class_count: 5
  name: Financial Modeling Prep Context
  property_count: 40
  slug: financial-modeling-prep-context
layout: provider
mcp_servers:
- description: 'Official hosted FMP MCP server (Streamable HTTP; OAuth, protected-resource metadata at https://financialmodelingprep.com/.well-known/oauth-protected-resource). Verified 2026-11-05: 401 with WWW-Authen'
  name: Financial Modeling Prep MCP Server
  slug: mcp
modified: '2026-07-22'
name: Financial Modeling Prep
nav: Providers
network: true
overview: 'Financial Modeling Prep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Balance Sheet Statement API, Cash Flow Statement API, Historical Price Full API, and 7 more. Tagged areas include Financial Data, Market Data, Stocks, Quotes, and Fundamentals.


  The Financial Modeling Prep catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Financial Modeling Prep''s developer surface includes sandbox, authentication, documentation, support, getting-started guide, signup flow, pricing, and 52 more developer resources.'
plans:
- name: Financial Modeling Prep Plans Pricing
  plan_count: 4
  slug: financial-modeling-prep-plans-pricing
- name: Financial Modeling Prep Price Estimates
  plan_count: 0
  slug: financial-modeling-prep-price-estimates
random_paper: 29
rate_limits:
- limit_count: 4
  name: Financial Modeling Prep Rate Limits
  slug: financial-modeling-prep-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Financial Modeling Prep — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: financial-modeling-prep-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Financial Modeling Prep API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: financial-modeling-prep-rules
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 69.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.57
  coverage:
    artifact_dirs: 47
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 77.2
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 70.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/financial-modeling-prep/financial-modeling-prep-2026-08-17T080057.png
security:
- kind: authentication
  name: Financial Modeling Prep Authentication
  slug: financial-modeling-prep-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Financial Modeling Prep Domain Security
  slug: financial-modeling-prep-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Financial Modeling Prep Trust Center
  slug: financial-modeling-prep-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: review-company-fundamentals
  slug: financial-modeling-prep-company-fundamentals
- name: get-quote
  slug: financial-modeling-prep-get-quote
- name: screen-insider-trading
  slug: financial-modeling-prep-insider-trading-screen
- name: look-up-a-quote-and-price-history
  slug: financial-modeling-prep-quote-and-history
slug: financial-modeling-prep
tags:
- Financial Data
- Market Data
- Stocks
- Quotes
- Fundamentals
- Financial Statements
- Historical
- Real-Time
website: https://site.financialmodelingprep.com/
---
