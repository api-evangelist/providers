---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: ecommercedataapi-com Agentic Access
  operation_count: 46
  slug: ecommercedataapi-com-agentic-access
  summary_line: 46 operations · 46 acting
api_count: 1
apis:
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Amazon Keywords API from ecommercedataapi-com — 12 operation(s) for amazon keywords.
  name: ecommercedataapi-com Amazon Keywords API
  phrasing_intents:
  - id: amazonKeywordsMiner
    intent: Mine keyword opportunities for a product
    question: What are the keyword opportunities for a product on Amazon?
  - id: amazonKeywordsResearch
    intent: Research keyword demand and competition
    question: What is the search volume and purchase rate for a keyword?
  - id: amazonKeywordsResearchTrends
    intent: Get historical keyword research metrics
    question: How has a keyword's search volume trended over time?
  - id: amazonKeywordsGoogleTrends
    intent: Get Google search interest for a keyword
    question: How much search interest does a keyword have on Google?
  - id: amazonKeywordsTrafficStats
    intent: Get traffic keyword stats for an ASIN
    question: What keywords drive the most traffic to an ASIN?
  - id: amazonKeywordsReverseLookup
    intent: Reverse lookup traffic keywords for an ASIN
    question: Which keywords rank for an ASIN and how much traffic do they get?
  - id: amazonKeywordsAbaWeekly
    intent: Research weekly Brand Analytics keywords
    question: What are the weekly keyword metrics for my brand?
  - id: amazonKeywordsAbaMonthly
    intent: Research monthly Brand Analytics keywords
    question: What are the monthly keyword metrics for my brand?
  phrasing_ops: 12
  slug: ecommercedataapi-com-amazon-keywords-api
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Amazon Markets API from ecommercedataapi-com — 14 operation(s) for amazon markets.
  name: ecommercedataapi-com Amazon Markets API
  phrasing_intents:
  - id: amazonMarketsResearch
    intent: Research a category market for demand and competition
    question: Which Amazon category markets have the most demand and fewest competitors?
  - id: amazonMarketsStatistics
    intent: Get summary statistics for a category market
    question: What are the overall summary statistics for a category market?
  - id: amazonMarketsProductConcentration
    intent: Measure product concentration in a category
    question: How concentrated are the products in a category?
  - id: amazonMarketsBrandConcentration
    intent: Measure brand concentration in a category
    question: Which brands dominate a category?
  - id: amazonMarketsSellerConcentration
    intent: Measure seller concentration in a category
    question: How many sellers dominate a category?
  - id: amazonMarketsSellerTypeDistribution
    intent: Get fulfillment and seller-type share for a category
    question: What share of a category's sales come from FBA versus FBM sellers?
  - id: amazonMarketsSellerCountryDistribution
    intent: Get seller country distribution for a category
    question: Which countries do the sellers in a category come from?
  - id: amazonMarketsDemandTrends
    intent: Get category-level product demand trends
    question: How has product demand in a category trended over time?
  phrasing_ops: 14
  slug: ecommercedataapi-com-amazon-markets-api
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Amazon Products API from ecommercedataapi-com — 12 operation(s) for amazon products.
  name: ecommercedataapi-com Amazon Products API
  phrasing_intents:
  - id: amazonProductsSearch
    intent: Search Amazon products by keyword or ASIN
    question: How do I find Amazon products by keyword?
  - id: amazonProductsResearch
    intent: Research Amazon products with filters
    question: How do I find products with a Best Seller badge?
  - id: amazonProductsDetails
    intent: Get Amazon product details
    question: How do I get the price, rating and category of one Amazon product?
  - id: amazonProductsCategories
    intent: Search Amazon product categories
    question: How do I find the category path for a product?
  - id: amazonProductsHistory
    intent: Get a product's price, rank and rating history
    question: How has a product's price and Best Seller rank changed over time?
  - id: amazonProductsReviews
    intent: Get a product's reviews
    question: How do I read the reviews for an Amazon product?
  - id: amazonProductsBsrSalesEstimate
    intent: Estimate sales from a product's BSR rank
    question: How many units does a product sell if it ranks at a given Best Seller rank?
  - id: amazonProductsSalesEstimate
    intent: Get current and historical sales estimates for an ASIN
    question: How many units is a product selling right now?
  phrasing_ops: 12
  slug: ecommercedataapi-com-amazon-products-api
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Amazon Traffic API from ecommercedataapi-com — 3 operation(s) for amazon traffic.
  name: ecommercedataapi-com Amazon Traffic API
  phrasing_intents:
  - id: amazonTrafficRelatedProductsStats
    intent: Get related-product traffic stats for an ASIN
    question: How much traffic do the products related to my ASIN get?
  - id: amazonTrafficRelatedProducts
    intent: Get related products and their traffic positions
    question: Which products are related to my ASIN and what traffic positions do they hold?
  - id: amazonTrafficSources
    intent: Break down traffic sources for an ASIN or keyword
    question: Where does traffic to my ASIN come from?
  phrasing_ops: 3
  slug: ecommercedataapi-com-amazon-traffic-api
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Global Trademarks API from ecommercedataapi-com — 4 operation(s) for global trademarks.
  name: ecommercedataapi-com Global Trademarks API
  phrasing_intents:
  - id: globalTrademarksStatistics
    intent: Get aggregate trademark statistics by office
    question: How many trademarks are registered in the USPTO for a given brand name?
  - id: globalTrademarksSearch
    intent: Search global trademark records
    question: Which trademark records exist for a brand name in a given country?
  - id: globalTrademarksDetails
    intent: Get a trademark record by identifier
    question: What are the details of a specific trademark record?
  - id: globalTrademarksCoverage
    intent: List supported trademark offices and countries
    question: Which countries and trademark offices does the global trademark data cover?
  phrasing_ops: 4
  slug: ecommercedataapi-com-global-trademarks-api
