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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Met Office Agentic Access
  operation_count: 28
  slug: met-office-agentic-access
  summary_line: 28 operations
api_count: 12
apis:
- baseURL: https://data.hub.api.metoffice.gov.uk/mo-blended-prob-forecast-feature-svc/2.0.0
  baseurl_source: contract
  description: Essential characteristics of the information available from the API.
  name: Met Office Capabilities API
  phrasing_intents:
  - id: getRoot
    intent: Get the Feature API landing page
    question: Where are the Feature API definition and conformance statements?
  - id: getConformance
    intent: List standards the Feature API conforms to
    question: Which standards does the Feature Service conform to?
  phrasing_ops: 2
  slug: met-office-capabilities-api
- baseURL: https://data.hub.api.metoffice.gov.uk/mo-blended-prob-forecast-feature-svc/2.0.0
  baseurl_source: contract
  description: Description of the information available from the collections.
  name: Met Office Collection Metadata API
  phrasing_intents:
  - id: getCollections
    intent: List available collections
    question: Which collections are available from the Feature Service API?
  - id: getCollectionsByCollectionName
    intent: Get a collection's query types
    question: What query types does a particular collection support?
  phrasing_ops: 2
  slug: met-office-collection-metadata-api
- baseURL: https://data.hub.api.metoffice.gov.uk/mo-blended-prob-forecast-feature-svc/2.0.0
  baseurl_source: contract
  description: Available instance data queries.
  name: Met Office Instance Data API
  phrasing_intents:
  - id: getCollectionsByCollectionNameInstancesByInstanceIdLocations
    intent: Get all locations for a forecast instance
    question: Which weather locations does a forecast instance cover?
  - id: getCollectionsByCollectionNameInstancesByInstanceIdLocationsByLocationId
    intent: Get forecast data for one location
    question: What are the forecast values at a specific location for a given datetime?
  - id: getCollectionsByCollectionNameInstancesByInstanceIdPosition
    intent: Find the nearest forecast location to a point
    question: Which forecast location is nearest to a given coordinate?
  phrasing_ops: 3
  slug: met-office-instance-data-api
- baseURL: https://data.hub.api.metoffice.gov.uk/mo-blended-prob-forecast-feature-svc/2.0.0
  baseurl_source: contract
  description: Description of the information available from instances.
  name: Met Office Instance Metadata API
  phrasing_intents:
  - id: getCollectionsByCollectionNameInstances
    intent: List instances in a collection
    question: Which instances are available for a feature collection?
  - id: getCollectionsByCollectionNameInstancesByInstanceId
    intent: Get an instance's supported query types
    question: What query types does a feature service instance support?
  phrasing_ops: 2
  slug: met-office-instance-metadata-api
- baseURL: https://data.hub.api.metoffice.gov.uk/observation-land/1
  baseurl_source: contract
  description: The Met Office Land Observations Public API API from Met Office — 1 operation(s) for met office land observations public api.
  name: Met Office Met Office Land Observations Public API
  phrasing_intents:
  - id: getByGeohash
    intent: Get weather observations for a geohash
    question: What weather observations are recorded for a given geohash?
  phrasing_ops: 1
  slug: met-office-met-office-land-observations-public-api-api
- baseURL: https://data.hub.api.metoffice.gov.uk/observation-land/1
  baseurl_source: contract
  description: The Nearest API from Met Office — 1 operation(s) for nearest.
  name: Met Office Nearest API
  phrasing_intents:
  - id: getNearest
    intent: Find the nearest weather observation site
    question: Which weather station is closest to a given latitude and longitude?
  phrasing_ops: 1
  slug: met-office-nearest-api
- baseURL: https://data.hub.api.metoffice.gov.uk/nswws/v1.1
  baseurl_source: contract
  description: The Objects API from Met Office — 3 operation(s) for objects.
  name: Met Office Objects API
  phrasing_intents:
  - id: objectsFeed
    intent: Read the issued warnings feed
    question: Where can I get the latest issued warnings as an Atom feed?
  - id: objectsIssued
    intent: Get the latest issued warnings
    question: What does the latest issued warnings collection contain?
  - id: objectsUpdated
    intent: Get a warning's GeoJSON update
    question: How do I get the GeoJSON update for a warning event?
  phrasing_ops: 3
  slug: met-office-objects-api
- baseURL: https://data.hub.api.metoffice.gov.uk/atmospheric-models/1.0.0
  baseurl_source: contract
  description: The Orders API from Met Office — 4 operation(s) for orders.
  name: Met Office Orders API
  phrasing_intents:
  - id: getOrders
    intent: List my atmospheric weather data orders
    question: Which atmospheric weather data orders have I configured for my organisation?
  - id: getOrderLatest
    intent: List latest data files for an order
    question: What data files are available for my atmospheric weather order?
  - id: getOrderLatestFileDetails
    intent: Get metadata for a latest data file
    question: What does a specific data file in my order contain?
  - id: getOrderLatestFileData
    intent: Download the binary data of a latest file
    question: How do I download the actual data of a file in my order?
  phrasing_ops: 4
  slug: met-office-orders-api
