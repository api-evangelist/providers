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
    auth_clarity: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Static GTFS feed and GTFS-RT vehicle positions and trip updates for MDOT MTA Local Bus service. Includes GTFS-Fares V2 fare data.
  name: MDOT MTA Local Bus GTFS
  slug: mta-local-bus-gtfs
- description: Static GTFS feed and GTFS-RT vehicle positions and trip updates for MDOT MTA Light Rail service. Includes GTFS-Fares V2 fare data.
  name: MDOT MTA Light Rail GTFS
  slug: mta-light-rail-gtfs
- description: Static GTFS feed and GTFS-RT vehicle positions and trip updates for MDOT MTA Metro Subway service. Includes GTFS-Fares V2 fare data.
  name: MDOT MTA Metro Subway GTFS
  slug: mta-metro-subway-gtfs
- description: Static GTFS feed and GTFS-RT vehicle positions and trip updates for MDOT MTA MARC commuter rail service.
  name: MDOT MTA MARC Train GTFS
  slug: mta-marc-train-gtfs
- description: Static GTFS feed and GTFS-RT vehicle positions and trip updates for MDOT MTA Commuter Bus service.
  name: MDOT MTA Commuter Bus GTFS
  slug: mta-commuter-bus-gtfs
- description: System-wide GTFS-RT service alerts feed for all MDOT MTA modes.
  name: MDOT MTA Service Alerts
  slug: mta-service-alerts
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/maryland-transit-administration/plans/maryland-transit-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maryland-transit-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maryland-transit-administration/rate-limits/maryland-transit-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maryland-transit-administration-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maryland-transit-administration/finops/maryland-transit-administration-finops.yml
  title: ''
  type: FinOps
  url: finops/maryland-transit-administration-finops.yml
- group: auth
  href: https://artifacts.apis.io/maryland-transit-administration/security/maryland-transit-administration-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maryland-transit-administration-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maryland-transit-administration/security/maryland-transit-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maryland-transit-administration-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mtamaryland
- group: start
  title: ''
  type: Portal
  url: https://www.mta.maryland.gov/developer-resources
- group: company
  title: ''
  type: Website
  url: https://www.mta.maryland.gov/
- group: docs
  title: ''
  type: GTFS Specification
  url: https://gtfs.org/
- group: docs
  title: ''
  type: Swiftly Documentation
  url: https://swiftly-inc.stoplight.io/docs/realtime-standalone/
- group: build
  title: ''
  type: Integrations
  url: https://www.mta.maryland.gov/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.mta.maryland.gov/articles
created: '2025-05-02'
description: The Maryland Transit Administration (MDOT MTA) supports open transit data initiatives and makes resources available to developers and applications. It primarily uses the General Transit Feed Specification (GTFS) and GTFS-RT to convey schedule, geographic, fare, vehicle position, and trip update data for Local Bus, Light Rail, Metro Subway, MARC Train, and Commuter Bus services in a standardized format.
finops:
- has_sources: false
  method: generated
  name: Maryland Transit Administration Finops
  primary_unit: request
  service_category: API
  slug: maryland-transit-administration-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maryland-transit-administration.png
layout: provider
modified: '2026-04-28'
name: Maryland Transit Administration
nav: Providers
network: true
overview: 'Maryland Transit Administration is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, GTFS, GTFS-RT, Public Transportation, and Transit.


  Maryland Transit Administration''s developer surface includes developer portal, engineering blog, and 10 more developer resources.'
plans:
- name: Maryland Transit Administration Plans Pricing
  plan_count: 3
  slug: maryland-transit-administration-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Maryland Transit Administration Rate Limits
  slug: maryland-transit-administration-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 13.3
      score: 14.4
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maryland-transit-administration/maryland-transit-administration-2026-06-20T185010.png
security:
- kind: domain-security
  name: Maryland Transit Administration Domain Security
  slug: maryland-transit-administration-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Maryland Transit Administration Vulnerability Disclosure
  slug: maryland-transit-administration-vulnerability-disclosure
  summary_line: no policy recorded
slug: maryland-transit-administration
tags:
- Government
- GTFS
- GTFS-RT
- Public Transportation
- Transit
- Bus
- Rail
- Subway
website: https://www.mta.maryland.gov/
---
