---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: <p>With our Alert subscription APIs, you can manage the alerts effectively on a platform</p>
  name: LocoNav Alert Subscriptions API
  slug: loconav-alert-subscriptions-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Alerts API from LocoNav — 2 operation(s) for alerts.
  name: LocoNav Alerts API
  slug: loconav-alerts-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Alerts Subscriptions API from LocoNav — 1 operation(s) for alerts subscriptions.
  name: LocoNav Alerts Subscriptions API
  slug: loconav-alerts-subscriptions-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: <p>Efficient driver management is essential for the optimal operation of a fleet.</p> <p>Leveraging the capabilities of LocoNav REST APIs, fleet managers can seamlessly create, update, and retrieve de
  name: LocoNav Drivers API
  slug: loconav-drivers-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Mobilization API from LocoNav — 2 operation(s) for mobilization.
  name: LocoNav Mobilization API
  slug: loconav-mobilization-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: <p>A geofence is a virtual boundary, often a <strong>rectangular bounding box</strong>, created using mapping software with specified latitude and longitude coordinates. Integrated with fleet manageme
  name: LocoNav Polygon (Geofence) API
  slug: loconav-polygon-geofence-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Trips API from LocoNav — 3 operation(s) for trips.
  name: LocoNav Trips API
  slug: loconav-trips-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Users API from LocoNav — 1 operation(s) for users.
  name: LocoNav Users API
  slug: loconav-users-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: <p>Loconav's Vehicle APIs offer developers a powerful toolkit for real-time fleet management. The Fetch Vehicle Details API provides comprehensive vehicle insights, while the Last Known Stats API deli
  name: LocoNav Vehicles API
  slug: loconav-vehicles-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: <p>Thes APIs allows you to access telematics data for vehicles, enabling you to retrieve real-time information and history about their status, location, and various sensor readings.</p>
  name: LocoNav Vehicles / Telematics API
  slug: loconav-vehicles-telematics-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Video Telematics VT / Live Stream API from LocoNav — 3 operation(s) for video telematics vt / live stream.
  name: LocoNav Video Telematics VT / Live Stream API
  slug: loconav-video-telematics-vt-live-stream-api
- baseURL: https://api.a.loconav.com/integration/api/v1
  baseurl_source: declared
  description: The Video Telematics VT / Videos API from LocoNav — 2 operation(s) for video telematics vt / videos.
  name: LocoNav Video Telematics VT / Videos API
  slug: loconav-video-telematics-vt-videos-api
artifact_total: 33
asyncapis:
- description: AsyncAPI description of LocoNav alert and live-location webhooks derived from the published Postman webhook examples. LocoNav POSTs these events to a partner-registered receiver URL.
  name: LocoNav Webhooks
  slug: loconav-webhooks-asyncapi
- description: ''
  name: Loconav Webhooks
  slug: loconav-webhooks
collections:
- collection_type: open
  name: LocoNav Integration Alert Subscriptions API
  slug: open-loconav-alert-subscriptions-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Alerts API
  slug: open-loconav-alerts-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Alerts Subscriptions API
  slug: open-loconav-alerts-subscriptions-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Drivers API
  slug: open-loconav-drivers-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Mobilization API
  slug: open-loconav-mobilization-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Polygon (Geofence) API
  slug: open-loconav-polygon-geofence-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Trips API
  slug: open-loconav-trips-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Users API
  slug: open-loconav-users-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Vehicles API
  slug: open-loconav-vehicles-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Vehicles / Telematics API
  slug: open-loconav-vehicles-telematics-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Video Telematics VT / Live Stream API
  slug: open-loconav-video-telematics-vt-live-stream-api
- collection_type: open
  name: LocoNav Integration Alert Subscriptions Video Telematics VT / Videos API
  slug: open-loconav-video-telematics-vt-videos-api
common:
- group: operate
  href: https://artifacts.apis.io/loconav/rate-limits/loconav-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loconav-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/loconav/capabilities/loconav-capability-edges.yml
  title: LocoNav Business Capability Map
  type: CapabilityMap
  url: capabilities/loconav-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/loconav/overlays/loconav-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loconav-integration-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.loconav.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.loconav.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.loconav.com/
