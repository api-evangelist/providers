---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Retrieve source-aware listing detail, galleries, price changes, and VIN history. A running openlane or ecarstrade auction has its bid read from the auction house at the moment you request the detail —
  name: TheCarApi Auctions & history API
  phrasing_intents:
  - id: get_api_auction_site_slug_auction_id
    intent: Get an auction listing's details
    question: What are the details of an auction listing from a specific site?
  - id: get_api_auction_site_slug_auction_id_price_history
    intent: Get a listing's price history
    question: How has a listing's price changed over time?
  - id: get_api_auction_images_site_slug_auction_id
    intent: Get an auction listing's image gallery
    question: Where are the photos for an auction listing?
  - id: get_api_vin_vin_history
    intent: Look up a VIN across auctions
    question: Has this car been through auction more than once?
  phrasing_ops: 4
  slug: thecarapi-auctions-history-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Build slug-addressable manufacturer and model-group navigation. All catalog list routes paginate with a default limit of 50 and are capped at offset 5000 — a deeper page is a 400 naming the limit. The
  name: TheCarApi Catalog API
  phrasing_intents:
  - id: get_api_catalog_manufacturers
    intent: List car manufacturers with inventory counts
    question: Which car manufacturers have the most vehicles in stock?
  - id: get_api_catalog_manufacturers_slug
    intent: Look up a car manufacturer by slug
    question: How do I resolve a manufacturer slug to its name and counts?
  - id: get_api_catalog_manufacturers_stats
    intent: Get aggregate manufacturer statistics
    question: What are the aggregate stats for car manufacturers in a country?
  - id: get_api_catalog_model_groups
    intent: List model groups for a manufacturer
    question: What model groups does a car manufacturer offer?
  - id: get_api_catalog_model_groups_slug
    intent: Look up a model group by slug
    question: How do I resolve a model group slug to its details?
  phrasing_ops: 5
  slug: thecarapi-catalog-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: 'A retail price surface of roughly 9.8M live listings gathered from 681 origin portals — national classifieds sites, dealer groups and manufacturer stock pages — across 39 European countries: mobile.de'
  name: TheCarApi European classifieds API
  phrasing_intents:
  - id: get_api_theparking_listings
    intent: Search retail classified car listings across Europe
    question: Which used cars are for sale on European classifieds portals?
  - id: get_api_theparking_facets
    intent: Get filter vocabulary for classifieds listings
    question: What brands, models and fuels are available in the classifieds feed?
  - id: get_api_theparking_models
    intent: List models for a car brand
    question: Which models does a particular car brand offer?
  phrasing_ops: 3
  slug: thecarapi-european-classifieds-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Discover live filter values and counts. Every facet endpoint accepts the search filters, so a facet describes whatever slice of inventory you are looking at rather than the whole of it — each dimensio
  name: TheCarApi Filter facets API
  phrasing_intents:
  - id: get_api_facets
    intent: Get all filter facets in one request
    question: Can I get every brand, year and fuel count in a single request?
  - id: get_api_brands
    intent: List car brands with counts
    question: Which car brands have inventory in my price range?
  - id: get_api_models
    intent: List models for one brand
    question: What models does a particular brand offer?
  - id: get_api_years
    intent: List registration years in inventory
    question: Which model years are available for a brand?
  - id: get_api_fuels
    intent: List fuel types in inventory
    question: Which fuel types are available for a model?
  - id: get_api_gearboxes
    intent: List gearbox types in inventory
    question: Which gearbox types are available for a model?
  - id: get_api_countries
    intent: List vehicle origin countries
    question: Which countries do the vehicles in my search come from?
  - id: get_api_sites
    intent: Count live inventory per auction site
    question: How many cars are live on each auction site?
  phrasing_ops: 9
  slug: thecarapi-filter-facets-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Check service dependencies and inspect the API index.
  name: TheCarApi Health & contract API
  phrasing_intents:
  - id: get_api_health_live
    intent: Check whether the process is up
    question: Is the process behind the API up right now?
  - id: get_api_health_ready
    intent: Check whether the data layer is reachable
    question: Is the service able to reach its database yet?
  - id: get_api_health
    intent: Check service, feed and schema health
    question: Is the service healthy or degraded right now?
  - id: get_api_contract
    intent: Read the schema catalog and live-price capability
    question: Which sources support live prices in this deployment?
  - id: get_
    intent: Open the human-readable API index
    question: What does the human-readable API index look like?
  phrasing_ops: 5
  slug: thecarapi-health-contract-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Estimate the landed cost of importing a vehicle. These are estimates, not a binding quote.
  name: TheCarApi Import calculator API
  phrasing_intents:
  - id: get_api_calculator_countries
    intent: List countries and VAT rates for import
    question: Which countries and VAT rates does the import calculator support?
  - id: post_api_calculator_calculate
    intent: Estimate duty, VAT and landed cost for a car
    question: How much will duty, VAT and fees add up to for a car imported from Korea to Bulgaria?
  phrasing_ops: 2
  slug: thecarapi-import-calculator-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: 'Precomputed price snapshots for a brand, model, and year window — one for the Bulgarian retail market, one for our own auction inventory. Scope: market. Neither is enabled on a new key by default; ask'
  name: TheCarApi Market intelligence API
  phrasing_intents:
  - id: get_api_cars_bg_market
    intent: See what buyers ask for in Bulgaria
    question: What are Bulgarian private buyers asking for a car like my model?
  - id: get_api_auction_market
    intent: See what a car sold for at auction
    question: What did a car like mine actually sell for at auction?
  phrasing_ops: 2
  slug: thecarapi-market-intelligence-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Build popular landing pages and resolve brand/model URL slugs.
  name: TheCarApi SEO helpers API
  phrasing_intents:
  - id: get_api_seo_popular_searches
    intent: List the most common live brand/model searches
    question: Which car brand and model combinations are people searching for most right now?
  - id: get_api_seo_brand_model_from_slug
    intent: Resolve brand and model slugs to display names
    question: What is the canonical display name for a brand and model slug pair?
  phrasing_ops: 2
  slug: thecarapi-seo-helpers-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Live auctions our pipeline judged to be priced below their market reference. Same deals as /api/search?sort=top_offers, but each card additionally carries the reference the verdict was made against.
  name: TheCarApi Top offers API
  phrasing_intents:
  - id: get_api_top_offers
    intent: List auctions priced below market
    question: Which used cars are selling below their market reference price?
  phrasing_ops: 1
  slug: thecarapi-top-offers-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Fetch a full source payload from cache or, when needed, from the upstream source.
  name: TheCarApi Vehicle details API
  phrasing_intents:
  - id: get_api_car_details
    intent: Get full vehicle details by source and ID
    question: How do I fetch the full vehicle details for a listing on a specific auction site?
  - id: post_api_car_details
    intent: Get vehicle details by source and ID in a POST body
    question: Can I send the source and listing identifier in a JSON body to fetch vehicle details?
  - id: get_api_listVehicles
    intent: List vehicles with a compatibility alias for search
    question: Is there a GET endpoint that returns a catalog-shaped vehicle feed for older integrations?
  - id: post_api_listVehicles
    intent: List vehicles with a compatibility alias for search
    question: Can I POST a vehicle feed request for older integrations that still use the compatibility alias?
  phrasing_ops: 4
  slug: thecarapi-vehicle-details-api
