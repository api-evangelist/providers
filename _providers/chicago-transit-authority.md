---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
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
  name: Chicago Transit Authority Agentic Access
  operation_count: 11
  slug: chicago-transit-authority-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- description: The Customer Alerts API delivers real-time service status, planned outages, and disruption information for CTA bus and rail services. It provides both a route-level status feed and per-route or per-st
  name: CTA Customer Alerts API
  slug: customer-alerts-api
- description: CTA publishes a GTFS (General Transit Feed Specification) schedule feed covering the physical layout, stop locations, and static schedules for the entire CTA bus and L train system. The feed is a down
  name: CTA GTFS Schedule Feed
  slug: gtfs-feed
- baseURL: http://lapi.transitchicago.com/api/1.0
  baseurl_source: declared
  description: Train arrival prediction operations
  name: Chicago Transit Authority Arrivals API
  slug: chicago-transit-authority-arrivals-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The Bulletins API from Chicago Transit Authority — 1 operation(s) for bulletins.
  name: Chicago Transit Authority Bulletins API
  slug: chicago-transit-authority-bulletins-api
- baseURL: http://lapi.transitchicago.com/api/1.0
  baseurl_source: declared
  description: Follow an individual train run
  name: Chicago Transit Authority Follow API
  slug: chicago-transit-authority-follow-api
- baseURL: http://lapi.transitchicago.com/api/1.0
  baseurl_source: declared
  description: Train geolocation operations
  name: Chicago Transit Authority Locations API
  slug: chicago-transit-authority-locations-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The Predictions API from Chicago Transit Authority — 1 operation(s) for predictions.
  name: Chicago Transit Authority Predictions API
  slug: chicago-transit-authority-predictions-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The Routes API from Chicago Transit Authority — 3 operation(s) for routes.
  name: Chicago Transit Authority Routes API
  slug: chicago-transit-authority-routes-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The Stops API from Chicago Transit Authority — 1 operation(s) for stops.
  name: Chicago Transit Authority Stops API
  slug: chicago-transit-authority-stops-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The System API from Chicago Transit Authority — 1 operation(s) for system.
  name: Chicago Transit Authority System API
  slug: chicago-transit-authority-system-api
- baseURL: http://www.ctabustracker.com/bustime/api/v2
  baseurl_source: contract
  description: The Vehicles API from Chicago Transit Authority — 1 operation(s) for vehicles.
  name: Chicago Transit Authority Vehicles API
  slug: chicago-transit-authority-vehicles-api
artifact_total: 49
collections:
- collection_type: open
  name: CTA Bus Tracker Arrivals API
  slug: open-chicago-transit-authority-arrivals-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Bulletins API
  slug: open-chicago-transit-authority-bulletins-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Follow API
  slug: open-chicago-transit-authority-follow-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Locations API
  slug: open-chicago-transit-authority-locations-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Predictions API
  slug: open-chicago-transit-authority-predictions-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Routes API
  slug: open-chicago-transit-authority-routes-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Stops API
  slug: open-chicago-transit-authority-stops-api
- collection_type: open
  name: CTA Bus Tracker Arrivals System API
  slug: open-chicago-transit-authority-system-api
- collection_type: open
  name: CTA Bus Tracker Arrivals Vehicles API
  slug: open-chicago-transit-authority-vehicles-api
- collection_type: open
  name: CTA Bus Tracker API
  slug: open-cta-bus-tracker
- collection_type: open
  name: CTA Train Tracker API
  slug: open-cta-train-tracker
common:
- group: commercial
  href: https://artifacts.apis.io/chicago-transit-authority/plans/chicago-transit-authority-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chicago-transit-authority-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chicago-transit-authority/rate-limits/chicago-transit-authority-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chicago-transit-authority-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chicago-transit-authority/finops/chicago-transit-authority-finops.yml
  title: ''
  type: FinOps
  url: finops/chicago-transit-authority-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.transitchicago.com/updates/
- group: agent
  href: https://artifacts.apis.io/chicago-transit-authority/agentic-access/chicago-transit-authority-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chicago-transit-authority-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chicago-transit-authority/security/chicago-transit-authority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chicago-transit-authority-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chicago-transit-authority/authentication/chicago-transit-authority-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chicago-transit-authority-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chicago-transit-authority
- group: company
  title: ''
  type: Website
  url: https://www.transitchicago.com/
