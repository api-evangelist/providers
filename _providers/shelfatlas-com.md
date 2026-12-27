---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: shelfatlas-com Agentic Access
  operation_count: 24
  slug: shelfatlas-com-agentic-access
  summary_line: 24 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Chains API from shelfatlas-com — 1 operation(s) for chains.
  name: shelfatlas-com Chains API
  phrasing_intents:
  - id: listChains
    intent: List retail chains in the catalog
    question: Which Danish retail chains are in the catalog?
  phrasing_ops: 1
  slug: shelfatlas-com-chains-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The MCP API from shelfatlas-com — 1 operation(s) for mcp.
  name: shelfatlas-com MCP API
  phrasing_intents:
  - id: mcpJsonRpc
    intent: Send JSON-RPC requests to the MCP server
    question: How do I call the MCP server with a JSON-RPC request?
  phrasing_ops: 1
  slug: shelfatlas-com-mcp-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Observations API from shelfatlas-com — 3 operation(s) for observations.
  name: shelfatlas-com Observations API
  phrasing_intents:
  - id: readShelfLabel
    intent: Read a product name, price and EAN from a shelf label photo
    question: How do I read the price and EAN off a shelf label from a photo?
  - id: createObservation
    intent: Report stock status or price seen on a shelf
    question: How do I report that a product is out of stock on a shelf?
  - id: recordSteeringEvent
    intent: Record a best-choice card render for a product
    question: How does a partner surface report which store a best-choice card picked?
  phrasing_ops: 3
  slug: shelfatlas-com-observations-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The ObservedPrices API from shelfatlas-com — 1 operation(s) for observedprices.
  name: shelfatlas-com Observed Prices API
  phrasing_intents:
  - id: listObservedPrices
    intent: List latest shelf prices observed per store
    question: What is the latest price a product is actually selling for in a store?
  phrasing_ops: 1
  slug: shelfatlas-com-observedprices-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Offers API from shelfatlas-com — 8 operation(s) for offers.
  name: shelfatlas-com Offers API
  phrasing_intents:
  - id: listProductOffers
    intent: List offers matched to a product
    question: Which offers are matched to a product in the curated catalog?
  - id: listOffers
    intent: List offers by product, brand or chain
    question: What offers exist for a particular brand or chain?
  - id: getOffer
    intent: Get an offer by id
    question: How do I look up one offer by its id?
  - id: searchOffers
    intent: Search offers by title
    question: How do I search offers by title and see the nearest store?
  - id: sampleOffers
    intent: Sample offers for items across chains
    question: What are the top offers for my items across my chains?
  - id: getOfferHistory
    intent: Get price history for an item key
    question: How has the price of an item changed over time across chains?
  - id: listPriceDrops
    intent: List this week's biggest price drops
    question: Which items dropped most in price this week?
  - id: getOfferTermHistory
    intent: Get weekly price history for a search term
    question: How has a search term's price trended over time across chains?
  phrasing_ops: 8
  slug: shelfatlas-com-offers-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Price history API from shelfatlas-com — 1 operation(s) for price history.
  name: shelfatlas-com Price history API
  phrasing_intents:
  - id: getPriceHistory
    intent: Get daily minimum price history for products
    question: What was the lowest price each day for a set of products?
  phrasing_ops: 1
  slug: shelfatlas-com-price-history-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Products API from shelfatlas-com — 3 operation(s) for products.
  name: shelfatlas-com Products API
  phrasing_intents:
  - id: listProducts
    intent: Search the curated product catalog
    question: Which products are in the curated Danish catalog?
  - id: getProduct
    intent: Look up a product by id or EAN
    question: How do I look up a product when I only have its EAN?
  - id: listProductOffers
    intent: List offers matched to a product
    question: Which offers are matched to a product in the catalog?
  phrasing_ops: 3
  slug: shelfatlas-com-products-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  conformant_ops: 1
  description: The SeoTerms API from shelfatlas-com — 1 operation(s) for seoterms.
  name: shelfatlas-com Seo Terms API
  phrasing_intents:
  - id: listSeoTerms
    intent: List SEO terms from active offers
    question: Which Danish SEO terms are driving the most campaign offers?
  phrasing_ops: 1
  slug: shelfatlas-com-seoterms-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from shelfatlas-com — 1 operation(s) for stats.
  name: shelfatlas-com Stats API
  phrasing_intents:
  - id: getStats
    intent: Get public catalog aggregates
    question: How many offers and chains does ShelfAtlas cover?
  phrasing_ops: 1
  slug: shelfatlas-com-stats-api
