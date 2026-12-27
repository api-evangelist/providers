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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ExchangeRate-API Agentic Access
  operation_count: 17
  slug: exchangerate-api-agentic-access
  summary_line: 17 operations
api_count: 4
apis:
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Pair conversion enriched with target currency locale, name, symbol, and flag (Business / Volume plans only).
  name: ExchangeRate-API Enriched Data API
  phrasing_intents:
  - id: getEnrichedPair
    intent: Get an exchange rate with target currency metadata
    question: What is the exchange rate from EUR to GBP, along with the currency name and symbol?
  phrasing_ops: 1
  slug: exchangerate-api-enriched-data-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Historical exchange rates for a specific date back to 1990 (Pro / Business / Volume plans only).
  name: ExchangeRate-API Historical Rates API
  phrasing_intents:
  - id: getHistoricalRates
    intent: Get historical exchange rates for a date
    question: What were the exchange rates for USD on 2023-12-25?
  - id: getHistoricalRatesWithAmount
    intent: Convert an amount using historical rates
    question: How much was 100 USD worth in other currencies on a past date?
  phrasing_ops: 2
  slug: exchangerate-api-historical-rates-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Standard endpoint returning latest exchange rates from a base currency to all supported currencies.
  name: ExchangeRate-API Latest Rates API
  phrasing_intents:
  - id: getLatestRates
    intent: Get latest exchange rates from a base currency
    question: What are today's exchange rates starting from US dollars?
  phrasing_ops: 1
  slug: exchangerate-api-latest-rates-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Free no-key endpoint with once-daily rates and attribution requirement.
  name: ExchangeRate-API Open Access API
  phrasing_intents:
  - id: getOpenAccessLatest
    intent: Get latest exchange rates via Open Access
    question: Can I get the latest exchange rates for a base currency without an API key?
  phrasing_ops: 1
  slug: exchangerate-api-open-access-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Direct currency-to-currency exchange rate and optional amount conversion.
  name: ExchangeRate-API Pair Conversion API
  phrasing_intents:
  - id: getPairConversion
    intent: Get the exchange rate between two currencies
    question: What is the current exchange rate from USD to EUR?
  - id: getPairConversionWithAmount
    intent: Convert an amount from one currency to another
    question: How many euros is 100 US dollars right now?
  phrasing_ops: 2
  slug: exchangerate-api-pair-conversion-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Inspect the remaining request quota for the API key.
  name: ExchangeRate-API Quota API
  phrasing_intents:
  - id: getQuota
    intent: Check my API request quota
    question: How many API requests do I have left this billing window?
  phrasing_ops: 1
  slug: exchangerate-api-quota-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: List of all supported ISO 4217 currency codes with their full names.
  name: ExchangeRate-API Supported Codes API
  phrasing_intents:
  - id: getSupportedCodes
    intent: List all supported currency codes
    question: Which ISO 4217 currency codes does ExchangeRate-API support?
  phrasing_ops: 1
  slug: exchangerate-api-supported-codes-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: API quota and account information
  name: ExchangeRate-API Account API
  phrasing_intents:
  - id: getQuota
    intent: Check my remaining API request quota
    question: How many API requests do I have left this billing period?
  phrasing_ops: 1
  slug: exchangerate-api-account-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Supported currency codes and metadata
  name: ExchangeRate-API Currencies API
  phrasing_intents:
  - id: getSupportedCodes
    intent: List all supported currency codes
    question: Which ISO 4217 codes does ExchangeRate-API support?
  phrasing_ops: 1
  slug: exchangerate-api-currencies-api
- baseURL: https://api.exchangerate-api.com/v4
  baseurl_source: declared
  description: The Latest API from ExchangeRate-API — 1 operation(s) for latest.
  name: ExchangeRate-API Latest API
  phrasing_intents:
  - id: getLatestByBaseCurrency
    intent: Get the latest exchange rates for a base currency
    question: What are the latest exchange rates against the US dollar?
  phrasing_ops: 1
  slug: exchangerate-api-latest-api
