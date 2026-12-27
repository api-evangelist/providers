---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TourRadar Agentic Access
  operation_count: 21
  slug: tourradar-agentic-access
  summary_line: 21 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Bookings API from TourRadar — 5 operation(s) for bookings.
  name: TourRadar Bookings API
  phrasing_intents:
  - id: getV1Bookings
    intent: List partner bookings
    question: Which bookings has my partner account created in TourRadar?
  - id: postV1Bookings
    intent: Create a booking
    question: How do I book a passenger on a tour departure?
  - id: getV1BookingsAffiliate
    intent: List affiliate bookings
    question: Which bookings were created by my affiliate partner?
  - id: getV1BookingsOperatorByOperatorByBookingCode
    intent: Get an operator's booking
    question: How do I look up a booking by its operator booking code?
  - id: getV1BookingsByBookingId
    intent: Get a partner booking
    question: What are the details of a booking I created?
  - id: getV1BookingsByBookingIdStatus
    intent: Check a partner booking's status
    question: Has my partner booking been confirmed yet?
  phrasing_ops: 6
  slug: tourradar-bookings-api
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Bulk API from TourRadar — 2 operation(s) for bulk.
  name: TourRadar Bulk API
  phrasing_intents:
  - id: getV1OperatorsByOperatorBulkDepartures
    intent: Download an operator's departure dates in bulk
    question: How do I get all departure dates for an operator to import into my own system?
  - id: getV1OperatorsByOperatorBulkTours
    intent: Download an operator's tour data in bulk
    question: How do I bulk download an operator's tours for my own database?
  phrasing_ops: 2
  slug: tourradar-bulk-api
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Operators API from TourRadar — 3 operation(s) for operators.
  name: TourRadar Operators API
  phrasing_intents:
  - id: getV1Operators
    intent: List all tour operators
    question: Which tour operators does TourRadar have content for?
  - id: getV1OperatorsByOperator
    intent: Get one tour operator
    question: What are the terms and conditions of a particular tour operator?
  - id: getV1OperatorsByOperatorBookingFields
    intent: Get booking fields for an operator
    question: What fields do I need to book a tour with a specific operator?
  phrasing_ops: 3
  slug: tourradar-operators-api
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Pricing & Availability API from TourRadar — 4 operation(s) for pricing & availability.
  name: TourRadar Pricing & Availability API
  phrasing_intents:
  - id: getV1ToursByTourIdDepartures
    intent: List departure dates for a tour
    question: When does a tour depart over the next year?
  - id: getV1ToursByTourIdDeparturesByDepartureId
    intent: Get details of one departure
    question: What accommodation and addons are offered on a specific departure?
  - id: postV1ToursByTourIdDeparturesByDepartureIdPrice
    intent: Calculate a booking price
    question: How much will a booking cost with a given number of passengers?
  - id: getV1ToursByTourIdPrices
    intent: List a tour's price categories
    question: What passenger types and age limits does a tour have?
  phrasing_ops: 4
  slug: tourradar-pricing-availability-api
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Taxonomy API from TourRadar — 4 operation(s) for taxonomy.
  name: TourRadar Taxonomy API
  phrasing_intents:
  - id: getV1TaxonomyCurrencies
    intent: List currencies supported by TourRadar
    question: Which currencies does TourRadar accept?
  - id: getV1TaxonomyDestinationsByType
    intent: List destinations of a given type
    question: What cities are in a given country?
  - id: getV1TaxonomyLanguages
    intent: List guided languages for tours
    question: Which languages are tours offered in?
  - id: getV1TaxonomyToursTypes
    intent: List tour types and their groups
    question: What tour types are available, grouped by category?
  phrasing_ops: 4
  slug: tourradar-taxonomy-api
- baseURL: https://api.b2b.tourradar.com
  baseurl_source: declared
  description: The Tours API from TourRadar — 2 operation(s) for tours.
  name: TourRadar Tours API
  phrasing_intents:
  - id: getV1ToursSearch
    intent: Search tours by destination, price and date
    question: Which tours depart from Paris and cost less than $200 a day?
  - id: getV1ToursByTourId
    intent: Get a single tour's details
    question: What does a specific tour include and how much does it cost?
  phrasing_ops: 2
  slug: tourradar-tours-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/tourradar/capabilities/tourradar-capability-edges.yml
  title: TourRadar Business Capability Map
  type: CapabilityMap
  url: capabilities/tourradar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tourradar/agentic-access/tourradar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tourradar-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tourradar/rate-limits/tourradar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tourradar-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tourradar/rules/tourradar-rules.yml
  title: ''
  type: Spectral
  url: rules/tourradar-rules.yml
- group: design
  href: https://artifacts.apis.io/tourradar/json-ld/tourradar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tourradar-context.jsonld
- group: design
  href: https://artifacts.apis.io/tourradar/vocabulary/tourradar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tourradar-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tourradar/data-model/tourradar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tourradar-data-model.yml
- group: design
  href: https://artifacts.apis.io/tourradar/conventions/tourradar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tourradar-conventions.yml
- group: start
  href: https://artifacts.apis.io/tourradar/sandbox/tourradar-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tourradar-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tourradar/errors/tourradar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tourradar-problem-types.yml
- group: other
  href: https://artifacts.apis.io/tourradar/hosts/tourradar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tourradar-hosts.yml
- group: other
  href: https://artifacts.apis.io/tourradar/vendors/tourradar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tourradar-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tourradar.com/trust
