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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Bloomberg Buyside Enterprise Solutions Agentic Access
  operation_count: 40
  slug: bloomberg-buyside-enterprise-solutions-agentic-access
  summary_line: 40 operations · 12 acting
api_count: 4
apis:
- description: Programmatic access to Bloomberg's financial data including reference data, historical pricing, corporate actions, and market data for portfolio management and analytics.
  name: Bloomberg Data API
  slug: bloomberg-data-api
- description: API for order and execution management, enabling algorithmic trading, smart order routing, and integration with trading platforms for buy-side workflows.
  name: Bloomberg Order Management API
  slug: bloomberg-order-management-api
- baseURL: https://api.bloomberg.com/oms
  baseurl_source: spec
  description: Post-trade allocation of executions to portfolios
  name: Bloomberg Buyside Enterprise Solutions Allocations API
  slug: bloomberg-buyside-enterprise-solutions-allocations-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Benchmark assignment and comparison
  name: Bloomberg Buyside Enterprise Solutions Benchmarks API
  slug: bloomberg-buyside-enterprise-solutions-benchmarks-api
- baseURL: https://api.bloomberg.com/oms
  baseurl_source: spec
  description: Trading blotter views and filtering
  name: Bloomberg Buyside Enterprise Solutions Blotters API
  slug: bloomberg-buyside-enterprise-solutions-blotters-api
- baseURL: https://api.bloomberg.com/oms
  baseurl_source: spec
  description: Broker routing and counterparty management
  name: Bloomberg Buyside Enterprise Solutions Brokers API
  slug: bloomberg-buyside-enterprise-solutions-brokers-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Portfolio compliance rules and monitoring
  name: Bloomberg Buyside Enterprise Solutions Compliance API
  slug: bloomberg-buyside-enterprise-solutions-compliance-api
- baseURL: https://api.bloomberg.com
  baseurl_source: spec
  description: Corporate action events including dividends, splits, mergers, and restructurings
  name: Bloomberg Buyside Enterprise Solutions Corporate Actions API
  slug: bloomberg-buyside-enterprise-solutions-corporate-actions-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: Derivatives pricing, Greeks, and valuation models
  name: Bloomberg Buyside Enterprise Solutions Derivatives API
  slug: bloomberg-buyside-enterprise-solutions-derivatives-api
- baseURL: https://api.bloomberg.com/oms
  baseurl_source: spec
  description: View execution reports and trade fills
  name: Bloomberg Buyside Enterprise Solutions Executions API
  slug: bloomberg-buyside-enterprise-solutions-executions-api
- baseURL: https://api.bloomberg.com
  baseurl_source: spec
  description: Search and discover available data fields
  name: Bloomberg Buyside Enterprise Solutions Field Search API
  slug: bloomberg-buyside-enterprise-solutions-field-search-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: Fixed income analytics including yield, duration, and spread calculations
  name: Bloomberg Buyside Enterprise Solutions Fixed Income API
  slug: bloomberg-buyside-enterprise-solutions-fixed-income-api
- baseURL: https://api.bloomberg.com
  baseurl_source: spec
  description: Historical pricing, volume, and fundamental data for securities
  name: Bloomberg Buyside Enterprise Solutions Historical Data API
  slug: bloomberg-buyside-enterprise-solutions-historical-data-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Manage portfolio holdings and positions
  name: Bloomberg Buyside Enterprise Solutions Holdings API
  slug: bloomberg-buyside-enterprise-solutions-holdings-api
- baseURL: https://api.bloomberg.com
  baseurl_source: spec
  description: Real-time and delayed market data snapshots
  name: Bloomberg Buyside Enterprise Solutions Market Data API
  slug: bloomberg-buyside-enterprise-solutions-market-data-api
- baseURL: https://api.bloomberg.com/oms
  baseurl_source: spec
  description: Create, manage, and monitor trading orders
  name: Bloomberg Buyside Enterprise Solutions Orders API
  slug: bloomberg-buyside-enterprise-solutions-orders-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Portfolio performance measurement and attribution
  name: Bloomberg Buyside Enterprise Solutions Performance API
  slug: bloomberg-buyside-enterprise-solutions-performance-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Create, read, update, and delete portfolio definitions
  name: Bloomberg Buyside Enterprise Solutions Portfolios API
  slug: bloomberg-buyside-enterprise-solutions-portfolios-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: Security pricing and valuation
  name: Bloomberg Buyside Enterprise Solutions Pricing API
  slug: bloomberg-buyside-enterprise-solutions-pricing-api
