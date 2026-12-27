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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: List and filter vehicles (getVehicles with VehicleFilter), fetch a vehicle by ID or VIN (getVehicleById, getVehiclesByVin), list active vehicles, read vehicle types and custom fields, inspect mapped s
  name: Fleet Complete Unity Vehicles API
  slug: fleetcomplete-unity-vehicles-api
- description: Manage the people and drivers in a fleet - list and filter people (getPeople with PersonFilter), fetch a person by ID, read custom fields, and look up driver-to-vehicle assignments (getDriverAssignmen
  name: Fleet Complete Unity Drivers & People API
  slug: fleetcomplete-unity-drivers-people-api
- description: Fetch a geofence by ID or list/filter geofences (getGeofenceById, getGeofences with GeofenceFilter), then create, update, or delete a geofence and move geofences between groups (changeGeofenceGroups).
  name: Fleet Complete Unity Geofences API
  slug: fleetcomplete-unity-geofences-api
- description: Look up telematics hardware by ID or serial (getDeviceById, getDevicesBySerial; the older getDeviceBySerial is documented as deprecated), and read or set in-cab dash-cam privacy mode (getCameraPrivacy
  name: Fleet Complete Unity Devices & Cameras API
  slug: fleetcomplete-unity-devices-cameras-api
- description: Read the organizational groups and roles used to segment vehicles, people, and geofences (getGroups, getRoles), and create, update, or delete groups (createGroup, updateGroup, deleteGroup).
  name: Fleet Complete Unity Groups & Roles API
  slug: fleetcomplete-unity-groups-roles-api
- description: Pull "wrapped" report data and its input options (getWrappedReport, getWrappedReportInputs), read work schedules by ID or in bulk (getWorkScheduleById, getWorkSchedules), read alert/compliance rules (
  name: Fleet Complete Unity Reports & Scheduling API
  slug: fleetcomplete-unity-reports-scheduling-api
- description: Older, regionally hosted OAuth REST surface predating the Unity GraphQL API, still referenced in Fleet Complete/Powerfleet support materials as the "FleetComplete WebAPI" (versioned v8_5_0/v8_6_1) and
  name: Fleet Complete Legacy Integration WebAPI
  slug: fleetcomplete-legacy-integration-webapi
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/fleetcomplete/security/fleetcomplete-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fleetcomplete-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fleetcomplete/security/fleetcomplete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetcomplete-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fleet-complete
- group: company
  title: ''
  type: Website
  url: https://www.fleetcomplete.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fleetcomplete.com/api/
- group: commercial
  href: https://artifacts.apis.io/fleetcomplete/plans/fleetcomplete-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetcomplete-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fleetcomplete/rate-limits/fleetcomplete-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fleetcomplete-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fleetcomplete/finops/fleetcomplete-finops.yml
  title: ''
  type: FinOps
  url: finops/fleetcomplete-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.fleetcomplete.com/feed/
created: '2026-07-03'
description: Fleet Complete (operating under parent company Powerfleet since its 2024 rebrand) is a global connected commercial vehicle and mobile workforce management platform - GPS/telematics tracking, driver safety, dispatching, geofencing, and regulatory (HOS/ELD) compliance. Its current developer surface is the Unity API, a Bearer-token-authenticated GraphQL API at api.fleetcomplete.com/graphql covering vehicles, drivers/people, geofences, devices/cameras, groups/roles, and reports/work schedules with roughly 30 queries and 22 mutations. Fleet Complete also still references an older, regionally hosted REST "Integration WebAPI" / EcoFleet-SeeMe surface (versioned v8_5_0/v8_6_1) covering vehicle trip history, tasks/dispatch, work schedules, and logbook reporting. Standard API access is provided free to existing Fleet Complete/Powerfleet clients; custom integrations built by Fleet Complete Professional Services carry additional fees.
finops:
- has_sources: true
  method: generated
  name: Fleet Complete Finops
  primary_unit: ''
  service_category: IoT / Fleet Management and Telematics
  slug: fleetcomplete-finops
  template: false
graphqls:
- description: Fleet Complete's current developer surface is the Unity API - a single GraphQL
  name: Fleet Complete Unity GraphQL API
  slug: fleetcomplete-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleetcomplete.png
layout: provider
modified: '2026-07-03'
name: Fleet Complete
nav: Providers
network: true
overview: 'Fleet Complete is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, GPS Tracking, IoT, and GraphQL.


  Fleet Complete''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Fleet Complete Plans Pricing
  plan_count: 3
  slug: fleetcomplete-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: Fleet Complete Rate Limits
  slug: fleetcomplete-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fleetcomplete/fleetcomplete-2026-07-25T214736.png
security:
- kind: domain-security
  name: Fleet Complete Domain Security
  slug: fleetcomplete-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fleet Complete Vulnerability Disclosure
  slug: fleetcomplete-vulnerability-disclosure
  summary_line: no policy recorded
slug: fleetcomplete
tags:
- Fleet Management
- Telematics
- GPS Tracking
- IoT
- GraphQL
- Vehicle Tracking
- Driver Safety
- Geofencing
website: https://www.fleetcomplete.com/
---
