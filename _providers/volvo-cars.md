---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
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
  score: 20.5
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Receive vehicle data and send commands to the vehicle. Vehicle data covers status, diagnostics, statistics, and metadata — including odometer, fuel amount, tyre pressures, brake status, engine status,
  name: Volvo Cars Connected Vehicle API
  slug: volvo-cars-connected-vehicle-api
- description: Access the most recent energy state of a BEV or PHEV — battery charge level, target battery charge level, charging connection status, charging system status, charging type, charging power, charger pow
  name: Volvo Cars Energy API
  slug: volvo-cars-energy-api
- description: Retrieve detailed information on a vehicle's current location. Designed for interactive applications that need to know where a consenting driver's Volvo is right now. Same regional availability and ra
  name: Volvo Cars Location API
  slug: volvo-cars-location-api
- description: 'API for managing wallboxes, charging sessions, and user ID tokens — the device-side counterpart to the vehicle-side Energy API. Enables integrations that pair a home charger or public charging device '
  name: Volvo Cars Energy Device API
  slug: volvo-cars-energy-device-api
- description: Volvo Cars API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Volvo Cars API
  slug: volvo-cars-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/volvo-cars/rules/volvo-cars-rules.yml
  title: ''
  type: Spectral
  url: rules/volvo-cars-rules.yml
- group: design
  href: https://artifacts.apis.io/volvo-cars/vocabulary/volvo-cars-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/volvo-cars-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/volvo-cars/conformance/volvo-cars-conformance.yml
  title: ''
  type: Conformance
  url: conformance/volvo-cars-conformance.yml
- group: agent
  href: https://artifacts.apis.io/volvo-cars/llms/volvo-cars-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/volvo-cars-llms.txt
- group: other
  href: https://artifacts.apis.io/volvo-cars/hosts/volvo-cars-hosts.yml
  title: ''
  type: Hosts
  url: hosts/volvo-cars-hosts.yml
- group: build
  href: https://artifacts.apis.io/volvo-cars/integrations/volvo-cars-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/volvo-cars-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/volvo-cars/vendors/volvo-cars-vendors.yml
  title: ''
  type: Vendors
  url: vendors/volvo-cars-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://volvocars.com
- group: auth
  href: https://artifacts.apis.io/volvo-cars/security/volvo-cars-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/volvo-cars-domain-security.yml
- group: start
  title: Volvo Cars Developer Portal
  type: Portal
  url: https://developer.volvocars.com/
- group: docs
  title: APIs Overview
  type: Documentation
  url: https://developer.volvocars.com/apis/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developer.volvocars.com/apis/docs/getting-started/
- group: docs
  title: Authorisation
  type: Documentation
  url: https://developer.volvocars.com/apis/docs/authorisation/
- group: docs
  title: Test Access Tokens
  type: Documentation
  url: https://developer.volvocars.com/apis/docs/test-access-tokens/
- group: docs
  title: Observability
  type: Documentation
  url: https://developer.volvocars.com/apis/docs/observability/
- group: company
  title: News
  type: Blog
  url: https://developer.volvocars.com/news/
- group: commercial
  title: Developer Portal Terms and Conditions
  type: TermsOfService
  url: https://developer.volvocars.com/terms-and-conditions/
- group: commercial
  title: APIs Terms and Conditions
  type: TermsOfService
  url: https://developer.volvocars.com/terms-and-conditions/apis-terms-and-conditions/
- group: other
  title: Supported Locations
  type: Regions
  url: https://developer.volvocars.com/terms-and-conditions/apis-supported-locations/
- group: commercial
  title: Cookie Notice
  type: PrivacyPolicy
  url: https://developer.volvocars.com/cookies/
- group: commercial
  title: Customer Privacy Policy
  type: PrivacyPolicy
  url: https://www.volvocars.com/intl/legal/privacy/customer-privacy-policy/
- group: docs
  title: Open Source
  type: Documentation
  url: https://developer.volvocars.com/open-source/
- group: build
  title: Volvo Cars on GitHub
  type: GitHubOrganization
  url: https://github.com/volvo-cars
- group: build
  title: Developer Portal API Samples
  type: CodeExamples
  url: https://github.com/volvo-cars/developer-portal-api-samples
- group: build
  title: OAuth2 Code Flow Sample
  type: CodeExamples
  url: https://github.com/volvo-cars/developer-portal-api-samples/tree/main/oauth2-code-flow-sample
- group: build
  title: Android Automotive Media Sample
  type: CodeExamples
  url: https://github.com/volvo-cars/automotive-media-sample
- group: build
  title: Web Platform Examples
  type: CodeExamples
  url: https://github.com/volvo-cars/web-platform-examples
- group: build
  title: Android Automotive Wearable Monitoring Sample
  type: CodeExamples
  url: https://github.com/volvo-cars/sample-android-automotive-wearable-monitoring
- group: docs
  title: In-Car Apps (Android Automotive)
  type: Documentation
  url: https://developer.volvocars.com/in-car-apps/
