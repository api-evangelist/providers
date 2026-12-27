---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Freightos Agentic Access
  operation_count: 12
  slug: freightos-agentic-access
  summary_line: 12 operations
api_count: 3
apis:
- description: Public marketplace quote endpoint returning freight price ranges (min/max), transit-time ranges, and shipping mode (air, LCL, FCL, trucking) for a given origin, destination, weight, and load type. Sup
  name: Freightos Shipping Calculator API
  slug: freightos-shipping-calculator-api
- description: Developer-portal JSON API that returns instant freight estimates for air, ocean, and trucking across core global import/export lanes, drawn from Freightos Marketplace live rates and a large historical
  name: Freightos Freight Rate Estimator API
  slug: freightos-freight-rate-estimator-api
- description: HS-code classification API that takes a free-text commodity description and returns a ranked list of matching Harmonized System (HS) codes with match probabilities and descriptions, supporting duty es
  name: Freightos Duties API
  slug: freightos-duties-api
- description: Emissions API returning EU-standard CO2 estimates across air, ocean, and trucking modes for a shipment leg or route, for carbon reporting and greener routing decisions. Documented on the developer por
  name: Freightos CO2 Calculation API
  slug: freightos-co2-calculation-api
- description: Partner-gated booking surface behind WebCargo by Freightos, giving freight forwarders and carriers live, bookable air/ocean capacity and real-time eBooking across 55+ carriers (Lufthansa, Air France K
  name: WebCargo Booking API
  slug: freightos-webcargo-booking-api
- description: Partner-gated shipment lifecycle surface for managing shipments across providers - documentation management, messaging, milestone tracking, and shipment status updates - typically integrated into a fo
  name: Freightos Shipment Management and Tracking API
  slug: freightos-shipment-tracking-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The FAX-Airline-Specific API from Freightos, for fax-airline-specific.
  name: Freightos FAX Airline Specific API
  slug: freightos-fax-airline-specific-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The FAX-Airlines-Specific API from Freightos, for fax-airlines-specific.
  name: Freightos FAX Airlines Specific API
  slug: freightos-fax-airlines-specific-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The Fax API from Freightos, for fax.
  name: Freightos Fax API
  slug: freightos-fax-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The FAX-APIs API from Freightos, for fax-apis.
  name: Freightos FAX APIs API
  slug: freightos-fax-apis-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The FBX-APIs API from Freightos, for fbx-apis.
  name: Freightos FBX APIs API
  slug: freightos-fbx-apis-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The Market_Updates API from Freightos, for market_updates.
  name: Freightos Market Updates API
  slug: freightos-market-updates-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: The MY_ROUTES API from Freightos, for my_routes.
  name: Freightos MY ROUTES API
  slug: freightos-my-routes-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: Weekly price forecasts for shipping routes
  name: Freightos Price Forecast API
  slug: freightos-price-forecast-api
- baseURL: https://api.freightos.com/fd_external_apis
  baseurl_source: declared
  description: Price statistics for shipping routes
  name: Freightos Price Stats API
  slug: freightos-price-stats-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/freightos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.freightos.com/get-started
- group: agent
  href: https://artifacts.apis.io/freightos/agentic-access/freightos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freightos-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freightos/rules/freightos-rules.yml
  title: ''
  type: Spectral
  url: rules/freightos-rules.yml
- group: design
  href: https://artifacts.apis.io/freightos/json-ld/freightos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freightos-context.jsonld
- group: design
  href: https://artifacts.apis.io/freightos/vocabulary/freightos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freightos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freightos/data-model/freightos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freightos-data-model.yml
- group: design
  href: https://artifacts.apis.io/freightos/errors/freightos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freightos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freightos/conformance/freightos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freightos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freightos/llms/freightos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightos-llms.txt
- group: agent
  href: https://artifacts.apis.io/freightos/well-known/freightos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freightos-well-known.yml
- group: other
  href: https://artifacts.apis.io/freightos/hosts/freightos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightos-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightos/vendors/freightos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightos-vendors.yml
- group: build
  href: https://artifacts.apis.io/freightos/packages/freightos-packages.yml
  title: ''
  type: SDKs
  url: packages/freightos-packages.yml
- group: build
  href: https://artifacts.apis.io/freightos/packages/freightos-packages.yml
  title: ''
  type: Packages
  url: packages/freightos-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freightos.com/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://app.terminal.freightos.com/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freightos.com/enterprise/terminal/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.freightos.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.freightos.com/management/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.freightos.com/reference/get_fax-big-regions
- group: auth
  href: https://artifacts.apis.io/freightos/authentication/freightos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freightos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freightos/security/freightos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightos-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freightos
- group: company
  title: ''
  type: Website
  url: https://www.freightos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.freightos.com/apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Freightos
- group: commercial
  href: https://artifacts.apis.io/freightos/plans/freightos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freightos-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freightos/rate-limits/freightos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freightos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freightos/finops/freightos-finops.yml
  title: ''
  type: FinOps
  url: finops/freightos-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.freightos.com/blog/
coverage:
  checked: '2026-12-09'
  detail: Developer portal OpenAPI JSON requires sign‑in, returning a page‑not‑available HTML shell.
  evidence:
  - status: 200
    url: https://developers.freightos.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-05'
description: Freightos (NASDAQ CRGO) operates a global freight booking marketplace and, through WebCargo by Freightos, a rate-management and eBooking platform used by freight forwarders and carriers to price and book air, ocean, and trucking shipments in real time across 55+ carriers. Freightos publishes a developer portal (developers.freightos.com / developer.freightos.com) with freight-rate estimation, HS-code duties classification, and CO2 emissions APIs, plus the public Shipping Calculator on the marketplace. Bookable live rates, eBooking, and shipment tracking are offered to forwarder, carrier, and TMS/ERP partners under commercial agreements. Most developer-portal APIs are documented as beta and provided as-is, and full access is provisioned per partner rather than via open self-service signup.
finops:
- has_sources: true
  method: generated
  name: Freightos Finops
  primary_unit: ''
  service_category: Logistics and Freight
  slug: freightos-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freightos.png
json_schemas:
- name: PriceForecastResponse
  property_count: 8
  slug: freightos-price-forecast-response
- name: PriceStatsRequestBody
  property_count: 2
  slug: freightos-price-stats-request-body
- name: PriceStatsResponse
  property_count: 3
  slug: freightos-price-stats-response
jsonld:
- class_count: 7
  name: Freightos Context
  property_count: 31
  slug: freightos-context
layout: provider
modified: '2026-07-05'
name: Freightos
nav: Providers
network: true
overview: 'Freightos publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including FAX Airline Specific API, FAX Airlines Specific API, Fax API, and 12 more. Tagged areas include Freight, Logistics, Shipping, Freight Marketplace, and Air Cargo.


  The Freightos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freightos'' developer surface includes getting-started guide, signup flow, pricing, API reference, authentication, documentation, engineering blog, and 24 more developer resources.'
plans:
- name: Freightos Plans Pricing
  plan_count: 3
  slug: freightos-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Freightos Rate Limits
  slug: freightos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Freightos API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 7
  slug: freightos-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freightos/freightos-2026-07-25T215155.png
security:
- kind: authentication
  name: Freightos Authentication
  slug: freightos-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Freightos Domain Security
  slug: freightos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: freightos-price-stats-retrieve
  slug: freightos-price-stats-retrieve
  url: https://artifacts.apis.io/freightos/skills/freightos-price-stats-retrieve.md
slug: freightos
tags:
- Freight
- Logistics
- Shipping
- Freight Marketplace
- Air Cargo
- Ocean Freight
- Rates
- Booking
website: https://www.freightos.com/
---
