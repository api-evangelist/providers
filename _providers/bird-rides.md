---
access_model:
  confidence: low
  label: Free · Requires approval
  onboarding: approval
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bird Agentic Access
  operation_count: 10
  slug: bird-rides-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- description: Credentialed city / municipal data portal at https://city-data.bird.co providing partner cities with access to fleet, trip, and operational data feeds beyond the public GBFS surface. Access is granted
  name: Bird City Data Portal
  slug: bird-city-data-portal
- description: Bird Platform is the white-label fleet operator program that lets independent local operators run a Bird-branded e-scooter service in their own market using Bird vehicles, the Bird consumer app, and a
  name: Bird Platform (Fleet Operator)
  slug: bird-platform-operator
- description: 'The undocumented mobile-app backend that powers the Bird iOS and Android consumer apps. Hosts include api.birdapp.com, api-auth.prod.birdapp.com, and api-bird.prod.birdapp.com. The surface is email + '
  name: Bird Mobile App Backend (Unofficial)
  slug: bird-mobile-app-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 2
  description: GBFS auto-discovery and version metadata
  name: Bird Discovery API
  slug: bird-rides-discovery-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 1
  description: No-ride / no-parking polygon zones
  name: Bird Geofencing API
  slug: bird-rides-geofencing-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 1
  description: Rider-facing pricing plans
  name: Bird Pricing API
  slug: bird-rides-pricing-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 2
  description: Real-time feeds with 60-second TTL
  name: Bird Realtime API
  slug: bird-rides-realtime-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 2
  description: Docking-station information (mostly empty for free-floating Bird markets)
  name: Bird Stations API
  slug: bird-rides-stations-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 2
  description: System-level information and regions
  name: Bird System API
  slug: bird-rides-system-api
- baseURL: https://mds.bird.co/gbfs/v2/public/{city}
  baseurl_source: declared
  conformant_ops: 2
  description: Vehicle inventory and real-time availability
  name: Bird Vehicles API
  slug: bird-rides-vehicles-api
artifact_total: 45
collections:
- collection_type: open
  name: Bird GBFS Feed
  slug: open-bird-gbfs
- collection_type: open
  name: Bird GBFS Feed Discovery API
  slug: open-bird-rides-discovery-api
- collection_type: open
  name: Bird GBFS Feed Discovery Geofencing API
  slug: open-bird-rides-geofencing-api
- collection_type: open
  name: Bird GBFS Feed Discovery Pricing API
  slug: open-bird-rides-pricing-api
- collection_type: open
  name: Bird GBFS Feed Discovery Realtime API
  slug: open-bird-rides-realtime-api
- collection_type: open
  name: Bird GBFS Feed Discovery Stations API
  slug: open-bird-rides-stations-api
- collection_type: open
  name: Bird GBFS Feed Discovery System API
  slug: open-bird-rides-system-api
- collection_type: open
  name: Bird GBFS Feed Discovery Vehicles API
  slug: open-bird-rides-vehicles-api
common:
- group: other
  href: https://artifacts.apis.io/bird-rides/capabilities/bird-rides-capability-edges.yml
  title: Bird Business Capability Map
  type: CapabilityMap
  url: capabilities/bird-rides-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bird-rides/agentic-access/bird-rides-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bird-rides-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bird-rides/security/bird-rides-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bird-rides-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bird.co
- group: other
  title: ''
  type: Product
  url: https://three.bird.co
- group: other
  title: ''
  type: Product
  url: https://bikeshare.bird.co
- group: docs
  title: ''
  type: Documentation
  url: https://www.bird.co/how
- group: other
  title: ''
  type: Map
  url: https://www.bird.co/map
- group: other
  title: ''
  type: Safety
  url: https://www.bird.co/safety
- group: other
  title: ''
  type: Sustainability
  url: https://www.bird.co/sustainability
- group: operate
  title: ''
  type: Support
  url: https://help.bird.co
- group: other
  title: ''
  type: Cities
  url: https://www.bird.co/cities
- group: other
  title: ''
  type: Platform
  url: https://www.bird.co/platform
- group: other
  title: ''
  type: FleetManager
  url: https://www.bird.co/us-fm
- group: company
  title: ''
  type: OperatorPartner
  url: https://www.bird.co/us-op
- group: company
  title: ''
  type: About
  url: https://www.bird.co/about
- group: company
  title: ''
  type: Careers
  url: https://www.bird.co/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.bird.co/contact-us
- group: company
  title: ''
  type: Press
  url: https://www.bird.co/press
- group: company
  title: ''
  type: Blog
  url: https://www.bird.co/blog
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.bird.co
- group: commercial
  title: ''
  type: Terms
  url: https://www.bird.co/terms
- group: commercial
  title: ''
  type: Privacy
  url: https://www.bird.co/privacy
- group: commercial
  title: ''
  type: License
  url: https://www.bird.co/wp-content/uploads/2019/03/GBFS-Data-License-Agreement-2018-09-25.pdf
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/bird-be-free-enjoy-the-ride/id1260842311
- group: other
  title: ''
  type: PlayStore
  url: https://play.google.com/store/apps/details?id=co.bird.android
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/birdrides
- group: build
  title: Third Lane Mobility (parent)
  type: GitHubOrganization
  url: https://github.com/thirdlanemobility
- group: other
  title: Third Lane Mobility, Inc.
  type: ParentCompany
  url: https://www.thirdlanemobility.com
