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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: MarketCheck Agentic Access
  operation_count: 102
  slug: marketcheck-agentic-access
  summary_line: 102 operations · 6 acting
api_count: 2
apis:
- description: Decode 17-digit VINs to extract year, make, model, trim, installed equipment, and full vehicle specifications. Available in Basic and NeoVIN Enhanced tiers for comprehensive build-level data.
  name: MarketCheck VIN Decoder API
  slug: marketcheck-vin-decoder-api-2
- description: Access complete price history, odometer readings, and full listing details for vehicles up to six years back by VIN, enabling market analysis and vehicle valuation insights.
  name: MarketCheck Vehicle History API
  slug: marketcheck-vehicle-history-api
- description: 'Predict market prices and retrieve MSRP for used vehicles. Three tiers available: Base (predicted price + MSRP), Premium (adds comparable vehicles), and Premium Plus (adds full NeoVIN decode).'
  name: MarketCheck Price API
  slug: marketcheck-price-api
- description: Search individual dealerships or locate multiple dealerships in a geographic area by radius. Access dealer profiles, inventory counts, and dealership group information.
  name: MarketCheck Dealer API
  slug: marketcheck-dealer-api-2
- description: Obtain Market Days Supply (MDS) values, sales statistics, and popular vehicle data to understand supply and demand dynamics across the automotive market.
  name: MarketCheck Market Insights API
  slug: marketcheck-market-insights-api
- description: Search incentive programs from 30+ car manufacturers by make, zip code, and other criteria to surface OEM financing, rebate, and lease offers.
  name: MarketCheck OEM Incentives API
  slug: marketcheck-oem-incentives-api
- description: Search recreational vehicle (RV) inventory and dealer listings across the US and Canada. Supports filtering by price, options, photos, and equipment details.
  name: MarketCheck RV API
  slug: marketcheck-rv-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Dealer search and information
  name: MarketCheck Dealer API
  slug: marketcheck-dealer-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Search facets for filtering
  name: MarketCheck Facets API
  slug: marketcheck-facets-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Plot data for visualizations
  name: MarketCheck Graphs API
  slug: marketcheck-graphs-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Vehicle listing history
  name: MarketCheck History API
  slug: marketcheck-history-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Dealer inventory operations
  name: MarketCheck Inventory API
  slug: marketcheck-inventory-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Search and retrieve active car listings
  name: MarketCheck Listings API
  slug: marketcheck-listings-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: Market analytics, trends, and pricing insights
  name: MarketCheck Market API
  slug: marketcheck-market-api