- baseURL: https://api.shelfatlas.com
  baseurl_source: declared
  description: The Stores API from shelfatlas-com — 5 operation(s) for stores.
  name: shelfatlas-com Stores API
  phrasing_intents:
  - id: listStores
    intent: List stores or find the nearest
    question: Which stores carry a product I'm looking at?
  - id: getStore
    intent: Get a store by id
    question: What are the details of one store?
  - id: getStoreStock
    intent: Get a store's shelf stock signals
    question: Is a product in stock at a store right now?
  - id: getStoreLocalPrices
    intent: Get a store's crowd-observed shelf prices
    question: What did people actually pay for a product at a store?
  - id: listNearbyLocalPrices
    intent: Get local shelf prices near a point
    question: What is the latest shelf price for a product near a location?
  phrasing_ops: 5
  slug: shelfatlas-com-stores-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/shelfatlas-com/capabilities/shelfatlas-com-capability-edges.yml
  title: shelfatlas-com Business Capability Map
  type: CapabilityMap
  url: capabilities/shelfatlas-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shelfatlas-com/agentic-access/shelfatlas-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shelfatlas-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/rules/shelfatlas-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shelfatlas-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/json-ld/shelfatlas-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shelfatlas-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/vocabulary/shelfatlas-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shelfatlas-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/data-model/shelfatlas-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shelfatlas-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/errors/shelfatlas-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shelfatlas-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shelfatlas-com/conformance/shelfatlas-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shelfatlas-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shelfatlas-com/llms/shelfatlas-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shelfatlas-com-llms.txt
- group: other
  href: https://artifacts.apis.io/shelfatlas-com/hosts/shelfatlas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shelfatlas-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shelfatlas-com/vendors/shelfatlas-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shelfatlas-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://shelfatlas.com/app/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shelfatlas.com/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://shelfatlas.com/status
- group: start
  title: ''
  type: SignUp
  url: https://shelfatlas.com/sign-up?redirect_url=/auth/redirect
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shelfatlas.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://shelfatlas.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shelfatlas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://shelfatlas.com/docs
- group: auth
  href: https://artifacts.apis.io/shelfatlas-com/authentication/shelfatlas-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shelfatlas-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shelfatlas-com/security/shelfatlas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shelfatlas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shelfatlas.com/
- group: commercial
  href: https://artifacts.apis.io/shelfatlas-com/terms/shelfatlas-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shelfatlas-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shelfatlas-com/privacy/shelfatlas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shelfatlas-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shelfatlas-com/eligibility/shelfatlas-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shelfatlas-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shelfatlas-com/data-license/shelfatlas-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shelfatlas-com-data-license.yml
created: '2026-10-31'
description: ShelfAtlas provides a Danish grocery catalog and price data API, aggregating offers from over 20 chains such as Netto, Rema 1000, Føtex, Bilka, and Lidl. The service offers REST endpoints and webhooks delivering real‑time shelf intelligence, enabling businesses to replace manual spreadsheet tracking with up‑to‑date product, pricing, and store information across Denmark.
image: https://shelfatlas.com/opengraph-image
json_schemas:
- name: Chain
  property_count: 6
  slug: shelfatlas-com-chain
- name: NearbyLocalPrices
  property_count: 2
  slug: shelfatlas-com-nearby-local-prices
- name: ObservationRequest
  property_count: 10
  slug: shelfatlas-com-observation-request
- name: ObservationResult
  property_count: 3
  slug: shelfatlas-com-observation-result
- name: ObservedPrice
  property_count: 7
  slug: shelfatlas-com-observed-price
- name: OfferHistorySummary
  property_count: 5
  slug: shelfatlas-com-offer-history-summary
- name: Offer
  property_count: 23
  slug: shelfatlas-com-offer
- name: PriceDrop
  property_count: 25
  slug: shelfatlas-com-price-drop
- name: PriceHistoryPoint
  property_count: 4
  slug: shelfatlas-com-price-history-point
- name: SeoTerm
  property_count: 7
  slug: shelfatlas-com-seo-term
- name: ShelfLabelReadRequest
  property_count: 3
  slug: shelfatlas-com-shelf-label-read-request
- name: ShelfLabelReadResult
  property_count: 4
  slug: shelfatlas-com-shelf-label-read-result
- name: Stats
  property_count: 9
  slug: shelfatlas-com-stats
- name: SteeringEventRequest
  property_count: 4
  slug: shelfatlas-com-steering-event-request
- name: SteeringEventResult
  property_count: 2
  slug: shelfatlas-com-steering-event-result
- name: TermHistorySummary
  property_count: 14
  slug: shelfatlas-com-term-history-summary
- name: TermHistoryWeek
  property_count: 12
  slug: shelfatlas-com-term-history-week
jsonld:
- class_count: 35
  name: Shelfatlas Com Context
  property_count: 185
  slug: shelfatlas-com-context
layout: provider
modified: '2026-10-31'
name: shelfatlas-com
nav: Providers
network: true
overview: 'shelfatlas-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Chains API, MCP API, Observations API, and 7 more. Tagged areas include Company, Grocery, Denmark, and Retail.


  The shelfatlas-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  shelfatlas-com''s developer surface includes signup flow, pricing, documentation, API reference, authentication, and 21 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: shelfatlas-com API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 3
  slug: shelfatlas-com-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.9
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 63.4
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shelfatlas-com/shelfatlas-com-2026-11-03T143122.png
security:
- kind: authentication
  name: shelfatlas-com Authentication
  slug: shelfatlas-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: shelfatlas-com Domain Security
  slug: shelfatlas-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shelfatlas-com
tags:
- Company
- Grocery
- Denmark
- Retail
website: https://shelfatlas.com/
---