- group: auth
  href: https://artifacts.apis.io/tourradar/security/tourradar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tourradar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tourradar.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.api.b2b.tourradar.com
- group: docs
  title: ''
  type: Documentation
  url: https://dashboard.api.b2b.tourradar.com/docs
- group: start
  title: ''
  type: Login
  url: https://dashboard.api.b2b.tourradar.com/signin
- group: operate
  title: ''
  type: Support
  url: https://customer.help.tourradar.com/wiki/spaces/CS/overview
- group: company
  title: ''
  type: Blog
  url: https://www.daystocome.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TourRadar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tourradar.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tourradar.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.tourradar.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sandbox.b2b.tourradar.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.tourradar.com/press
- group: operate
  title: ''
  type: Support
  url: https://support.tourradar.com/
- group: auth
  href: https://artifacts.apis.io/tourradar/authentication/tourradar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tourradar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tourradar/scopes/tourradar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tourradar-scopes.yml
- group: other
  href: https://artifacts.apis.io/tourradar/well-known/tourradar-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/tourradar-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/tourradar/well-known/tourradar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tourradar-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tourradar/well-known/tourradar-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tourradar-security.txt
- group: agent
  href: https://artifacts.apis.io/tourradar/llms/tourradar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tourradar-llms.txt
- group: design
  href: https://artifacts.apis.io/tourradar/conformance/tourradar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tourradar-conformance.yml
- group: design
  href: https://artifacts.apis.io/tourradar/components/tourradar-components.yml
  title: ''
  type: Components
  url: components/tourradar-components.yml
- group: auth
  href: https://artifacts.apis.io/tourradar/security/tourradar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tourradar-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.tourradar.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/tourradar/terms/tourradar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tourradar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tourradar/privacy/tourradar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tourradar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tourradar/eligibility/tourradar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tourradar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tourradar/ai-preferences/tourradar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tourradar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tourradar/data-license/tourradar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tourradar-data-license.yml
created: '2026-07-17'
description: TourRadar is the world's largest online marketplace for multi-day organized adventures, connecting travelers with more than 50,000 tours, safaris, and river cruises from over 2,500 vetted operators worldwide. Headquartered in Vienna, Austria, the company also operates a B2B Distribution API that lets OTAs, airlines, GDSs, and travel agencies search tour content and book departures through a unified API, alongside embeddable booking widgets and an affiliate program (RISE) for creators and publishers.
finops:
- has_sources: true
  method: derived
  name: TourRadar Finops
  primary_unit: ''
  service_category: ''
  slug: tourradar-finops
  template: true
image: https://cdn.tourradar.com/s3/content-pages/391/1200x630/j705A8.png
json_schemas:
- name: BookingFields
  property_count: 0
  slug: tourradar-booking-fields
- name: BookingInput
  property_count: 11
  slug: tourradar-booking-input
- name: BookingResponse
  property_count: 1
  slug: tourradar-booking-response
- name: Booking
  property_count: 30
  slug: tourradar-booking
- name: OperatorBulkFiles
  property_count: 2
  slug: tourradar-operator-bulk-files
- name: OperatorList
  property_count: 0
  slug: tourradar-operator-list
- name: Operator
  property_count: 6
  slug: tourradar-operator
- name: TaxonomyCurrenciesList
  property_count: 0
  slug: tourradar-taxonomy-currencies-list
- name: TaxonomyDestinationPagination
  property_count: 3
  slug: tourradar-taxonomy-destination-pagination
- name: TaxonomyLanguagesList
  property_count: 0
  slug: tourradar-taxonomy-languages-list
- name: TaxonomyToursTypesList
  property_count: 0
  slug: tourradar-taxonomy-tours-types-list
- name: TourDeparturePrice
  property_count: 5
  slug: tourradar-tour-departure-price
- name: TourDeparture
  property_count: 8
  slug: tourradar-tour-departure
- name: Tour
  property_count: 29
  slug: tourradar-tour
jsonld:
- class_count: 67
  name: Tourradar Context
  property_count: 211
  slug: tourradar-context
layout: provider
modified: '2026-10-20'
name: TourRadar
nav: Providers
network: true
overview: 'TourRadar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Bookings API, Bulk API, Operators API, and 3 more. Tagged areas include Travel, Tours, Booking, Marketplace, and Adventure Travel.


  The TourRadar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TourRadar''s developer surface includes sandbox, documentation, support, engineering blog, API reference, authentication, and 36 more developer resources.'
plans:
- name: TourRadar Plans Pricing
  plan_count: 0
  slug: tourradar-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: TourRadar Rate Limits
  slug: tourradar-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: TourRadar API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: tourradar-rules
scopes:
- name: TourRadar Scopes
  scope_count: 24
  slug: tourradar-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.8
  coverage:
    artifact_dirs: 40
    catalog_earned: 70.0
    catalog_earned_first_party: 8.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 33.3
    contract_quality: 71.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tourradar/tourradar-2026-09-02T163955.png
security:
- kind: authentication
  name: TourRadar Authentication
  slug: tourradar-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: TourRadar Domain Security
  slug: tourradar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TourRadar Vulnerability Disclosure
  slug: tourradar-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tourradar
tags:
- Travel
- Tours
- Booking
- Marketplace
- Adventure Travel
- Distribution
- Affiliates
website: https://www.tourradar.com
---