- baseURL: https://api.bloomberg.com
  baseurl_source: spec
  description: Security reference data including identifiers, classifications, and descriptive information
  name: Bloomberg Buyside Enterprise Solutions Reference Data API
  slug: bloomberg-buyside-enterprise-solutions-reference-data-api
- baseURL: https://api.bloomberg.com/portfolio
  baseurl_source: spec
  description: Portfolio risk analytics and factor exposure
  name: Bloomberg Buyside Enterprise Solutions Risk API
  slug: bloomberg-buyside-enterprise-solutions-risk-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: What-if scenario analysis for portfolios and securities
  name: Bloomberg Buyside Enterprise Solutions Scenario Analysis API
  slug: bloomberg-buyside-enterprise-solutions-scenario-analysis-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: Stress testing against historical and hypothetical scenarios
  name: Bloomberg Buyside Enterprise Solutions Stress Testing API
  slug: bloomberg-buyside-enterprise-solutions-stress-testing-api
- baseURL: https://api.bloomberg.com/analytics
  baseurl_source: spec
  description: Yield curve construction and management
  name: Bloomberg Buyside Enterprise Solutions Yield Curves API
  slug: bloomberg-buyside-enterprise-solutions-yield-curves-api
artifact_total: 106
collections:
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics API
  slug: open-bloomberg-buyside-analytics
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Data API
  slug: open-bloomberg-buyside-data
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations API
  slug: open-bloomberg-buyside-enterprise-solutions-allocations-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Benchmarks API
  slug: open-bloomberg-buyside-enterprise-solutions-benchmarks-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Blotters API
  slug: open-bloomberg-buyside-enterprise-solutions-blotters-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Brokers API
  slug: open-bloomberg-buyside-enterprise-solutions-brokers-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Compliance API
  slug: open-bloomberg-buyside-enterprise-solutions-compliance-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Corporate Actions API
  slug: open-bloomberg-buyside-enterprise-solutions-corporate-actions-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Derivatives API
  slug: open-bloomberg-buyside-enterprise-solutions-derivatives-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Executions API
  slug: open-bloomberg-buyside-enterprise-solutions-executions-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Field Search API
  slug: open-bloomberg-buyside-enterprise-solutions-field-search-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Fixed Income API
  slug: open-bloomberg-buyside-enterprise-solutions-fixed-income-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Historical Data API
  slug: open-bloomberg-buyside-enterprise-solutions-historical-data-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Holdings API
  slug: open-bloomberg-buyside-enterprise-solutions-holdings-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Market Data API
  slug: open-bloomberg-buyside-enterprise-solutions-market-data-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Orders API
  slug: open-bloomberg-buyside-enterprise-solutions-orders-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Performance API
  slug: open-bloomberg-buyside-enterprise-solutions-performance-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Portfolios API
  slug: open-bloomberg-buyside-enterprise-solutions-portfolios-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Pricing API
  slug: open-bloomberg-buyside-enterprise-solutions-pricing-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Reference Data API
  slug: open-bloomberg-buyside-enterprise-solutions-reference-data-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Risk API
  slug: open-bloomberg-buyside-enterprise-solutions-risk-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Scenario Analysis API
  slug: open-bloomberg-buyside-enterprise-solutions-scenario-analysis-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Stress Testing API
  slug: open-bloomberg-buyside-enterprise-solutions-stress-testing-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Analytics Allocations Yield Curves API
  slug: open-bloomberg-buyside-enterprise-solutions-yield-curves-api
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Order Management API
  slug: open-bloomberg-buyside-order-management
- collection_type: open
  name: Bloomberg Buyside Enterprise Solutions Bloomberg Portfolio API
  slug: open-bloomberg-buyside-portfolio