- baseURL: https://data.hub.api.metoffice.gov.uk/sitespecific/v0
  baseurl_source: declared
  description: The Point API from Met Office — 3 operation(s) for point.
  name: Met Office Point API
  phrasing_intents:
  - id: getForecastForPointUsingGET_1
    intent: Get hourly forecast for a point
    question: What hourly weather forecast is available for a given latitude and longitude?
  - id: getPointThreeHourly
    intent: Get a location's 3-hourly forecast
    question: Can I get a 3-hourly forecast for my city's weather?
  - id: getPointDaily
    intent: Get daily forecast for a point
    question: What daily forecast is available for a point?
  phrasing_ops: 3
  slug: met-office-point-api
- baseURL: https://data.hub.api.metoffice.gov.uk/atmospheric-models/1.0.0
  baseurl_source: contract
  description: The Runs API from Met Office — 2 operation(s) for runs.
  name: Met Office Runs API
  phrasing_intents:
  - id: getAllRuns
    intent: List all model runs
    question: Which runs are available across all models?
  - id: getModelRuns
    intent: List runs for one model
    question: What runs exist for a single model?
  phrasing_ops: 2
  slug: met-office-runs-api
artifact_total: 32
common:
- group: other
  href: https://artifacts.apis.io/met-office/capabilities/met-office-capability-edges.yml
  title: Met Office Business Capability Map
  type: CapabilityMap
  url: capabilities/met-office-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://www.metoffice.gov.uk/about-us/legal/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/met-office/agentic-access/met-office-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/met-office-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/met-office/rate-limits/met-office-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/met-office-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/met-office/plans/met-office-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/met-office-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/met-office/rules/met-office-rules.yml
  title: ''
  type: Spectral
  url: rules/met-office-rules.yml
- group: design
  href: https://artifacts.apis.io/met-office/json-ld/met-office-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/met-office-context.jsonld
- group: design
  href: https://artifacts.apis.io/met-office/vocabulary/met-office-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/met-office-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/met-office/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/met-office/data-model/met-office-data-model.yml
  title: ''
  type: DataModel
  url: data-model/met-office-data-model.yml
- group: design
  href: https://artifacts.apis.io/met-office/conventions/met-office-conventions.yml
  title: ''
  type: Conventions
  url: conventions/met-office-conventions.yml
- group: design
  href: https://artifacts.apis.io/met-office/lifecycle/met-office-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/met-office-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/met-office/errors/met-office-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/met-office-problem-types.yml
- group: design
  href: https://artifacts.apis.io/met-office/conformance/met-office-conformance.yml
  title: ''
  type: Conformance
  url: conformance/met-office-conformance.yml
- group: other
  href: https://artifacts.apis.io/met-office/overlays/met-office-atmospheric-models-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/met-office-atmospheric-models-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/met-office/well-known/met-office-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/met-office-security.txt
- group: auth
  href: https://artifacts.apis.io/met-office/well-known/met-office-metoffice-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/met-office-metoffice-security.txt
- group: auth
  href: https://artifacts.apis.io/met-office/well-known/met-office-college-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/met-office-college-security.txt
- group: agent
  href: https://artifacts.apis.io/met-office/well-known/met-office-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/met-office-well-known.yml
- group: other
  href: https://artifacts.apis.io/met-office/hosts/met-office-hosts.yml
  title: ''
  type: Hosts
  url: hosts/met-office-hosts.yml
- group: other
  href: https://artifacts.apis.io/met-office/vendors/met-office-vendors.yml
  title: ''
  type: Vendors
  url: vendors/met-office-vendors.yml
- group: build
  href: https://artifacts.apis.io/met-office/packages/met-office-packages.yml
  title: ''
  type: SDKs
  url: packages/met-office-packages.yml
- group: build
  href: https://artifacts.apis.io/met-office/packages/met-office-packages.yml
  title: ''
  type: Packages
  url: packages/met-office-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.metoffice.gov.uk/policies/registered-content
- group: auth
  href: https://artifacts.apis.io/met-office/authentication/met-office-authentication.yml
  title: ''
  type: Authentication
  url: authentication/met-office-authentication.yml
- group: auth
  href: https://artifacts.apis.io/met-office/security/met-office-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/met-office-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/met-office/security/met-office-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/met-office-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metoffice.gov.uk
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datahub.metoffice.gov.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://datahub.metoffice.gov.uk/docs/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://datahub.metoffice.gov.uk/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://datahub.metoffice.gov.uk/docs/f/category/site-specific/type/site-specific/api-documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://datahub.metoffice.gov.uk/pricing/site-specific
- group: commercial
  title: ''
  type: PricingPolicy
  url: https://www.metoffice.gov.uk/policies/pricing-policy
