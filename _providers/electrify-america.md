---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: REST API for locating and querying Electrify America charging stations. Enables partners and OEM integrators to search for stations by geographic area or coordinates, retrieve station details (address
  name: Electrify America Stations API
  slug: stations-api
- description: Real-time charger availability API that returns live connector status (available, in-use, faulted, offline) for individual charging stations and EVSE units. Used by automotive OEM in-vehicle navigatio
  name: Electrify America Availability API
  slug: availability-api
- description: API providing per-session and per-kWh pricing data for Electrify America charging stations. Supports time-of-use (TOU) pricing retrieval so partners and in-vehicle systems can display accurate session
  name: Electrify America Pricing API
  slug: pricing-api
- description: API for initiating, monitoring, and retrieving data for EV charging sessions. Enables partner applications to start and stop charging sessions, poll live session telemetry (energy delivered, duration,
  name: Electrify America Sessions API
  slug: sessions-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/electrify-america/security/electrify-america-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electrify-america-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.electrifyamerica.com
- group: start
  title: ''
  type: Portal
  url: https://developer.electrifyamerica.com
- group: start
  title: ''
  type: Signup
  url: https://developer.electrifyamerica.com
- group: other
  title: Electrify America iOS App
  type: MobileApp
  url: https://apps.apple.com/us/app/electrify-america/id1458030456
- group: other
  title: Electrify America Android App
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.ea.evowner
- group: commercial
  title: ''
  type: Pricing
  url: https://www.electrifyamerica.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://cloud.email.electrifyamerica.com/network-and-planned-maintenance
- group: company
  title: ''
  type: Newsroom
  url: https://media.electrifyamerica.com/
- group: operate
  title: ''
  type: FAQ
  url: https://www.electrifyamerica.com/mobile-faq/
- group: other
  title: ''
  type: StationLocator
  url: https://www.electrifyamerica.com/locate-charger/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/electrify-america
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ElectrifyAm
- group: commercial
  href: https://artifacts.apis.io/electrify-america/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/electrify-america/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/electrify-america/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
created: '2026-06-13'
description: Electrify America is the largest open EV fast-charging network in the United States, operating more than 5,600 DC fast chargers at over 1,080 locations across the US and Canada. Subsidiary of Volkswagen Group of America, the network offers charging speeds up to 350 kW and supports CCS, CHAdeMO, and NACS connectors. Electrify America provides REST APIs through a partner developer portal that enables automotive OEMs and enterprise integrators to locate charging stations, check real-time charger availability, retrieve session pricing, and manage charging sessions. Authentication is handled via OAuth2 / Auth0. A consumer-facing mobile app (iOS/Android) provides pass-based subscription plans (Pass and Pass+) with per-kWh pricing, and the Plug&Charge standard (ISO 15118) is supported at all stations for certificate-based auto-authentication.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/electrify-america.png
layout: provider
modified: '2026-06-13'
name: Electrify America
nav: Providers
network: true
overview: 'Electrify America is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Electric Vehicles, EV Charging, Charging Stations, DC Fast Charging, and Plug and Charge.


  Electrify America''s developer surface includes developer portal, signup flow, pricing, FAQ, and 12 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 13.2
      score: 6.6
      weight: 0.15
    base: 18.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.8
    discoverability: 80.4
    operational_transparency: 14.3
  previous_composite: 18.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/electrify-america/electrify-america-2026-06-20T180553.png
security:
- kind: domain-security
  name: Electrify America Domain Security
  slug: electrify-america-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: electrify-america
tags:
- Electric Vehicles
- EV Charging
- Charging Stations
- DC Fast Charging
- Plug and Charge
- Automotive
- Energy
- Transportation
- Mobility
website: https://www.electrifyamerica.com
---