- baseURL: https://v6.exchangerate-api.com/v6
  baseurl_source: declared
  description: Real-time and historical currency exchange rate endpoints
  name: ExchangeRate-API Exchange Rates API
  phrasing_intents:
  - id: getLatestRates
    intent: Get latest exchange rates for a base currency
    question: What are today's exchange rates for USD against every other currency?
  - id: getLatestRatesBearer
    intent: Get latest exchange rates with Bearer token
    question: Can I fetch today's exchange rates using a Bearer token instead of an API key in the path?
  - id: getPairRate
    intent: Get the conversion rate between two currencies
    question: How many Japanese yen is one US dollar right now?
  - id: getPairConversion
    intent: Convert an amount between two currencies
    question: How much is 100 US dollars in Japanese yen?
  - id: getHistoricalRates
    intent: Get past exchange rates for a specific day
    question: What were the exchange rates on January 1, 2020?
  phrasing_ops: 5
  slug: exchangerate-api-exchange-rates-api
arazzos:
- description: Discover supported currencies, pull latest rates, then convert a specific pair.
  name: ExchangeRate-API Codes to Conversion
  slug: exchangerate-api-codes-to-conversion-workflow
- description: Build a display-ready conversion with currency name, symbol, and flag.
  name: ExchangeRate-API Enriched Pair Display
  slug: exchangerate-api-enriched-pair-display-workflow
- description: Convert an amount as it would have valued on a specific past date.
  name: ExchangeRate-API Historical Amount Conversion
  slug: exchangerate-api-historical-amount-conversion-workflow
- description: Compare a base currency's latest rates against its rates on a past date.
  name: ExchangeRate-API Latest vs Historical
  slug: exchangerate-api-latest-vs-historical-workflow
- description: Validate currencies against supported codes, then convert a specific amount.
  name: ExchangeRate-API Pair Amount Conversion
  slug: exchangerate-api-pair-amount-conversion-workflow
- description: Check remaining quota, then use the keyed endpoint or fall back to open access.
  name: ExchangeRate-API Quota Guarded Rates
  slug: exchangerate-api-quota-guarded-rates-workflow
artifact_total: 96
collections:
- collection_type: postman
  name: ExchangeRate-API
  slug: postman-exchangerate-api
- collection_type: open
  name: ExchangeRate Enriched Data API
  slug: open-exchangerate-api-enriched-data-api
- collection_type: open
  name: ExchangeRate Enriched Data Historical Rates API
  slug: open-exchangerate-api-historical-rates-api
- collection_type: open
  name: ExchangeRate Enriched Data Latest Rates API
  slug: open-exchangerate-api-latest-rates-api
- collection_type: open
  name: ExchangeRate Enriched Data Open Access API
  slug: open-exchangerate-api-open-access-api
- collection_type: open
  name: ExchangeRate Enriched Data Pair Conversion API
  slug: open-exchangerate-api-pair-conversion-api
- collection_type: open
  name: ExchangeRate Enriched Data Quota API
  slug: open-exchangerate-api-quota-api
- collection_type: open
  name: ExchangeRate Enriched Data Supported Codes API
  slug: open-exchangerate-api-supported-codes-api
- collection_type: open
  name: ExchangeRate-API
  slug: open-exchangerate-api
common:
- group: design
  href: https://artifacts.apis.io/exchangerate-api/rules/exchangerate-api-rules.yml
  title: ''
  type: Spectral
  url: rules/exchangerate-api-rules.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/rules/exchangerate-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/exchangerate-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/json-ld/exchangerate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exchangerate-context.jsonld
- group: design
  href: https://artifacts.apis.io/exchangerate-api/data-model/exchangerate-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exchangerate-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/errors/exchangerate-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exchangerate-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/conformance/exchangerate-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exchangerate-api-conformance.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/overlays/exchangerate-api-account-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/exchangerate-api-account-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/a2a/exchangerate-api-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/exchangerate-api-a2a.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-api/well-known/exchangerate-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exchangerate-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/hosts/exchangerate-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exchangerate-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/exchangerate-api/integrations/exchangerate-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exchangerate-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/vendors/exchangerate-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exchangerate-api-vendors.yml
