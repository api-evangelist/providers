---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 18
apis:
- description: Exchanges Base64-encoded Reveal REST credentials for a short-lived bearer authorization token (valid ~20 minutes) via GET /token. Subsequent API calls send an Atmosphere authorization header combining
  name: Verizon Connect Token Authorization API
  slug: verizon-connect-token-authorization-api
- description: Retrieves the vehicles tracked within a Reveal account and their configuration and metadata. Related documented surfaces include the Vehicle Update API and the Attribute API for custom vehicle attribu
  name: Verizon Connect Vehicle API
  slug: verizon-connect-vehicle-api
- description: The Vehicle Update API in the Reveal Real-time Aggregated Data suite lets integrated customers and partners poll the latest GPS position and status captured by vehicles tracked in a Reveal account. De
  name: Verizon Connect Vehicle Location API
  slug: verizon-connect-vehicle-location-api
- description: Retrieves the GPS history for a specified period within a Reveal account, using vehicle number as the unique identifier with a standard GET verb. Endpoints modeled from the published API documentation
  name: Verizon Connect Vehicle GPS History API
  slug: verizon-connect-vehicle-gps-history-api
- description: Provides vehicle trip / segment data - the stops, drives, idles, and journey detail derived from GPS activity for vehicles in a Reveal account. Endpoints modeled from the published API list.
  name: Verizon Connect Vehicle Segment Data API
  slug: verizon-connect-vehicle-segment-data-api
- description: Retrieves and manages the drivers in a Reveal account and their profile data. Endpoints modeled from the published API list.
  name: Verizon Connect Driver API
  slug: verizon-connect-driver-api
- description: Retrieves a specified driver's current activity status (for example GET driver status by driver number), with a companion Driver Status Options API for the configurable status values. Endpoints modele
  name: Verizon Connect Driver Status API
  slug: verizon-connect-driver-status-api
- description: Manages the assignment of drivers to vehicles within a Reveal account. Endpoints modeled from the published API list.
  name: Verizon Connect Driver Assignment API
  slug: verizon-connect-driver-assignment-api
- description: Exposes driver safety and behavior data such as harsh driving, speeding, and related risk events captured across the fleet. Endpoints modeled from the published API list.
  name: Verizon Connect Driver Safety API
  slug: verizon-connect-driver-safety-api
- description: Provides logbook and hours-of-service compliance information (for example current logbook status by driver) to third-party time card reporting, maintenance, routing, and dispatching systems. Endpoints
  name: Verizon Connect Logbook API
  slug: verizon-connect-logbook-api
- description: Manages geofences (Places) - the named locations and boundaries used to trigger entry/exit alerts and location reporting in Reveal. Endpoints modeled from the published API list.
  name: Verizon Connect Geofence API
  slug: verizon-connect-geofence-api
- description: Manages the groups used to organize vehicles, drivers, and assets in a Reveal account, with a companion Group Relocation API for moving entities between groups. Endpoints modeled from the published AP
  name: Verizon Connect Group API
  slug: verizon-connect-group-api
- description: Creates and manages field-service work orders, with companion Work Order Status API and Work Order Type API surfaces for the supporting reference data. Endpoints modeled from the published API list.
  name: Verizon Connect Work Order API
  slug: verizon-connect-work-order-api
- description: Tracks non-powered assets such as trailers and equipment, with companion Non-Powered Assets Update API (latest position/status polling) and Non-Powered Assets GPS History API surfaces. Endpoints model
  name: Verizon Connect Non-Powered Assets API
  slug: verizon-connect-non-powered-assets-api
- description: Exposes fleet inspection (DVIR-style) records completed by drivers, for integration with maintenance and compliance systems. Endpoints modeled from the published API list.
  name: Verizon Connect Fleet Inspections API
  slug: verizon-connect-fleet-inspections-api
- description: 'Provides dash-cam / video safety events captured by Verizon Connect Integrated Video, for pulling triggered clips and event metadata into external safety systems. Endpoints modeled from the published '
  name: Verizon Connect Video Event API
  slug: verizon-connect-video-event-api
- description: Manages the Reveal account users and their details. Endpoints modeled from the published API list.
  name: Verizon Connect User API
  slug: verizon-connect-user-api