common:
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/rules/bloomberg-buyside-enterprise-solutions-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-buyside-enterprise-solutions-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/rules/bloomberg-buyside-enterprise-solutions-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bloomberg-buyside-enterprise-solutions-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/json-ld/bloomberg-buyside-enterprise-solutions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-buyside-enterprise-solutions-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/json-ld/bloomberg-buyside-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bloomberg-buyside-context.jsonld
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/vocabulary/bloomberg-buyside-enterprise-solutions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bloomberg-buyside-enterprise-solutions-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/data-model/bloomberg-buyside-enterprise-solutions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bloomberg-buyside-enterprise-solutions-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/errors/bloomberg-buyside-enterprise-solutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bloomberg-buyside-enterprise-solutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/conformance/bloomberg-buyside-enterprise-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bloomberg-buyside-enterprise-solutions-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/well-known/bloomberg-buyside-enterprise-solutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-buyside-enterprise-solutions-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/well-known/bloomberg-buyside-enterprise-solutions-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-buyside-enterprise-solutions-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/well-known/bloomberg-buyside-enterprise-solutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-buyside-enterprise-solutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/hosts/bloomberg-buyside-enterprise-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-buyside-enterprise-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/vendors/bloomberg-buyside-enterprise-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-buyside-enterprise-solutions-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/plans/bloomberg-buyside-enterprise-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-buyside-enterprise-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/rate-limits/bloomberg-buyside-enterprise-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-buyside-enterprise-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/finops/bloomberg-buyside-enterprise-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-buyside-enterprise-solutions-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/capabilities/bloomberg-buyside-enterprise-solutions-capability-edges.yml
  title: Bloomberg Buyside Enterprise Solutions Business Capability Map
  type: CapabilityMap
  url: capabilities/bloomberg-buyside-enterprise-solutions-capability-edges.yml
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: agent
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/agentic-access/bloomberg-buyside-enterprise-solutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bloomberg-buyside-enterprise-solutions-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/security/bloomberg-buyside-enterprise-solutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-buyside-enterprise-solutions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/security/bloomberg-buyside-enterprise-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-buyside-enterprise-solutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/authentication/bloomberg-buyside-enterprise-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bloomberg-buyside-enterprise-solutions-authentication.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bloomberg.com/professional/support/api-library/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/terms/bloomberg-buyside-enterprise-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-buyside-enterprise-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/eligibility/bloomberg-buyside-enterprise-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-buyside-enterprise-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/ai-preferences/bloomberg-buyside-enterprise-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-buyside-enterprise-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-buyside-enterprise-solutions/data-license/bloomberg-buyside-enterprise-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-buyside-enterprise-solutions-data-license.yml
created: '2024-01-01'
description: Bloomberg's enterprise solutions for buy-side firms including asset managers, hedge funds, and institutional investors, providing integrated workflows, data management, portfolio analytics, and trading capabilities.
finops:
- has_sources: false
  method: generated
  name: Bloomberg Buyside Enterprise Solutions Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-buyside-enterprise-solutions-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-buyside-enterprise-solutions.png
json_schemas:
- name: AllocationRequest
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-allocation-request
- name: AllocationResponse
  property_count: 11
  slug: bloomberg-buyside-enterprise-solutions-allocation-response
- name: AmendOrderRequest
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-amend-order-request
- name: AttributionResponse
  property_count: 7
  slug: bloomberg-buyside-enterprise-solutions-attribution-response
- name: Benchmark
  property_count: 6
  slug: bloomberg-buyside-enterprise-solutions-benchmark
- name: BlotterResponse
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-blotter-response
- name: Broker
  property_count: 7
  slug: bloomberg-buyside-enterprise-solutions-broker
- name: CashflowResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-cashflow-response
- name: ComplianceResponse
  property_count: 4
  slug: bloomberg-buyside-enterprise-solutions-compliance-response
- name: ComplianceRule
  property_count: 7
  slug: bloomberg-buyside-enterprise-solutions-compliance-rule
- name: CorporateActionsRequest
  property_count: 4
  slug: bloomberg-buyside-enterprise-solutions-corporate-actions-request
- name: CorporateActionsResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-corporate-actions-response
- name: CreateOrderRequest
  property_count: 13
  slug: bloomberg-buyside-enterprise-solutions-create-order-request
- name: CreatePortfolioRequest
  property_count: 7
  slug: bloomberg-buyside-enterprise-solutions-create-portfolio-request
- name: DerivativePricingRequest
  property_count: 7
  slug: bloomberg-buyside-enterprise-solutions-derivative-pricing-request
- name: DerivativePricingResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-derivative-pricing-response
- name: Execution
  property_count: 14
  slug: bloomberg-buyside-enterprise-solutions-execution
- name: FieldSearchResponse
  property_count: 2
  slug: bloomberg-buyside-enterprise-solutions-field-search-response
- name: FixedIncomeRequest
  property_count: 4
  slug: bloomberg-buyside-enterprise-solutions-fixed-income-request
- name: FixedIncomeResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-fixed-income-response
- name: GreeksResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-greeks-response
- name: HistoricalDataRequest
  property_count: 9
  slug: bloomberg-buyside-enterprise-solutions-historical-data-request
- name: HistoricalDataResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-historical-data-response
- name: Holding
  property_count: 12
  slug: bloomberg-buyside-enterprise-solutions-holding