- baseURL: https://ecommercedataapi.com
  baseurl_source: declared
  description: The Tools API from ecommercedataapi-com — 1 operation(s) for tools.
  name: ecommercedataapi-com Tools API
  phrasing_intents:
  - id: toolsImageText
    intent: Recognize text in an image
    question: Can I extract Chinese or Latin text from a product image?
  phrasing_ops: 1
  slug: ecommercedataapi-com-tools-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/ecommercedataapi-com/capabilities/ecommercedataapi-com-capability-edges.yml
  title: ecommercedataapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ecommercedataapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecommercedataapi-com/agentic-access/ecommercedataapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecommercedataapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ecommercedataapi-com/rate-limits/ecommercedataapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecommercedataapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecommercedataapi-com/plans/ecommercedataapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecommercedataapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/rules/ecommercedataapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ecommercedataapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/json-ld/ecommercedataapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecommercedataapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/vocabulary/ecommercedataapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecommercedataapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecommercedataapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/data-model/ecommercedataapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecommercedataapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/errors/ecommercedataapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecommercedataapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecommercedataapi-com/conformance/ecommercedataapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecommercedataapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecommercedataapi-com/llms/ecommercedataapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecommercedataapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/ecommercedataapi-com/mcp/ecommercedataapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ecommercedataapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ecommercedataapi-com/mcp/ecommercedataapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ecommercedataapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecommercedataapi-com/well-known/ecommercedataapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecommercedataapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecommercedataapi-com/hosts/ecommercedataapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecommercedataapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecommercedataapi-com/vendors/ecommercedataapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecommercedataapi-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://ecommercedataapi.com/sign-up
- group: auth
  href: https://artifacts.apis.io/ecommercedataapi-com/security/ecommercedataapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecommercedataapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecommercedataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ecommercedataapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ecommercedataapi.com/docs/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://ecommercedataapi.com/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ecommercedataapi.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://ecommercedataapi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ecommercedataapi.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecommercedataapi.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://ecommercedataapi.com/contact
- group: commercial
  href: https://artifacts.apis.io/ecommercedataapi-com/terms/ecommercedataapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecommercedataapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecommercedataapi-com/privacy/ecommercedataapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecommercedataapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecommercedataapi-com/eligibility/ecommercedataapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ecommercedataapi-com-eligibility.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://ecommercedataapi.com/openapi.json
  - status: 401
    url: https://ecommercedataapi.com/mcp
  - status: 200
    url: https://ecommercedataapi.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Ecommerce Data API provides Amazon ecommerce data APIs for product, keyword, market, sales, reviews, traffic, and trademark research. It enables developers to build product selection tools, market analysis, and automated workflows across multiple languages. The service offers comprehensive endpoints for retrieving product details, keyword rankings, sales volumes, customer reviews, traffic metrics, and trademark information, supporting both Chinese and international markets.