- group: build
  title: Volvo XC40 Recharge Android Automotive Emulator
  type: Tools
  url: https://developer.volvocars.com/in-car-apps/android-emulator-xc40/
- group: docs
  title: Android for Cars (Google)
  type: Documentation
  url: https://developer.android.com/cars
- group: docs
  title: 3D Assets and Simulator
  type: Documentation
  url: https://developer.volvocars.com/3d/
- group: docs
  title: Resources
  type: Documentation
  url: https://developer.volvocars.com/resources/
- group: operate
  title: Developer Portal Support
  type: Support
  url: mailto:developer.portal@volvocars.com
- group: operate
  title: Open Source Program Office
  type: Support
  url: mailto:opensource@volvocars.com
- group: other
  title: Magic Mirror — Featured Project
  type: CaseStudies
  url: https://magicmirror.builders/
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: commercial
  title: ''
  type: Plans
  url: ''
- group: operate
  title: ''
  type: RateLimits
  url: ''
- group: other
  title: ''
  type: Regions
  url: ''
coverage:
  checked: '2026-12-12'
  detail: OpenAPI specification endpoints on developer.volvocars.com require authentication (403 responses).
  evidence:
  - status: 403
    url: https://developer.volvocars.com/apis/connected-vehicle/v2/specification/
  - status: 403
    url: https://developer.volvocars.com/apis/energy/v2/specification/
  - status: 403
    url: https://developer.volvocars.com/apis/location/v1/specification/
  reason: auth-required
  state: gated
created: '2026-05-25T00:00:00.000Z'
description: Volvo Cars is a Swedish premium automotive OEM (headquartered in Gothenburg, owned by Geely) that operates the Volvo Cars Developer Portal as the public face of its connected-vehicle platform. The portal exposes the Connected Vehicle API, Energy API, Energy Device API, and Location API for third-party developers to build applications around real Volvo cars equipped with Volvo On Call or Google Built-In. APIs use OAuth 2.0 against Volvo ID with explicit owner consent, a VCC-API-Key client identifier, and a free tier capped at 10,000 calls per day per app. The portal also covers Android Automotive in-car app development with an official XC40 Recharge emulator, 3D assets and simulator resources, and an active open-source program at github.com/volvo-cars.
features:
- Connected Vehicle API v2 — read vehicle status, diagnostics, statistics, and metadata, and send commands (lock/unlock, climate start/stop, flash lights, sound horn, engine start/stop) backed by a public OpenAPI specification.
- Energy API v2 — latest energy state for BEV and PHEV models, including battery level, charging status, charging power, estimated charging time, and electric range, plus a capabilities endpoint.
- Energy Device API v1 — wallbox, charging session, and user-ID-token management for the device side of charging.
- Location API v1 — current vehicle location for interactive applications.
- OAuth 2.0 authorization-code flow against Volvo ID with explicit per-vehicle owner consent.
- VCC-API-Key client identifier required on every request alongside the OAuth bearer token.
- Public OpenAPI specifications downloadable per API, plus an in-portal sandbox using a demo Volvo ID account.
- Rate limits exposed and documented (100 rpm per user/app, 10 rpm for commands, 10,000 calls/day per app).
- Manual app-publishing review (14-21 days) to grant production credentials, reflecting Volvo Cars' explicit privacy and safety stance.
- Open-source code samples (Node.js OAuth2 code flow, Connected Vehicle data fetch) on the Volvo Cars GitHub organization.
- In-car app development on Android Automotive OS, with an official Volvo XC40 Recharge emulator and Android-for-Cars tooling.
- 3D assets and a Volvo simulator surface for digital and immersive product experiences.
- Open Source Program Office and an active GitHub organization (developer-portal-api-samples, automotive-media-sample, web-platform-examples, and more).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/volvo-cars.png
layout: provider
modified: '2026-09-16'
name: Volvo Cars
nav: Providers
network: true
overview: 'Volvo Cars is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Connected Vehicle API, Energy API, Location API, and 2 more. Tagged areas include Automotive, Connected Vehicles, Electric Vehicles, Telematics, and Android Automotive.


  The Volvo Cars catalog on APIs.io includes 1 Spectral governance ruleset.


  Volvo Cars'' developer surface includes developer portal, documentation, getting-started guide, engineering blog, code examples, tooling, support, and 29 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Volvo Cars API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: volvo-cars-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 13.9
    developer_ergonomics: 48.8
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 26.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/volvo-cars/volvo-cars-2026-06-20T201139.png
security:
- kind: domain-security
  name: Volvo Cars Domain Security
  slug: volvo-cars-domain-security
  summary_line: TLSv1.3 · DMARC
slug: volvo-cars
tags:
- Automotive
- Connected Vehicles
- Electric Vehicles
- Telematics
- Android Automotive
- OEM
- Mobility
- Sweden
website: https://volvocars.com
---