- group: operate
  title: ''
  type: Support
  url: https://datahub.metoffice.gov.uk/support/faqs
- group: operate
  title: ''
  type: Contact
  url: https://www.metoffice.gov.uk/about-us/contact
- group: company
  title: ''
  type: Blog
  url: https://www.metoffice.gov.uk/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.metoffice.gov.uk/research/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetOffice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metoffice.gov.uk/policies/tandc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metoffice.gov.uk/api/assets/file/met-office-weatherdatahub-terms-and-conditionspdf?prefix=assets
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metoffice.gov.uk/policies/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://www.metoffice.gov.uk/policies/legal
- group: docs
  title: ''
  type: Documentation
  url: https://www.metoffice.gov.uk/services/data/datapoint
- group: docs
  title: ''
  type: Documentation
  url: https://weather.metoffice.gov.uk/guides/rss
- group: commercial
  href: https://artifacts.apis.io/met-office/terms/met-office-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/met-office-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/met-office/privacy/met-office-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/met-office-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/met-office/eligibility/met-office-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/met-office-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/met-office/ai-preferences/met-office-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/met-office-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/met-office/data-license/met-office-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/met-office-data-license.yml
created: '2026-10-18'
description: The Met Office is the United Kingdom's national weather and climate service, providing weather forecasts for the UK and "world leading weather services for the public" (metoffice.gov.uk). For developers it publishes Weather DataHub (datahub.metoffice.gov.uk), a subscription data service with API documentation for site-specific forecasts, atmospheric model data, map images, land observations and National Severe Weather Warning Service warnings, along with the older DataPoint service, RSS feeds and open-source code on GitHub.
finops:
- has_sources: true
  method: derived
  name: Met Office Finops
  primary_unit: subscription
  service_category: ''
  slug: met-office-finops
  template: false
image: https://www.metoffice.gov.uk/api/images/file/LoughriggFellLakeDistrictjpg-1280x503.jpg
json_schemas:
- name: ApiOrderDetails
  property_count: 1
  slug: met-office-api-order-details
- name: ApiOrderFileDetails
  property_count: 1
  slug: met-office-api-order-file-details
- name: ApiOrderList
  property_count: 1
  slug: met-office-api-order-list
- name: ApiRunListForModel
  property_count: 2
  slug: met-office-api-run-list-for-model
- name: ApiRunList
  property_count: 1
  slug: met-office-api-run-list
- name: collection
  property_count: 4
  slug: met-office-collection
- name: MODEL3b85ce
  property_count: 2
  slug: met-office-model3b85ce
- name: MODEL5c21c2
  property_count: 3
  slug: met-office-model5c21c2
- name: MODEL682434
  property_count: 1
  slug: met-office-model682434
- name: SpotForecastFeatureCollection
  property_count: 3
  slug: met-office-spot-forecast-feature-collection
jsonld:
- class_count: 41
  name: Met Office Context
  property_count: 78
  slug: met-office-context
layout: provider
modified: '2026-10-18'
name: Met Office
nav: Providers
network: true
overview: 'Met Office publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Capabilities API, Collection Metadata API, Instance Data API, and 7 more. Tagged areas include Company, Weather, Climate, Forecast, and Meteorology.


  The Met Office catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Met Office''s developer surface includes signup flow, authentication, documentation, getting-started guide, API reference, pricing, support, and 43 more developer resources.'
plans:
- name: Met Office Plans Pricing
  plan_count: 11
  slug: met-office-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Met Office Rate Limits
  slug: met-office-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Met Office API Rules
  rule_count: 13
  severity_counts:
    error: 7
    hint: 0
    info: 3
    warn: 3
  slug: met-office-rules
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    base: 61.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.48
  coverage:
    artifact_dirs: 44
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 59.9
    discoverability: 83.9
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 30.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/met-office/met-office-2026-11-03T135516.png
security:
- kind: authentication
  name: Met Office Authentication
  slug: met-office-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Met Office Domain Security
  slug: met-office-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Met Office Vulnerability Disclosure
  slug: met-office-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: model-data-download
  slug: met-office-model-data-download
  url: https://artifacts.apis.io/met-office/skills/met-office-model-data-download.md
- name: severe-weather-warnings
  slug: met-office-severe-weather-warnings
  url: https://artifacts.apis.io/met-office/skills/met-office-severe-weather-warnings.md
- name: site-specific-forecast
  slug: met-office-site-specific-forecast
  url: https://artifacts.apis.io/met-office/skills/met-office-site-specific-forecast.md
slug: met-office
tags:
- Company
- Weather
- Climate
- Forecast
- Meteorology
- Government
- Open Data
- United Kingdom
website: https://metoffice.gov.uk
---
