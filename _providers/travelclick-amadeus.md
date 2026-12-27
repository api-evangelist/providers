---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Family of OAuth 2.0 secured REST APIs for the iHotelier Booking Engine 4.0 (CRS). Enables B2C / web-client applications to search availability, hold and create reservations (including group reservatio
  name: Amadeus iHotelier BE API
  slug: amadeus-ihotelier-be-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.amadeus-hospitality.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.amadeus-hospitality.com/feed/
- group: auth
  href: https://artifacts.apis.io/travelclick-amadeus/security/travelclick-amadeus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/travelclick-amadeus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amadeus-hospitality.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.travelclick.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.travelclick.com/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.travelclick.com/getstarted
- group: start
  title: ''
  type: SignUp
  url: https://developer.travelclick.com/getstarted
- group: operate
  title: ''
  type: Support
  url: mailto:api-admin.tc@amadeus.com
- group: auth
  href: https://artifacts.apis.io/travelclick-amadeus/authentication/travelclick-amadeus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/travelclick-amadeus-authentication.yml
- group: agent
  href: https://artifacts.apis.io/travelclick-amadeus/well-known/travelclick-amadeus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/travelclick-amadeus-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amadeus-hospitality.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amadeus-hospitality.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/travelclick-amadeus/terms/travelclick-amadeus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/travelclick-amadeus-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/travelclick-amadeus/ai-preferences/travelclick-amadeus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/travelclick-amadeus-ai-preferences.yml
created: '2026-07-17'
description: TravelClick, now Amadeus Hospitality, is a hotel commerce and distribution technology provider whose flagship product is the iHotelier Booking Engine 4.0 (CRS/central reservation system). For developers it publishes the Amadeus iHotelier BE API — a family of OAuth 2.0 secured REST APIs that let web and B2C guest-facing applications search availability, hold and create reservations, manage group bookings, and drive the hotel booking flow. TravelClick also operates OTA Connect, a distribution API that connects channel-management partners and OTAs to hotel inventory. API documentation and interactive testing are available to accounts registered on the developer portal at developer.travelclick.com; non-production API keys are issued on request.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/travelclick-amadeus.png
layout: provider
modified: '2026-10-06'
name: TravelClick (Amadeus)
nav: Providers
network: true
overview: 'TravelClick (Amadeus) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Hospitality, Hotels, and Travel.


  TravelClick (Amadeus)''s developer surface includes engineering blog, documentation, getting-started guide, signup flow, support, authentication, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/travelclick-amadeus/travelclick-amadeus-2026-09-02T164140.png
security:
- kind: authentication
  name: TravelClick (Amadeus) Authentication
  slug: travelclick-amadeus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: TravelClick (Amadeus) Domain Security
  slug: travelclick-amadeus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: travelclick-amadeus
tags:
- Company
- Ai Apps
- Hospitality
- Hotels
- Travel
- Booking Engine
- Reservations
- Distribution
- Central Reservation System
- OAuth
- Authentication
website: https://www.amadeus-hospitality.com/
---
