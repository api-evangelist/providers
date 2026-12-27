---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: TRONITY Agentic Access
  operation_count: 21
  slug: tronity-agentic-access
  summary_line: 21 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Authentication API from TRONITY — 1 operation(s) for authentication.
  name: TRONITY Authentication API
  phrasing_intents:
  - id: authControllerAuthentication
    intent: Get an OAuth2 access token
    question: How do I get a bearer token to call the TRONITY API?
  phrasing_ops: 1
  slug: tronity-authentication-api
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Charging & Battery API from TRONITY — 3 operation(s) for charging & battery.
  name: TRONITY Charging & Battery API
  phrasing_intents:
  - id: vehicleControllerBattery
    intent: Read a vehicle's battery state of charge
    question: What is the battery charge level of my vehicle right now?
  - id: vehicleControllerCharge
    intent: Check whether a vehicle is charging
    question: Is my vehicle currently plugged in and charging?
  - id: getManyCharges
    intent: List a vehicle's charge history
    question: What has been the charge history of my vehicle over time?
  phrasing_ops: 3
  slug: tronity-charging-battery-api
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Commands API from TRONITY — 3 operation(s) for commands.
  name: TRONITY Commands API
  phrasing_intents:
  - id: vehicleControllerChargeStart
    intent: Start charging a vehicle
    question: How do I start charging an electric car remotely?
  - id: vehicleControllerChargeStop
    intent: Stop charging a vehicle
    question: How do I stop charging an EV?
  - id: vehicleControllerWakeUp
    intent: Wake up a parked car
    question: How do I wake up a car that is asleep?
  phrasing_ops: 3
  slug: tronity-commands-api
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Vehicle Data API from TRONITY — 7 operation(s) for vehicle data.
  name: TRONITY Vehicle Data API
  phrasing_intents:
  - id: vehicleControllerOdometer
    intent: Get a vehicle's odometer reading
    question: How many miles has a vehicle driven?
  - id: vehicleControllerLocation
    intent: Get a vehicle's last known location
    question: Where is a vehicle parked right now?
  - id: vehicleControllerBulk
    intent: Get a vehicle's combined state
    question: Can I get a car's VIN, odometer, range and battery in one call?
  - id: getManyRecords
    intent: List a vehicle's records
    question: What records are stored for a vehicle?
  - id: getManyTrips
    intent: List a vehicle's trips
    question: What trips has a vehicle taken?
  - id: getManyIdles
    intent: List a vehicle's idles
    question: When did a vehicle idle?
  - id: getManySleeps
    intent: List a vehicle's sleep events
    question: When did a vehicle go to sleep?
  phrasing_ops: 7
  slug: tronity-vehicle-data-api
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Vehicles API from TRONITY — 3 operation(s) for vehicles.
  name: TRONITY Vehicles API
  phrasing_intents:
  - id: getManyVehicles
    intent: List vehicles in the fleet
    question: Which vehicles are available to my app?
  - id: getOneVehicle
    intent: Get one vehicle
    question: How do I look up a single vehicle by ID?
  - id: deleteOneVehicle
    intent: Delete a vehicle
    question: Can I remove a vehicle from my fleet?
  - id: vehicleControllerVin
    intent: Get a vehicle's VIN
    question: How do I read the VIN from a vehicle?
  phrasing_ops: 4
  slug: tronity-vehicles-api
- baseURL: https://api.tronity.tech
  baseurl_source: declared
  description: The Webhooks API from TRONITY — 2 operation(s) for webhooks.
  name: TRONITY Webhooks API
  phrasing_intents:
  - id: getManyWebhooks
    intent: List an app's webhooks
    question: Which webhooks are registered for my app?
  - id: createWebhook
    intent: Register a webhook URL
    question: How do I get webhook notifications sent to my own endpoint?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop webhook notifications by removing a webhook?
  phrasing_ops: 3
  slug: tronity-webhooks-api
artifact_total: 21
collections:
- collection_type: open
  name: TRONITY Platform Authentication API
  slug: open-tronity-authentication-api
- collection_type: open
  name: TRONITY Platform Authentication Charging & Battery API
  slug: open-tronity-charging-battery-api
- collection_type: open
  name: TRONITY Platform Authentication Commands API
  slug: open-tronity-commands-api
- collection_type: open
  name: TRONITY Platform Authentication Vehicle Data API
  slug: open-tronity-vehicle-data-api
- collection_type: open
  name: TRONITY Platform Authentication Vehicles API
  slug: open-tronity-vehicles-api
- collection_type: open
  name: TRONITY Platform Authentication Webhooks API
  slug: open-tronity-webhooks-api
- collection_type: open
  name: TRONITY Platform API
  slug: open-tronity
common:
- group: other
  href: https://artifacts.apis.io/tronity/capabilities/tronity-capability-edges.yml
  title: TRONITY Business Capability Map
  type: CapabilityMap
  url: capabilities/tronity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tronity/agentic-access/tronity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tronity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tronity/security/tronity-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tronity-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tronity/security/tronity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tronity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tronity/authentication/tronity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tronity-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tronity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tronity
- group: company
  title: ''
  type: Website
  url: https://www.tronity.tech
- group: docs
  title: ''
  type: Documentation
  url: https://app.tronity.tech/docs
- group: commercial
  href: https://artifacts.apis.io/tronity/plans/tronity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tronity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tronity/rate-limits/tronity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tronity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tronity/finops/tronity-finops.yml
  title: ''
  type: FinOps
  url: finops/tronity-finops.yml
created: '2026-06-21'
description: TRONITY is a connected-car platform that aggregates electric vehicle and fleet telematics across 20-plus OEM brands into one normalized REST API. The TRONITY Platform API exposes vehicle data - battery state of charge, range, odometer, location, charging sessions and trips - plus remote commands (start/stop charging, wake-up) and webhooks, secured with OAuth2.
finops:
- has_sources: true
  method: generated
  name: TRONITY Finops
  primary_unit: ''
  service_category: Connected Vehicle and Telematics
  slug: tronity-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tronity.png
layout: provider
modified: '2026-06-21'
name: TRONITY
nav: Providers
network: true
overview: 'TRONITY publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Authentication API, Charging & Battery API, Commands API, and 3 more. Tagged areas include Connected Vehicles, Electric Vehicles, Telematics, Fleet Management, and Vehicle Data.


  The TRONITY catalog on APIs.io includes 1 Spectral governance ruleset.


  TRONITY''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: TRONITY Plans Pricing
  plan_count: 5
  slug: tronity-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: TRONITY Rate Limits
  slug: tronity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: TRONITY API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: tronity-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 48.8
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tronity/tronity-2026-09-02T164310.png
security:
- kind: authentication
  name: TRONITY Authentication
  slug: tronity-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TRONITY Domain Security
  slug: tronity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TRONITY Vulnerability Disclosure
  slug: tronity-vulnerability-disclosure
  summary_line: no policy recorded
slug: tronity
tags:
- Connected Vehicles
- Electric Vehicles
- Telematics
- Fleet Management
- Vehicle Data
website: https://www.tronity.tech
---