- name: MarketDataRequest
  property_count: 2
  slug: bloomberg-buyside-enterprise-solutions-market-data-request
- name: MarketDataResponse
  property_count: 2
  slug: bloomberg-buyside-enterprise-solutions-market-data-response
- name: Order
  property_count: 21
  slug: bloomberg-buyside-enterprise-solutions-order
- name: PerformanceResponse
  property_count: 11
  slug: bloomberg-buyside-enterprise-solutions-performance-response
- name: Portfolio
  property_count: 13
  slug: bloomberg-buyside-enterprise-solutions-portfolio
- name: ReferenceDataRequest
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-reference-data-request
- name: ReferenceDataResponse
  property_count: 1
  slug: bloomberg-buyside-enterprise-solutions-reference-data-response
- name: RiskResponse
  property_count: 10
  slug: bloomberg-buyside-enterprise-solutions-risk-response
- name: ScenarioRequest
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-scenario-request
- name: ScenarioResponse
  property_count: 6
  slug: bloomberg-buyside-enterprise-solutions-scenario-response
- name: SecuritySearchResponse
  property_count: 2
  slug: bloomberg-buyside-enterprise-solutions-security-search-response
- name: StressScenario
  property_count: 6
  slug: bloomberg-buyside-enterprise-solutions-stress-scenario
- name: StressTestRequest
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-stress-test-request
- name: StressTestResponse
  property_count: 3
  slug: bloomberg-buyside-enterprise-solutions-stress-test-response
- name: UpdateHoldingsRequest
  property_count: 2
  slug: bloomberg-buyside-enterprise-solutions-update-holdings-request
- name: UpdatePortfolioRequest
  property_count: 5
  slug: bloomberg-buyside-enterprise-solutions-update-portfolio-request
- name: YieldCurveData
  property_count: 6
  slug: bloomberg-buyside-enterprise-solutions-yield-curve-data
- name: YieldCurveSummary
  property_count: 5
  slug: bloomberg-buyside-enterprise-solutions-yield-curve-summary
- name: Bloomberg Buyside Order
  property_count: 23
  slug: bloomberg-buyside-order
- name: Bloomberg Buyside Portfolio
  property_count: 14
  slug: bloomberg-buyside-portfolio
- name: Bloomberg Buyside Security
  property_count: 21
  slug: bloomberg-buyside-security
jsonld:
- class_count: 0
  name: Bloomberg Buyside Context
  property_count: 9
  slug: bloomberg-buyside-context
- class_count: 52
  name: Bloomberg Buyside Enterprise Solutions Context
  property_count: 140
  slug: bloomberg-buyside-enterprise-solutions-context
layout: provider
modified: '2026-09-16'
name: Bloomberg Buyside Enterprise Solutions
nav: Providers
network: true
overview: 'Bloomberg Buyside Enterprise Solutions publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Allocations API, Benchmarks API, Blotters API, and 21 more. Tagged areas include Analytics, Asset Management, Buy-Side, Financial Services, and Market Data.


  The Bloomberg Buyside Enterprise Solutions catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Bloomberg Buyside Enterprise Solutions'' developer surface includes authentication, getting-started guide, support, and 29 more developer resources.'
plans:
- name: Bloomberg Buyside Enterprise Solutions Plans Pricing
  plan_count: 3
  slug: bloomberg-buyside-enterprise-solutions-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Bloomberg Buyside Enterprise Solutions Rate Limits
  slug: bloomberg-buyside-enterprise-solutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Bloomberg Buyside Enterprise Solutions — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: bloomberg-buyside-enterprise-solutions-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bloomberg Buyside Enterprise Solutions API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: bloomberg-buyside-enterprise-solutions-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.41
  coverage:
    artifact_dirs: 31
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bloomberg-buyside-enterprise-solutions/bloomberg-buyside-enterprise-solutions-2026-07-25T203359.png
security:
- kind: authentication
  name: Bloomberg Buyside Enterprise Solutions Authentication
  slug: bloomberg-buyside-enterprise-solutions-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bloomberg Buyside Enterprise Solutions Domain Security
  slug: bloomberg-buyside-enterprise-solutions-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Buyside Enterprise Solutions Vulnerability Disclosure
  slug: bloomberg-buyside-enterprise-solutions-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-buyside-enterprise-solutions
tags:
- Analytics
- Asset Management
- Buy-Side
- Financial Services
- Market Data
- Portfolio Management
- Trading
website: https://bloomberg.com
---