- baseURL: https://mc-api.marketcheck.com
  baseurl_source: declared
  description: VIN decoding and vehicle specifications
  name: MarketCheck VIN Decoder API
  slug: marketcheck-vin-decoder-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Dealership Syndication API from MarketCheck — 2 operation(s) for cars / dealership syndication.
  name: MarketCheck Cars / Dealership Syndication API
  slug: marketcheck-cars-dealership-syndication-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Dealerships API from MarketCheck — 3 operation(s) for cars / dealerships.
  name: MarketCheck Cars / Dealerships API
  slug: marketcheck-cars-dealerships-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Incentives API from MarketCheck — 2 operation(s) for cars / incentives.
  name: MarketCheck Cars / Incentives API
  slug: marketcheck-cars-incentives-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Inventory API from MarketCheck — 5 operation(s) for cars / inventory.
  name: MarketCheck Cars / Inventory API
  slug: marketcheck-cars-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Market Insights API from MarketCheck — 14 operation(s) for cars / market insights.
  name: MarketCheck Cars / Market Insights API
  slug: marketcheck-cars-market-insights-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Third Party API from MarketCheck — 5 operation(s) for cars / third party.
  name: MarketCheck Cars / Third Party API
  slug: marketcheck-cars-third-party-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Vehicle History API from MarketCheck — 1 operation(s) for cars / vehicle history.
  name: MarketCheck Cars / Vehicle History API
  slug: marketcheck-cars-vehicle-history-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Vehicle Listing API from MarketCheck — 3 operation(s) for cars / vehicle listing.
  name: MarketCheck Cars / Vehicle Listing API
  slug: marketcheck-cars-vehicle-listing-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Cars / Vehicle Specs API from MarketCheck — 8 operation(s) for cars / vehicle specs.
  name: MarketCheck Cars / Vehicle Specs API
  slug: marketcheck-cars-vehicle-specs-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Heavy Equipments / Dealerships API from MarketCheck — 2 operation(s) for heavy equipments / dealerships.
  name: MarketCheck Heavy Equipments / Dealerships API
  slug: marketcheck-heavy-equipments-dealerships-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Heavy Equipments / Inventory API from MarketCheck — 2 operation(s) for heavy equipments / inventory.
  name: MarketCheck Heavy Equipments / Inventory API
  slug: marketcheck-heavy-equipments-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Heavy Equipments / Vehicle Listing API from MarketCheck — 1 operation(s) for heavy equipments / vehicle listing.
  name: MarketCheck Heavy Equipments / Vehicle Listing API
  slug: marketcheck-heavy-equipments-vehicle-listing-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Motorcycles / Dealerships API from MarketCheck — 2 operation(s) for motorcycles / dealerships.
  name: MarketCheck Motorcycles / Dealerships API
  slug: marketcheck-motorcycles-dealerships-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Motorcycles / Inventory API from MarketCheck — 2 operation(s) for motorcycles / inventory.
  name: MarketCheck Motorcycles / Inventory API
  slug: marketcheck-motorcycles-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Motorcycles / Vehicle Listing API from MarketCheck — 1 operation(s) for motorcycles / vehicle listing.
  name: MarketCheck Motorcycles / Vehicle Listing API
  slug: marketcheck-motorcycles-vehicle-listing-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Recreational Vehicles / Dealerships API from MarketCheck — 2 operation(s) for recreational vehicles / dealerships.
  name: MarketCheck Recreational Vehicles / Dealerships API
  slug: marketcheck-recreational-vehicles-dealerships-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Recreational Vehicles / Inventory API from MarketCheck — 2 operation(s) for recreational vehicles / inventory.
  name: MarketCheck Recreational Vehicles / Inventory API
  slug: marketcheck-recreational-vehicles-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The Recreational Vehicles / Vehicle Listing API from MarketCheck — 1 operation(s) for recreational vehicles / vehicle listing.
  name: MarketCheck Recreational Vehicles / Vehicle Listing API
  slug: marketcheck-recreational-vehicles-vehicle-listing-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Cars / Dealerships API from MarketCheck — 3 operation(s) for uk cars / dealerships.
  name: MarketCheck UK Cars / Dealerships API
  slug: marketcheck-uk-cars-dealerships-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Cars / Inventory API from MarketCheck — 3 operation(s) for uk cars / inventory.
  name: MarketCheck UK Cars / Inventory API
  slug: marketcheck-uk-cars-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Cars / Market Insights API from MarketCheck — 2 operation(s) for uk cars / market insights.
  name: MarketCheck UK Cars / Market Insights API
  slug: marketcheck-uk-cars-market-insights-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Cars / Vehicle History API from MarketCheck — 1 operation(s) for uk cars / vehicle history.
  name: MarketCheck UK Cars / Vehicle History API
  slug: marketcheck-uk-cars-vehicle-history-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Cars / Vehicle Listing API from MarketCheck — 2 operation(s) for uk cars / vehicle listing.
  name: MarketCheck UK Cars / Vehicle Listing API
  slug: marketcheck-uk-cars-vehicle-listing-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Recreational Vehicles / Inventory API from MarketCheck — 1 operation(s) for uk recreational vehicles / inventory.
  name: MarketCheck UK Recreational Vehicles / Inventory API
  slug: marketcheck-uk-recreational-vehicles-inventory-api
- baseURL: https://api.marketcheck.com/v2
  baseurl_source: declared
  description: The UK Recreational Vehicles / Vehicle Listing API from MarketCheck — 1 operation(s) for uk recreational vehicles / vehicle listing.
  name: MarketCheck UK Recreational Vehicles / Vehicle Listing API
  slug: marketcheck-uk-recreational-vehicles-vehicle-listing-api
artifact_total: 89
asyncapis:
- description: ''
  name: Marketcheck Webhooks
  slug: marketcheck-webhooks
collections:
- collection_type: open
  name: MarketCheck Cars Dealer API
  slug: open-marketcheck-dealer-api
- collection_type: open
  name: MarketCheck Cars Dealer Facets API
  slug: open-marketcheck-facets-api