- group: build
  href: https://artifacts.apis.io/exchangerate-api/packages/exchangerate-api-packages.yml
  title: ''
  type: Packages
  url: packages/exchangerate-api-packages.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/capabilities/exchangerate-api-capability-edges.yml
  title: ExchangeRate-API Business Capability Map
  type: CapabilityMap
  url: capabilities/exchangerate-api-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-api/agentic-access/exchangerate-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exchangerate-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/exchangerate-api/security/exchangerate-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exchangerate-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/exchangerate-api/authentication/exchangerate-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exchangerate-api-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/exchangerate-api/overview
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-codes-to-conversion-workflow.yml
  title: ExchangeRate-API Codes to Conversion
  type: Arazzo
  url: arazzo/exchangerate-api-codes-to-conversion-workflow.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-enriched-pair-display-workflow.yml
  title: ExchangeRate-API Enriched Pair Display
  type: Arazzo
  url: arazzo/exchangerate-api-enriched-pair-display-workflow.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-historical-amount-conversion-workflow.yml
  title: ExchangeRate-API Historical Amount Conversion
  type: Arazzo
  url: arazzo/exchangerate-api-historical-amount-conversion-workflow.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-latest-vs-historical-workflow.yml
  title: ExchangeRate-API Latest vs Historical
  type: Arazzo
  url: arazzo/exchangerate-api-latest-vs-historical-workflow.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-pair-amount-conversion-workflow.yml
  title: ExchangeRate-API Pair Amount Conversion
  type: Arazzo
  url: arazzo/exchangerate-api-pair-amount-conversion-workflow.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/arazzo/exchangerate-api-quota-guarded-rates-workflow.yml
  title: ExchangeRate-API Quota Guarded Rates
  type: Arazzo
  url: arazzo/exchangerate-api-quota-guarded-rates-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.exchangerate-api.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.exchangerate-api.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://www.exchangerate-api.com/docs/overview
- group: docs
  href: https://artifacts.apis.io/exchangerate-api/openapi/_original/exchangerate-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/exchangerate-api-openapi.yml
- group: docs
  href: https://artifacts.apis.io/exchangerate-api/json-schema/exchangerate-api-error-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/exchangerate-api-error-schema.json
- group: design
  href: https://artifacts.apis.io/exchangerate-api/json-structure/exchangerate-api-error-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/exchangerate-api-error-structure.json
- group: design
  href: https://artifacts.apis.io/exchangerate-api/json-ld/exchangerate-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exchangerate-api-context.jsonld
- group: build
  href: https://artifacts.apis.io/exchangerate-api/examples/exchangerate-api-error-example.json
  title: ''
  type: Examples
  url: examples/exchangerate-api-error-example.json
- group: design
  href: https://artifacts.apis.io/exchangerate-api/vocabulary/exchangerate-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exchangerate-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-api/rules/exchangerate-api-rules.yml
  title: ''
  type: SpectralRules
  url: rules/exchangerate-api-rules.yml
- group: commercial
  href: https://artifacts.apis.io/exchangerate-api/plans/exchangerate-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exchangerate-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/exchangerate-api/rate-limits/exchangerate-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exchangerate-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exchangerate-api/finops/exchangerate-api-finops.yml
  title: ''
  type: FinOps
  url: finops/exchangerate-api-finops.yml
- group: auth
  title: ''
  type: Authentication
  url: https://www.exchangerate-api.com/docs/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exchangerate-api.com/#pricing
- group: start
  title: ''
  type: Signup
  url: https://app.exchangerate-api.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.exchangerate-api.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exchangerate-api.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.exchangerate-api.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://www.exchangerate-api.com/contact
- group: build
  title: Python Documentation
  type: SDKs
  url: https://www.exchangerate-api.com/docs/python-currency-api
- group: build
  title: Node.js Community SDK
  type: SDKs
  url: https://github.com/EloquentStudio/exchangerate-api-node
- group: agent
  title: Community ExchangeRate MCP Server
  type: MCPServer
  url: https://lobehub.com/mcp/mazezen-mcp-exchange-rate
- group: commercial
  href: https://artifacts.apis.io/exchangerate-api/terms/exchangerate-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exchangerate-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-api/eligibility/exchangerate-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exchangerate-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/exchangerate-api/data-license/exchangerate-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exchangerate-api-data-license.yml
created: '2026-05-28'
description: ExchangeRate-API is a currency exchange rates API providing authoritative daily and intraday foreign exchange rates for 161 currencies. The v6 surface includes Latest, Pair, Enriched, Historical, Supported Codes, and Quota endpoints, plus a no-API-key Open Access endpoint at open.er-api.com that requires attribution.
examples:
- key_count: 4
  name: ExchangeRate-API Error Example
  slug: exchangerate-api-error-example