- group: company
  title: ''
  type: Website
  url: https://loconav.com/
- group: start
  title: ''
  type: SignUp
  url: https://loconav.com/contact-us
- group: operate
  title: ''
  type: Support
  url: https://loconav.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://loconav.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loconav.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loconav.com/privacypolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/loconav-tech
- group: auth
  title: ''
  type: Compliance
  url: https://loconav.com/blog/loconav-gets-iso-27001-2013-certified/
- group: auth
  href: https://artifacts.apis.io/loconav/authentication/loconav-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loconav-authentication.yml
- group: design
  href: https://artifacts.apis.io/loconav/conventions/loconav-conventions.yml
  title: ''
  type: Conventions
  url: conventions/loconav-conventions.yml
- group: design
  href: https://artifacts.apis.io/loconav/lifecycle/loconav-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/loconav-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/loconav/conformance/loconav-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loconav-conformance.yml
- group: auth
  href: https://artifacts.apis.io/loconav/security/loconav-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loconav-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/loconav/mcp/loconav-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/loconav-mcp.yml
- group: agent
  href: https://artifacts.apis.io/loconav/llms/loconav-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loconav-llms.txt
- group: agent
  href: https://artifacts.apis.io/loconav/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/loconav/postman/loconav-postman-collection.json
  title: ''
  type: Postman
  url: postman/loconav-postman-collection.json
- group: design
  href: https://artifacts.apis.io/loconav/asyncapi/loconav-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/loconav-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/loconav/asyncapi/loconav-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/loconav-webhooks-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/loconav/terms/loconav-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/loconav-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/loconav/privacy/loconav-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/loconav-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/loconav/eligibility/loconav-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/loconav-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/loconav/data-license/loconav-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/loconav-data-license.yml
created: '2026-07-17'
description: 'LocoNav is an AI- and IoT-powered GPS vehicle tracking and smart fleet management platform used across 50+ countries, integrating 2,200+ device and sensor types to track vehicles and assets in real time. Its LocoNav Integration API exposes REST endpoints and webhooks for fleet telematics: telematics data (sensor readings, GPS location, distance, timelines, video and live streams), CRUD management of drivers, vehicles, trips, geofence polygons and users, driver-vehicle assignment, vehicle scorecards, immobilization, live share links, and alert subscriptions. Real-time alert and live-location webhooks push events such as overspeed, harsh braking/acceleration, geofence, fatigue, crash, fuel-theft, anti-theft and device-offline. Authentication is a user-level token in the User-Authentication header; all listing endpoints are paginated and time parameters use epoch seconds.'
image: https://loconav.com/marketing_pages/assets/images/loconav-logo.png
layout: provider
modified: '2026-07-20'
name: LocoNav
nav: Providers
network: true
overview: 'LocoNav publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alert Subscriptions API, Alerts API, Alerts Subscriptions API, and 9 more. Tagged areas include Company, Fleet Management, Telematics, GPS Tracking, and Vehicle Tracking.


  The LocoNav catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  LocoNav''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, and 23 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 1
  name: LocoNav Rate Limits
  slug: loconav-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: LocoNav API Rules
  rule_count: 54
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 5
  slug: loconav-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.15
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 58.7
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 49.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/loconav/loconav-2026-07-25T225438.png
security:
- kind: authentication
  name: LocoNav Authentication
  slug: loconav-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LocoNav Domain Security
  slug: loconav-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: Set up geofences and subscribe to alerts
  slug: loconav-geofence-alerts
  url: https://artifacts.apis.io/loconav/skills/loconav-geofence-alerts.md
- name: Manage drivers and vehicle assignment
  slug: loconav-manage-drivers
  url: https://artifacts.apis.io/loconav/skills/loconav-manage-drivers.md
- name: Track a vehicle and its telematics
  slug: loconav-track-vehicle
  url: https://artifacts.apis.io/loconav/skills/loconav-track-vehicle.md
slug: loconav
tags:
- Company
- Fleet Management
- Telematics
- GPS Tracking
- Vehicle Tracking
- Transportation
- Logistics
- IoT
- Video Telematics
- Webhook
website: https://loconav.com/
---