- collection_type: open
  name: MarketCheck Cars Dealer Graphs API
  slug: open-marketcheck-graphs-api
- collection_type: open
  name: MarketCheck Cars Dealer History API
  slug: open-marketcheck-history-api
- collection_type: open
  name: MarketCheck Cars Dealer Inventory API
  slug: open-marketcheck-inventory-api
- collection_type: open
  name: MarketCheck Cars Dealer Listings API
  slug: open-marketcheck-listings-api
- collection_type: open
  name: MarketCheck Cars Dealer Market API
  slug: open-marketcheck-market-api
- collection_type: open
  name: MarketCheck Cars Dealer VIN Decoder API
  slug: open-marketcheck-vin-decoder-api
common:
- group: agent
  href: https://artifacts.apis.io/marketcheck/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/rules/marketcheck-rules.yml
  title: ''
  type: Spectral
  url: rules/marketcheck-rules.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/rules/marketcheck-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/marketcheck-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/json-ld/marketcheck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketcheck-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketcheck/vocabulary/marketcheck-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketcheck-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/asyncapi/marketcheck-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/marketcheck-webhooks.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/data-model/marketcheck-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketcheck-data-model.yml
- group: operate
  href: https://artifacts.apis.io/marketcheck/changelog/marketcheck-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/marketcheck-changelog.yml
- group: auth
  href: https://artifacts.apis.io/marketcheck/authentication/marketcheck-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketcheck-authentication.yml
- group: operate
  href: https://artifacts.apis.io/marketcheck/lifecycle/marketcheck-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/marketcheck-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/lifecycle/marketcheck-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketcheck-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/errors/marketcheck-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketcheck-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketcheck/conformance/marketcheck-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketcheck-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marketcheck/llms/marketcheck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketcheck-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketcheck/well-known/marketcheck-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketcheck-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketcheck/hosts/marketcheck-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketcheck-hosts.yml
- group: build
  href: https://artifacts.apis.io/marketcheck/integrations/marketcheck-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/marketcheck-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marketcheck/vendors/marketcheck-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketcheck-vendors.yml
- group: build
  href: https://artifacts.apis.io/marketcheck/packages/marketcheck-packages.yml
  title: ''
  type: SDKs
  url: packages/marketcheck-packages.yml
- group: build
  href: https://artifacts.apis.io/marketcheck/packages/marketcheck-packages.yml
  title: ''
  type: Packages
  url: packages/marketcheck-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.marketcheck.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.marketcheck.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marketcheck.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developers.marketcheck.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.marketcheck.com/resources/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.marketcheck.com/releases/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.marketcheck.com/docs/get-started/api/mcp/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.marketcheck.com
- group: company
  title: ''
  type: Blog
  url: https://www.marketcheck.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.marketcheck.com/feed/
- group: other
  href: https://artifacts.apis.io/marketcheck/capabilities/marketcheck-capability-edges.yml
  title: MarketCheck Business Capability Map
  type: CapabilityMap
  url: capabilities/marketcheck-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/marketcheck/agentic-access/marketcheck-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketcheck-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marketcheck/security/marketcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketcheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.marketcheck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.marketcheck.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/MarketcheckCarsInc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marketcheckdata
- group: company
  title: ''
  type: Blog
  url: https://www.marketcheck.com/category/automotive-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marketcheck.com/apis/pricing/
- group: other
  title: ''
  type: X
  url: https://x.com/MarketCheckCars
- group: commercial
  href: https://artifacts.apis.io/marketcheck/plans/marketcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketcheck-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marketcheck/rate-limits/marketcheck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketcheck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketcheck/finops/marketcheck-finops.yml
  title: ''
  type: FinOps
  url: finops/marketcheck-finops.yml
created: '2026-06-13'
description: MarketCheck is an automotive market data platform providing REST APIs for accessing new and used vehicle listings, VIN decoding, market valuations, dealer inventory, and vehicle history data. The platform aggregates billions of data points from over 44,000 US and 3,500 Canadian dealerships, offering daily-updated inventory search, price prediction, market days supply, OEM incentives, auction listings, and third-party integrations for recalls, title checks, and plate-to-VIN lookups.
examples:
- key_count: 3
  name: Search Response Example
  slug: search-response-example