- description: Reveal supports two webhook categories - Alert webhooks (event notifications such as Idling, Geofence/Place, Harsh Driving, Ignition, Speeding, Late Start, Long Stop, Sensor activation, Low Battery) a
  name: Verizon Connect Webhooks
  slug: verizon-connect-webhooks
artifact_total: 21
common:
- group: design
  href: https://artifacts.apis.io/verizon-connect/conformance/verizon-connect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verizon-connect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verizon-connect/llms/verizon-connect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verizon-connect-llms.txt
- group: agent
  href: https://artifacts.apis.io/verizon-connect/well-known/verizon-connect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verizon-connect-well-known.yml
- group: other
  href: https://artifacts.apis.io/verizon-connect/hosts/verizon-connect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verizon-connect-hosts.yml
- group: build
  href: https://artifacts.apis.io/verizon-connect/integrations/verizon-connect-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/verizon-connect-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/verizon-connect/vendors/verizon-connect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verizon-connect-vendors.yml
- group: build
  href: https://artifacts.apis.io/verizon-connect/packages/verizon-connect-packages.yml
  title: ''
  type: SDKs
  url: packages/verizon-connect-packages.yml
- group: build
  href: https://artifacts.apis.io/verizon-connect/packages/verizon-connect-packages.yml
  title: ''
  type: Packages
  url: packages/verizon-connect-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verizonconnect.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.verizonconnect.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.verizonconnect.com/company/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.verizonconnect.com/onboarding/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/verizonconnect
- group: auth
  href: https://artifacts.apis.io/verizon-connect/security/verizon-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verizon-connect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verizonconnect.com
- group: docs
  title: ''
  type: Documentation
  url: https://reveal-help.verizonconnect.com/hc/en-us/sections/5491620930451-API-integrations
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fim.us.fleetmatics.com
- group: start
  title: ''
  type: SignUp
  url: https://www.verizonconnect.com/services/api-integration/
- group: commercial
  href: https://artifacts.apis.io/verizon-connect/plans/verizon-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verizon-connect-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.verizonconnect.com/solutions/gps-fleet-tracking-software/#fleetmatics
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reveal-help.verizonconnect.com/hc/en-us/articles/10933751995539-Developer-portal-overview
- group: docs
  title: ''
  type: APIReference
  url: https://fim.us.fleetmatics.com/apis
created: '2026-07-04'
description: Verizon Connect is the fleet management, telematics, and GPS vehicle tracking business of Verizon (it grew out of Verizon's acquisitions of Fleetmatics and Telogis). Its Reveal platform exposes a documented suite of REST APIs and webhooks - the Reveal Integration Services / Fleetmatics Integration Manager (FIM) APIs - covering vehicles, drivers, GPS positions and history, trips (segments), driver status and safety, hours-of-service logbooks, geofences (places), groups, work orders, non-powered asset tracking, fleet inspections, and dash-cam video events. The API is not openly self-service - access is gated to Reveal customers and their approved integration partners, who request Integration Manager and Reveal REST credentials through the Reveal marketplace before they can call the documented endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/verizon-connect.png
layout: provider
modified: '2026-07-04'
name: Verizon Connect
nav: Providers
network: true
overview: 'Verizon Connect is listed with 18 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Telematics, GPS Tracking, Vehicle Tracking, and Fleet Tracking.


  Verizon Connect''s developer surface includes support, getting-started guide, documentation, signup flow, API reference, and 17 more developer resources.'
plans:
- name: Verizon Connect Plans Pricing
  plan_count: 3
  slug: verizon-connect-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Verizon Connect Rate Limits
  slug: verizon-connect-rate-limits
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.67
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 48.8
    discoverability: 80.4
    operational_transparency: 4.8
  previous_composite: 23.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/verizon-connect/verizon-connect-2026-09-02T165732.png
security:
- kind: domain-security
  name: Verizon Connect Domain Security
  slug: verizon-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verizon-connect
tags:
- Fleet Management
- Telematics
- GPS Tracking
- Vehicle Tracking
- Fleet Tracking
- Verizon
- Fleetmatics
- Logistics
website: https://www.verizonconnect.com
---