finops:
- has_sources: true
  method: derived
  name: ecommercedataapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: ecommercedataapi-com-finops
  template: true
image: https://ecommercedataapi.com/logo.svg
json_schemas:
- name: AmazonKeywordsAbaWeeklyRequest
  property_count: 32
  slug: ecommercedataapi-com-amazon-keywords-aba-weekly-request
- name: AmazonKeywordsExpandRequest
  property_count: 43
  slug: ecommercedataapi-com-amazon-keywords-expand-request
- name: AmazonKeywordsMinerRequest
  property_count: 44
  slug: ecommercedataapi-com-amazon-keywords-miner-request
- name: AmazonKeywordsResearchRequest
  property_count: 45
  slug: ecommercedataapi-com-amazon-keywords-research-request
- name: AmazonMarketsResearchRequest
  property_count: 71
  slug: ecommercedataapi-com-amazon-markets-research-request
- name: AmazonProductsResearchRequest
  property_count: 64
  slug: ecommercedataapi-com-amazon-products-research-request
- name: AmazonTrafficRelatedProductsRequest
  property_count: 8
  slug: ecommercedataapi-com-amazon-traffic-related-products-request
- name: AmazonTrafficRelatedProductsStatsRequest
  property_count: 4
  slug: ecommercedataapi-com-amazon-traffic-related-products-stats-request
- name: AmazonTrafficSourcesRequest
  property_count: 7
  slug: ecommercedataapi-com-amazon-traffic-sources-request
- name: GlobalTrademarksCoverageRequest
  property_count: 0
  slug: ecommercedataapi-com-global-trademarks-coverage-request
- name: GlobalTrademarksDetailsRequest
  property_count: 3
  slug: ecommercedataapi-com-global-trademarks-details-request
- name: GlobalTrademarksSearchRequest
  property_count: 13
  slug: ecommercedataapi-com-global-trademarks-search-request
- name: GlobalTrademarksStatisticsRequest
  property_count: 3
  slug: ecommercedataapi-com-global-trademarks-statistics-request
- name: ToolsImageTextMultipartRequest
  property_count: 5
  slug: ecommercedataapi-com-tools-image-text-multipart-request
- name: ToolsImageTextRequest
  property_count: 4
  slug: ecommercedataapi-com-tools-image-text-request
jsonld:
- class_count: 48
  name: Ecommercedataapi Com Context
  property_count: 262
  slug: ecommercedataapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at ecommercedataapi.com requiring OAuth.
  name: ecommercedataapi-com MCP Server
  slug: ecommercedataapi-com-mcp-yml
modified: '2026-10-30'
name: ecommercedataapi-com
nav: Providers
network: true
overview: 'ecommercedataapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Amazon Keywords API, Amazon Markets API, Amazon Products API, and 3 more. Tagged areas include Company, E-Commerce, Data, Amazon, and Market Research.


  The ecommercedataapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ecommercedataapi-com''s developer surface includes signup flow, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: ecommercedataapi-com Plans Pricing
  plan_count: 1
  slug: ecommercedataapi-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: ecommercedataapi-com Rate Limits
  slug: ecommercedataapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: ecommercedataapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: ecommercedataapi-com-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.23
  coverage:
    artifact_dirs: 41
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecommercedataapi-com/ecommercedataapi-com-2026-11-03T131307.png
security:
- kind: authentication
  name: ecommercedataapi-com Authentication
  slug: ecommercedataapi-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ecommercedataapi-com Domain Security
  slug: ecommercedataapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: product-search
  slug: ecommercedataapi-com-product-search
  url: https://artifacts.apis.io/ecommercedataapi-com/skills/ecommercedataapi-com-product-search.md
slug: ecommercedataapi-com
tags:
- Company
- E-Commerce
- Data
- Amazon
- Market Research
website: https://ecommercedataapi.com/
---