- group: other
  title: Spin
  type: SisterBrand
  url: https://www.spin.app
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/birdride
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/bird
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bird-rides
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Bird_Global
- group: commercial
  href: https://artifacts.apis.io/bird-rides/plans/bird-rides-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bird-rides-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bird-rides/rate-limits/bird-rides-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bird-rides-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bird-rides/finops/bird-rides-finops.yml
  title: ''
  type: FinOps
  url: finops/bird-rides-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bird-rides/terms/bird-rides-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bird-rides-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bird-rides/privacy/bird-rides-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bird-rides-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bird-rides/eligibility/bird-rides-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bird-rides-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bird-rides/ai-preferences/bird-rides-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bird-rides-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bird-rides/data-license/bird-rides-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bird-rides-data-license.yml
created: '2026-05-25'
description: Bird is a shared electric scooter and bike micromobility operator headquartered in Miami, Florida and operating as the global anchor brand of Third Lane Mobility, Inc. Founded in 2017 by Travis VanderZanden, Bird pioneered the dockless electric scooter category in Santa Monica, California and rapidly expanded to hundreds of cities across North America, Europe, and the Middle East. After overstating revenue, delisting from the NYSE in September 2023 (ticker BRDS), and filing Chapter 11 bankruptcy in December 2023, Bird emerged in April 2024 under the new private parent company Third Lane Mobility, Inc., which also owns the Spin brand acquired from TIER in September 2023. Bird operates the Bird Three e-scooter and a Bird Bikeshare service, plus the Bird Platform white-label program for independent fleet operators and a Cities partner program that ships "in-depth APIs" and operator dashboards to municipal partners. Bird publishes public General Bikeshare Feed Specification (GBFS)
  auto-discovery feeds at mds.bird.co for 88+ cities across 12 countries (AT, BE, CA, CH, DE, ES, FI, FR, IL, IT, PT, US), and operates a private city-data portal at city-data.bird.co for credentialed municipal API access. There is no public consumer / 3rd-party developer API or SDK — the consumer surface is the iOS and Android Bird apps, the Bird Three product site, and the Bikeshare site. The undocumented mobile backend at api.birdapp.com / api-auth.prod.birdapp.com is well-documented in the community WoBike project but is not officially sanctioned for third-party use.
examples:
- key_count: 4
  name: Bird System Information Example
  slug: bird-system-information-example
- key_count: 4
  name: Bird Vehicle Types Example
  slug: bird-vehicle-types-example
features:
- Bird Three — flagship dockless electric scooter with swappable batteries, GPS, anti-theft and government-technology features
- Bird Bikeshare — electric-assist pedal bike service with 60 km nominal range
- Public GBFS v2.3 auto-discovery feeds for 88 cities across 12 countries (AT BE CA CH DE ES FI FR IL IT PT US)
- GBFS sub-feeds — system_information, vehicle_types, free_bike_status, station_information, station_status, geofencing_zones, system_pricing_plans, system_regions, gbfs_versions
- 60-second TTL on real-time GBFS data with both v1.1 and v2.3 advertised in MobilityData systems.csv
- City data portal at city-data.bird.co for credentialed municipal access to operational and trip data
- Bird Platform — white-label fleet operator program with hosted dashboard, historical analytics, geospatial tools, and GovTech compliance features
- Bird Cities partner program with custom dashboards and "in-depth APIs" for municipal trend analysis
- Bird Community Pricing — 50% discount for qualifying low-income riders
- Community Mode for resident issue reporting (improperly parked vehicles, hazards)
- SMS unlock and cash payment options for unbanked / no-smartphone riders
- In-app no-ride and no-parking geofencing enforced via GBFS geofencing_zones feed
- iOS and Android consumer apps with magic-link email authentication
- 200,000+ vehicle fleet under Third Lane Mobility (Bird + Spin)
- 350+ city footprint across North America, Europe, Middle East, and Asia
finops:
- has_sources: true
  method: generated
  name: Bird Finops
  primary_unit: ''
  service_category: ''
  slug: bird-rides-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bird-rides.png
json_schemas:
- name: Bird Geofencing Zone
  property_count: 3
  slug: bird-geofencing-zone
- name: Bird System Information
  property_count: 7
  slug: bird-system-information
- name: Bird Vehicle
  property_count: 8
  slug: bird-vehicle
jsonld:
- class_count: 20
  name: Bird Rides Context
  property_count: 8
  slug: bird-rides-context
layout: provider
modified: '2026-05-25'
name: Bird
nav: Providers
network: true
overview: 'Bird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Discovery API, Geofencing API, Pricing API, and 7 more. Tagged areas include Micromobility, Shared Mobility, Electric Scooters, E-Scooter, and E-Bikes.


  The Bird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bird''s developer surface includes documentation, support, engineering blog, terms of service, privacy policy, and 37 more developer resources.'
plans:
- name: Bird Plans Pricing
  plan_count: 4
  slug: bird-rides-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Bird Rate Limits
  slug: bird-rides-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bird — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bird-rides-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 37.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 23.5
    contract_quality: 67.2
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bird-rides/bird-rides-2026-06-20T173255.png
security:
- kind: domain-security
  name: Bird Domain Security
  slug: bird-rides-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bird-rides
tags:
- Micromobility
- Shared Mobility
- Electric Scooters
- E-Scooter
- E-Bikes
- Bike Share
- Transportation
- Urban Mobility
- GBFS
- General Bikeshare Feed Specification
- Mobility Data Specification
- MDS
- Geofencing
- Cities
- Smart Cities
- Fleet Management
- Third Lane Mobility
- Mobility
website: https://www.bird.co
---