- baseURL: https://api.thecarapi.com
  baseurl_source: declared
  description: Search live auction inventory, then resolve lightweight full-text matches. Ended lots are hidden by default; is_active=false / include_ended=true shows them as well as live ones.
  name: TheCarApi Search and Discovery API
  phrasing_intents:
  - id: get_api_search
    intent: Search live vehicle auction inventory
    question: Which used cars are for sale at live auctions across Europe?
  - id: get_api_search_auction_ids
    intent: Resolve a text search to auction IDs only
    question: Can I get just the auction IDs that match a keyword, without full vehicle records?
  phrasing_ops: 2
  slug: thecarapi-search-and-discovery-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/thecarapi/capabilities/thecarapi-capability-edges.yml
  title: TheCarApi Business Capability Map
  type: CapabilityMap
  url: capabilities/thecarapi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://thecarapi.com/
- group: auth
  href: https://artifacts.apis.io/thecarapi/security/thecarapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecarapi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thecarapi/authentication/thecarapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thecarapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thecarapi/scopes/thecarapi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thecarapi-scopes.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/conventions/thecarapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thecarapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/errors/thecarapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/thecarapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/lifecycle/thecarapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thecarapi-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://thecarapi.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://thecarapi.com/changelog
- group: operate
  href: https://artifacts.apis.io/thecarapi/changelog/thecarapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thecarapi-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/thecarapi/plans/thecarapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thecarapi-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://thecarapi.com/pricing