- key_count: 2
  name: ExchangeRate-API Get Enriched Pair Example
  slug: exchangerate-api-get-enriched-pair-example
- key_count: 2
  name: ExchangeRate-API Get Historical Rates Example
  slug: exchangerate-api-get-historical-rates-example
- key_count: 2
  name: ExchangeRate-API Get Historical Rates With Amount Example
  slug: exchangerate-api-get-historical-rates-with-amount-example
- key_count: 2
  name: ExchangeRate-API Get Latest Rates Example
  slug: exchangerate-api-get-latest-rates-example
- key_count: 2
  name: ExchangeRate-API Get Open Access Latest Example
  slug: exchangerate-api-get-open-access-latest-example
- key_count: 2
  name: ExchangeRate-API Get Pair Conversion Example
  slug: exchangerate-api-get-pair-conversion-example
- key_count: 2
  name: ExchangeRate-API Get Pair Conversion With Amount Example
  slug: exchangerate-api-get-pair-conversion-with-amount-example
- key_count: 2
  name: ExchangeRate-API Get Quota Example
  slug: exchangerate-api-get-quota-example
- key_count: 2
  name: ExchangeRate-API Get Supported Codes Example
  slug: exchangerate-api-get-supported-codes-example
features:
- description: Get latest exchange rates from a base currency to all 161 supported currencies.
  name: Latest Rates
- description: Direct currency-to-currency rate lookup with optional amount conversion.
  name: Pair Conversion
- description: Pair conversion plus target currency locale, name, symbol, and flag.
  name: Enriched Data
- description: Exchange rates for any date back to 1990 (with full coverage from 2021).
  name: Historical Rates
- description: Full ISO 4217 currency code listing with names.
  name: Supported Codes
- description: No-API-key endpoint at open.er-api.com with once-daily updates and attribution.
  name: Open Access Endpoint
- description: Pingdom-measured uptime exceeded 99.99% during 2024.
  name: 99.99% Uptime SLA
- description: Comprehensive coverage of world fiat currencies.
  name: 161 Supported Currencies
finops:
- has_sources: true
  method: derived
  name: ExchangeRate-API Finops
  primary_unit: subscription
  service_category: ''
  slug: exchangerate-api-finops
  template: false
- has_sources: false
  method: generated
  name: Exchangerate Finops
  primary_unit: ''
  service_category: ''
  slug: exchangerate-finops
  template: true
image: https://www.exchangerate-api.com/img/logo.svg
integrations:
- description: Use ExchangeRate-API from Python applications via the documented HTTP API.
  name: Python
- description: Community Node.js SDK published by EloquentStudio for first-class JavaScript integration.
  name: Node.js
- description: Documented sample code for major server-side languages on the ExchangeRate-API docs site.
  name: PHP / Java / Ruby / C# / Perl / Objective-C
- description: Pull rates into Google Sheets and Excel via HTTP request functions.
  name: Spreadsheets
- description: Community-built Model Context Protocol servers expose ExchangeRate-API as a tool for LLM agents such as Claude.
  name: MCP Servers
json_schemas:
- name: EnrichedPairResponse
  property_count: 11
  slug: exchangerate-api-enriched
- name: ErrorResponse
  property_count: 4
  slug: exchangerate-api-error
- name: HistoricalRatesResponse
  property_count: 9
  slug: exchangerate-api-historical-rates-response
- name: HistoricalRatesResponse
  property_count: 10
  slug: exchangerate-api-historical
- name: LatestRatesResponse
  property_count: 9
  slug: exchangerate-api-latest-rates-response
- name: LatestRatesResponse
  property_count: 9
  slug: exchangerate-api-latest-rates
- name: OpenAccessResponse
  property_count: 11
  slug: exchangerate-api-open-access
- name: PairConversionResponse
  property_count: 11
  slug: exchangerate-api-pair-conversion-response
- name: PairRateResponse
  property_count: 10
  slug: exchangerate-api-pair-rate-response
- name: PairResponse
  property_count: 11
  slug: exchangerate-api-pair
- name: QuotaResponse
  property_count: 6
  slug: exchangerate-api-quota
- name: SupportedCodesResponse
  property_count: 4
  slug: exchangerate-api-supported-codes
- name: ExchangeRate-API Schemas
  property_count: 0
  slug: exchangerate
json_structures:
- name: ExchangeRate-API Enriched Structure
  property_count: 11
  slug: exchangerate-api-enriched-structure
