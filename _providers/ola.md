---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    event_surface_described: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: The Ola Ride Booking API enables affiliates and partners to let users find, book, and manage Ola rides directly within their applications. It covers ride availability checks, fare estimates, booking c
  name: Ola Ride Booking API
  slug: ola-ride-booking
- description: The Ola Ride Tracking API provides real-time location data for booked rides, including driver position, ETA to pickup, and in-trip tracking. It supports webhooks for push notifications on booking stat
  name: Ola Ride Tracking API
  slug: ola-ride-tracking
- description: The Ola Ride Management API covers post-booking operations including trip history retrieval, ride cancellation with city-specific reason codes, and ride feedback submission. It enables partners to sur
  name: Ola Ride Management API
  slug: ola-ride-management
- description: The Ola Corporate API enables large enterprises to automate employee and expense management on the Ola Corporate dashboard. It provides endpoints for user lifecycle management (add, update, delete, bu
  name: Ola Corporate API
  slug: ola-corporate
- description: Ola Maps is an AI-powered geospatial platform providing routing, geocoding, places search, and map visualization APIs tuned for India. It offers Directions, Distance Matrix, Route Optimizer, Fleet Pla
  name: Ola Maps API
  slug: ola-maps
artifact_total: 21
common:
- group: commercial
  href: https://artifacts.apis.io/ola/plans/ola-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ola-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ola/rate-limits/ola-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ola-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ola/finops/ola-finops.yml
  title: ''
  type: FinOps
  url: finops/ola-finops.yml
- group: company
  title: ''
  type: Website
  url: https://olacabs.com
- group: auth
  href: https://artifacts.apis.io/ola/security/ola-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ola-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.olacabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.olacabs.com/docs/overview
- group: start
  title: ''
  type: Signup
  url: https://developers.olacabs.com/login
- group: auth
  title: ''
  type: Authentication
  url: https://developers.olacabs.com/docs/access-token
- group: design
  title: ''
  type: Webhooks
  url: https://developers.olacabs.com/docs/webhook
- group: start
  title: ''
  type: Portal
  url: https://maps.olakrutrim.com/
- group: docs
  title: ''
  type: Documentation
  url: https://maps.olakrutrim.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://maps.olakrutrim.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tech.olakrutrim.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:affiliates@olacabs.com
- group: operate
  title: ''
  type: Contact
  url: mailto:support@olakrutrim.com
created: '2026-06-13'
description: Ola is India's leading ride-sharing and mobility platform operating across 100+ cities in India and international markets. Its developer ecosystem includes partner APIs for ride booking, real-time driver tracking, trip history, and corporate travel management, as well as the Ola Maps geospatial platform offering AI-powered routing, geocoding, places search, and navigation SDKs optimized for Indian roads and language support. Ride APIs are invite-only for affiliates; Ola Maps offers a self-serve free tier.
features:
- description: Ride APIs use OAuth 2.0 bearer tokens obtained via Ola's login/signup flow; Ola Maps additionally supports API key authentication passed as a query parameter.
  name: OAuth 2.0 Authorization
- description: Ola Consumer APIs offer a staging/sandbox environment (devapi-stg.olacabs-dev.in) for integration testing before production go-live.
  name: Sandbox Environment
- description: Partners can register callback URLs to receive real-time push notifications for booking status transitions, reducing the need for polling the Track Ride endpoint.
  name: Webhooks
- description: Ola Maps uses anonymized fleet data from millions of Ola cabs and EV scooters to keep map data and real-time traffic accurate for Indian road networks.
  name: India-Optimized Maps
- description: Ola Maps navigation and search APIs support 11+ Indian languages including Hindi, Tamil, Telugu, Kannada, and Marathi, with localization across web and mobile SDKs.
  name: Indic Language Support
finops:
- has_sources: true
  method: generated
  name: Ola Finops
  primary_unit: ''
  service_category: Mobility / Geospatial
  slug: ola-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ola.png
integrations:
- description: Ola Corporate bulk user management integrates with HR systems to sync employees and expense codes automatically.
  name: Enterprise HR and ERP Systems
- description: Ola Maps offers special free-tier pricing for startups and SMBs building on the Open Network for Digital Commerce (ONDC).
  name: ONDC Platform
jsonld:
- class_count: 13
  name: Ola Context
  property_count: 36
  slug: ola-context
layout: provider
modified: '2026-09-16'
name: Ola
nav: Providers
network: true
overview: 'Ola is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ride Hailing, Transportation, Maps, Geocoding, and Routing.


  The Ola catalog on APIs.io includes 1 JSON-LD context.


  Ola''s developer surface includes developer portal, documentation, signup flow, authentication, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Ola Plans Pricing
  plan_count: 5
  slug: ola-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Ola Rate Limits
  slug: ola-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 14.3
    developer_ergonomics: 36.0
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 23.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ola/ola-2026-10-11T111825.png
security:
- kind: domain-security
  name: Ola Domain Security
  slug: ola-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ola
tags:
- Ride Hailing
- Transportation
- Maps
- Geocoding
- Routing
- Corporate Travel
- India
- Mobility
use_cases:
- description: Travel, hospitality, and consumer apps embed Ola ride booking directly so their users can find and book a cab without switching to the Ola app.
  name: Ride Booking Integration
- description: HR and finance teams use the Ola Corporate API to automate employee onboarding, enforce travel policies, and sync ride expense data with ERP and expense platforms.
  name: Corporate Mobility Management
- description: Delivery and logistics operators use Ola Maps Directions, Distance Matrix, and Route Optimizer APIs to plan efficient last-mile routes across Indian cities.
  name: Logistics and Fleet Routing
- description: Consumer and B2B apps use Ola Maps Places and Geocoding APIs for address autocomplete, nearby business discovery, and coordinate-to-address conversion tuned for India.
  name: Location Search for Indian Apps
website: https://olacabs.com
---