- group: start
  title: CTA Developer Center
  type: Portal
  url: https://www.transitchicago.com/developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transitchicago.com/developers/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transitchicago.com/privacy/
- group: auth
  title: ''
  type: APIKeyApplication
  url: https://www.transitchicago.com/developers/traintrackerapply/
- group: start
  title: ''
  type: ChicagoDataPortal
  url: https://data.cityofchicago.org
- group: other
  title: ''
  type: SystemMap
  url: https://www.transitchicago.com/maps/
- group: company
  title: ''
  type: Newsroom
  url: https://www.transitchicago.com/news/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.transitchicago.com/contactus/
- group: design
  href: https://artifacts.apis.io/chicago-transit-authority/json-ld/chicago-transit-authority-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chicago-transit-authority-context.jsonld
- group: design
  href: https://artifacts.apis.io/chicago-transit-authority/spectral/chicago-transit-authority-spectral.yml
  title: ''
  type: Spectral
  url: spectral/chicago-transit-authority-spectral.yml
- group: other
  title: Standards
  type: Standards
  url: ''
- group: commercial
  href: https://artifacts.apis.io/chicago-transit-authority/terms/chicago-transit-authority-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chicago-transit-authority-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chicago-transit-authority/privacy/chicago-transit-authority-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chicago-transit-authority-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chicago-transit-authority/eligibility/chicago-transit-authority-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chicago-transit-authority-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chicago-transit-authority/data-license/chicago-transit-authority-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chicago-transit-authority-data-license.yml
created: '2025-05-02'
description: The Chicago Transit Authority (CTA) is the public transit operator for the City of Chicago and 35 surrounding suburbs, operating the second largest public transit system in the United States with bus and rapid-transit (L) train services. The CTA Developer Center publishes open transit data feeds and APIs for developers building rider-facing applications, including the Train Tracker API for real-time L-train arrivals, the Bus Tracker API for real-time bus arrivals and vehicle locations, the Customer Alerts API for service status and disruptions, and GTFS schedule data feeds for the entire CTA bus and rail network.
features:
- name: Real-Time Train Arrivals
- name: Real-Time Bus Arrivals
- name: Train Run Locations
- name: Bus Vehicle Locations
- name: Route and Stop Directories
- name: Customer Alerts and Service Status
- name: Planned Outage Notifications
- name: GTFS Static Schedule Feed
- name: API Key Issuance
- name: Open Chicago Transit Data
finops:
- has_sources: false
  method: generated
  name: Chicago Transit Authority Finops
  primary_unit: request
  service_category: API
  slug: chicago-transit-authority-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chicago-transit-authority.png
jsonld:
- class_count: 0
  name: Chicago Transit Authority Context
  property_count: 4
  slug: chicago-transit-authority-context
layout: provider
modified: '2026-10-06'
name: Chicago Transit Authority
nav: Providers
network: true
overview: 'Chicago Transit Authority publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Arrivals API, Bulletins API, Follow API, and 8 more. Tagged areas include Bus, Bus Tracker, Chicago, CTA, and Customer Alerts.


  The Chicago Transit Authority catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chicago Transit Authority''s developer surface includes engineering blog, authentication, developer portal, and 20 more developer resources.'
plans:
- name: Chicago Transit Authority Plans Pricing
  plan_count: 3
  slug: chicago-transit-authority-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Chicago Transit Authority Rate Limits
  slug: chicago-transit-authority-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Chicago Transit Authority API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: chicago-transit-authority-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 32.6
    discoverability: 67.9
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chicago-transit-authority/chicago-transit-authority-2026-06-20T174303.png
security:
- kind: authentication
  name: Chicago Transit Authority Authentication
  slug: chicago-transit-authority-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chicago Transit Authority Domain Security
  slug: chicago-transit-authority-domain-security
  summary_line: TLSv1.3 · HSTS
slug: chicago-transit-authority
tags:
- Bus
- Bus Tracker
- Chicago
- CTA
- Customer Alerts
- GTFS
- L Train
- Open Data
- Public Transit
- Real-Time
- Trains
- Train Tracker
- Transit
- Transportation
use_cases:
- name: Rider-Facing Mobile Apps
- name: Trip Planners and Routing
- name: Real-Time Arrival Displays
- name: Service Disruption Notifications
- name: Schedule Visualizations
- name: Accessibility Tooling
- name: Smart City Dashboards
- name: Multimodal Transit Apps
- name: Research and Open Data Analysis
website: https://www.transitchicago.com/
---