- group: operate
  href: https://artifacts.apis.io/thecarapi/rate-limits/thecarapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thecarapi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/conformance/thecarapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thecarapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/vocabulary/thecarapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thecarapi-vocabulary.yml
- group: build
  title: ''
  type: Examples
  url: https://thecarapi.com/docs/code-examples
- group: build
  href: https://artifacts.apis.io/thecarapi/examples/thecarapi-examples.yml
  title: ''
  type: Examples
  url: examples/thecarapi-examples.yml
- group: design
  href: https://artifacts.apis.io/thecarapi/data-model/thecarapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thecarapi-data-model.yml
- group: other
  href: https://artifacts.apis.io/thecarapi/overlays/thecarapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/thecarapi-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/thecarapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  title: ''
  type: LLMsTxt
  url: https://thecarapi.com/llms.txt
- group: build
  title: ''
  type: Postman
  url: https://thecarapi.com/thecarapi.postman_collection.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thecarapi.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://thecarapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://thecarapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://thecarapi.com/docs/thecarapi-api-reference.md
- group: operate
  title: ''
  type: Support
  url: https://thecarapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://thecarapi.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thecarapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thecarapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/thecarapi/terms/thecarapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thecarapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thecarapi/privacy/thecarapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thecarapi-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/thecarapi/data-license/thecarapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thecarapi-data-license.yml
created: '2026-09-01'
description: A multi-source vehicle auction inventory REST/JSON API aggregating live and archived auction listings and European retail classifieds. Provides search, facets, catalog, auction detail & price history, VIN history, market intelligence, and import cost calculators. Fully specified via OpenAPI 3.1 with Postman collection and agent-native documentation (llms.txt).
finops:
- has_sources: true
  method: derived
  name: TheCarApi Finops
  primary_unit: subscription
  service_category: ''
  slug: thecarapi-finops
  template: false
image: https://thecarapi.com/og-image.png
layout: provider
modified: '2026-09-02'
name: TheCarApi
nav: Providers
network: true
overview: 'TheCarApi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auctions & history API, Catalog API, European classifieds API, and 8 more. Tagged areas include Automotive, Vehicle Data, Car Auctions, Used Cars, and Vehicle Inventory.


  The TheCarApi catalog on APIs.io includes 1 Spectral governance ruleset.


  TheCarApi''s developer surface includes authentication, changelog, pricing, code examples, documentation, getting-started guide, API reference, and 27 more developer resources.'
plans:
- name: TheCarApi Plans Pricing
  plan_count: 15
  slug: thecarapi-plans-pricing
- name: TheCarApi Price Estimates
  plan_count: 0
  slug: thecarapi-price-estimates
random_paper: 25
rate_limits:
- limit_count: 3
  name: TheCarApi Rate Limits
  slug: thecarapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: TheCarApi API Rules
  rule_count: 69
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 7
  slug: thecarapi-rules
scopes:
- name: TheCarApi Scopes
  scope_count: 10
  slug: thecarapi-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.74
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.8
    catalog_earned_first_party: 24.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - japan-korea
  previous_composite: 60.7
  provenance:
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/thecarapi/thecarapi-2026-09-02T163425.png
security:
- kind: authentication
  name: TheCarApi Authentication
  slug: thecarapi-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: TheCarApi Domain Security
  slug: thecarapi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: thecarapi-feed-sync
  slug: thecarapi-feed-sync
  url: https://artifacts.apis.io/thecarapi/skills/thecarapi-feed-sync.md
- name: thecarapi-import-costing
  slug: thecarapi-import-costing
  url: https://artifacts.apis.io/thecarapi/skills/thecarapi-import-costing.md
- name: thecarapi-vehicle-detail
  slug: thecarapi-vehicle-detail
  url: https://artifacts.apis.io/thecarapi/skills/thecarapi-vehicle-detail.md
- name: thecarapi-vehicle-search
  slug: thecarapi-vehicle-search
  url: https://artifacts.apis.io/thecarapi/skills/thecarapi-vehicle-search.md
slug: thecarapi
tags:
- Automotive
- Vehicle Data
- Car Auctions
- Used Cars
- Vehicle Inventory
- Classifieds
- Market Intelligence
- Pricing
- VIN
- Image CDN
- Europe
- South Korea
- Japan Auctions
website: https://thecarapi.com/
---