- key_count: 16
  name: Vin Decode Response Example
  slug: vin-decode-response-example
finops:
- has_sources: false
  method: generated
  name: MarketCheck Finops
  primary_unit: ''
  service_category: ''
  slug: marketcheck-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketcheck.png
json_schemas:
- name: Averages
  property_count: 4
  slug: marketcheck-averages
- name: BaseListing
  property_count: 22
  slug: marketcheck-base-listing
- name: Build
  property_count: 16
  slug: marketcheck-build
- name: ComparisonPoint
  property_count: 5
  slug: marketcheck-comparison-point
- name: DealerLandingPage
  property_count: 2
  slug: marketcheck-dealer-landing-page
- name: DealerRating
  property_count: 3
  slug: marketcheck-dealer-rating
- name: DealerReview
  property_count: 2
  slug: marketcheck-dealer-review
- name: Dealer
  property_count: 11
  slug: marketcheck-dealer
- name: DealersResponse
  property_count: 2
  slug: marketcheck-dealers-response
- name: DepreciationPoint
  property_count: 3
  slug: marketcheck-depreciation-point
- name: Economy
  property_count: 5
  slug: marketcheck-economy
- name: FacetItem
  property_count: 2
  slug: marketcheck-facet-item
- name: FuelEfficiency
  property_count: 5
  slug: marketcheck-fuel-efficiency
- name: HistoricalListing
  property_count: 10
  slug: marketcheck-historical-listing
- name: ListingExtraAttributes
  property_count: 4
  slug: marketcheck-listing-extra-attributes
- name: ListingMedia
  property_count: 3
  slug: marketcheck-listing-media
- name: Listing
  property_count: 25
  slug: marketcheck-listing
- name: ListingVDP
  property_count: 2
  slug: marketcheck-listing-vdp
- name: MarketCheck Listing
  property_count: 25
  slug: marketcheck-listing
- name: Mds
  property_count: 4
  slug: marketcheck-mds
- name: PlotPoint
  property_count: 6
  slug: marketcheck-plot-point
- name: PopularityItem
  property_count: 6
  slug: marketcheck-popularity-item
- name: SafetyRating
  property_count: 5
  slug: marketcheck-safety-rating
- name: SearchResponse
  property_count: 4
  slug: marketcheck-search-response
- name: MarketCheck Search Response
  property_count: 4
  slug: marketcheck-search-response
- name: TrendPoint
  property_count: 5
  slug: marketcheck-trend-point
- name: VinReport
  property_count: 8
  slug: marketcheck-vin-report
jsonld:
- class_count: 9
  name: Marketcheck Context
  property_count: 68
  slug: marketcheck-context
layout: provider
modified: '2026-10-06'
name: MarketCheck
nav: Providers
network: true
overview: 'MarketCheck publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Dealer API, Facets API, Graphs API, and 37 more. Tagged areas include Automotive, Vehicle Data, VIN Decoding, Car Inventory, and Market Data.


  The MarketCheck catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  MarketCheck''s developer surface includes changelog, authentication, support, getting-started guide, API reference, engineering blog, documentation, and 36 more developer resources.'
plans:
- name: MarketCheck Plans Pricing
  plan_count: 4
  slug: marketcheck-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: MarketCheck Rate Limits
  slug: marketcheck-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MarketCheck — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: marketcheck-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: MarketCheck API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: marketcheck-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.52
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 70.2
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marketcheck/marketcheck-2026-06-20T184954.png
security:
- kind: authentication
  name: MarketCheck Authentication
  slug: marketcheck-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MarketCheck Domain Security
  slug: marketcheck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: marketcheck-batch-marketmatch-rank-download
  slug: marketcheck-batch-marketmatch-rank-download
  url: https://artifacts.apis.io/marketcheck/skills/marketcheck-batch-marketmatch-rank-download.md
- name: marketcheck-decode-vin-specs
  slug: marketcheck-decode-vin-specs
  url: https://artifacts.apis.io/marketcheck/skills/marketcheck-decode-vin-specs.md
slug: marketcheck
tags:
- Automotive
- Vehicle Data
- VIN Decoding
- Car Inventory
- Market Data
- Dealer Inventory
- Vehicle Valuation
- Vehicle History
- Price Analytics
- Automotive Intelligence
website: https://www.marketcheck.com/
---