- name: ExchangeRate-API Error Structure
  property_count: 4
  slug: exchangerate-api-error-structure
- name: ExchangeRate-API Historical Structure
  property_count: 10
  slug: exchangerate-api-historical-structure
- name: ExchangeRate-API Latest Rates Structure
  property_count: 9
  slug: exchangerate-api-latest-rates-structure
- name: ExchangeRate-API Open Access Structure
  property_count: 11
  slug: exchangerate-api-open-access-structure
- name: ExchangeRate-API Pair Structure
  property_count: 11
  slug: exchangerate-api-pair-structure
- name: ExchangeRate-API Quota Structure
  property_count: 6
  slug: exchangerate-api-quota-structure
- name: ExchangeRate-API Supported Codes Structure
  property_count: 4
  slug: exchangerate-api-supported-codes-structure
jsonld:
- class_count: 0
  name: Exchangerate Api Context
  property_count: 32
  slug: exchangerate-api-context
- class_count: 10
  name: Exchangerate Context
  property_count: 13
  slug: exchangerate-context
layout: provider
mcp_servers:
- description: ''
  name: Community ExchangeRate MCP Server
  slug: community-exchangerate-mcp-server
modified: '2026-05-29'
name: ExchangeRate-API
nav: Providers
network: true
overview: 'ExchangeRate-API publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Enriched Data API, Historical Rates API, Latest Rates API, and 8 more. Tagged areas include Foreign Exchange, Financial Data, Currency Conversion, Public APIs, and Forex Data.


  The ExchangeRate-API catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  ExchangeRate-API''s developer surface includes authentication, documentation, API reference, code examples, pricing, signup flow, support, and 43 more developer resources.'
plans:
- name: ExchangeRate-API Plans Pricing
  plan_count: 6
  slug: exchangerate-api-plans-pricing
- name: ExchangeRate-API Price Estimates
  plan_count: 0
  slug: exchangerate-api-price-estimates
- name: Exchangerate Plans Pricing
  plan_count: 4
  slug: exchangerate-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: ExchangeRate-API Rate Limits
  slug: exchangerate-api-rate-limits
- limit_count: 4
  name: Exchangerate Rate Limits
  slug: exchangerate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ExchangeRate-API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: exchangerate-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: ExchangeRate-API API Rules
  rule_count: 8
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 1
  slug: exchangerate-api-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 56.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.95
  coverage:
    artifact_dirs: 41
    catalog_earned: 85.8
    catalog_earned_first_party: 12.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 28.0
    contract_quality: 83.7
    developer_ergonomics: 40.7
    discoverability: 82.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 63.6
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/exchangerate-api/exchangerate-api-2026-06-20T180923.png
security:
- kind: authentication
  name: ExchangeRate-API Authentication
  slug: exchangerate-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ExchangeRate-API Domain Security
  slug: exchangerate-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: exchangerate-api
solutions:
- description: Self-serve evaluation with 1,500 requests/month and daily updates.
  name: Free Tier
- description: Production-grade tier with 30,000 requests/month and hourly updates.
  name: Pro Tier
- description: Higher-volume tier with 125,000 requests/month, 5-minute updates, and Enriched Data access.
  name: Business Tier
- description: Highest-volume tier for high-traffic applications and aggregators.
  name: Volume Tier
tags:
- Foreign Exchange
- Financial Data
- Currency Conversion
- Public APIs
- Forex Data
- E-Commerce
- Dashboards
- Spreadsheets
use_cases:
- description: Show product prices in the visitor's local currency on storefronts and checkout pages.
  name: E-commerce Multi-currency Display
- description: Convert invoice totals to the customer's billing currency at the time of invoice issuance.
  name: Cross-border Invoicing
- description: Translate revenues, costs, and balances across currencies for consolidated reporting.
  name: Financial Reporting
- description: Show flights, hotels, and packages in the user's home currency.
  name: Travel & Booking Platforms
- description: Convert account balances and transactions across currencies for travel and expense tracking.
  name: Personal Finance Apps
- description: Expose currency conversion to AI agents via MCP servers and tool-use frameworks.
  name: AI / LLM Agent Currency Tools
- description: Use 30+ years of historical rates to backtest trading strategies and FX exposure scenarios.
  name: Historical Backtesting
website: https://www.exchangerate-api.com
---
