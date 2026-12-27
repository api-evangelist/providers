---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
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
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Ford Agentic Access
  operation_count: 18
  slug: ford-agentic-access
  summary_line: 18 operations · 10 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: FordConnect allows to send vehicle commands (e.g., lock, unlock, etc.) and request vehicle information (e.g., fuel range, tire pressure, etc.) to Ford and Lincoln vehicles.
  name: FordConnect
  slug: fordconnect
- description: With this API, authorized external parties can retrieve WLTP values based on a specific vehicle configuration.
  name: Ford WLTP Emissions
  slug: ford-wltp-emissions
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The Charging API from Ford — 4 operation(s) for charging.
  name: Ford Charging API
  phrasing_intents:
  - id: postApiFordconnectVehiclesV1ByVehicleIdStartCharge
    intent: Start charging an EV
    question: How do I start charging my electric vehicle remotely?
  - id: postApiFordconnectVehiclesV1ByVehicleIdStopCharge
    intent: Stop charging an EV
    question: How do I stop charging my electric car?
  - id: getApiFordconnectVehiclesV1ByVehicleIdChargeSchedules
    intent: Get an EV's charge schedule
    question: What charge schedules are set for my electric vehicle?
  - id: getApiFordconnectVehiclesV1ByVehicleIdDepartureTimes
    intent: Get an EV's departure times
    question: What departure times are configured for my electric vehicle?
  phrasing_ops: 4
  slug: ford-charging-api
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The Commands API from Ford — 7 operation(s) for commands.
  name: Ford Commands API
  phrasing_intents:
  - id: postApiFordconnectVehiclesV1ByVehicleIdLock
    intent: Lock the vehicle doors
    question: How do I lock my Ford remotely?
  - id: getApiFordconnectVehiclesV1ByVehicleIdLockByCommandId
    intent: Check a lock command's status
    question: Has my lock command been processed?
  - id: postApiFordconnectVehiclesV1ByVehicleIdUnlock
    intent: Unlock the vehicle doors
    question: How do I unlock my Ford remotely?
  - id: getApiFordconnectVehiclesV1ByVehicleIdUnlockByCommandId
    intent: Check an unlock command's status
    question: Has my unlock command been processed?
  - id: postApiFordconnectVehiclesV1ByVehicleIdStartEngine
    intent: Remote start the engine
    question: How do I start my Ford's engine remotely?
  - id: postApiFordconnectVehiclesV1ByVehicleIdStopEngine
    intent: Remote stop the engine
    question: How do I stop the remote engine from running?
  - id: postApiFordconnectVehiclesV1ByVehicleIdWake
    intent: Wake the vehicle from sleep
    question: How do I wake a Ford that's in sleep mode?
  phrasing_ops: 7
  slug: ford-commands-api
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The Images API from Ford — 2 operation(s) for images.
  name: Ford Images API
  phrasing_intents:
  - id: getApiFordconnectVehiclesV1ByVehicleIdImagesThumbnail
    intent: Get a vehicle's thumbnail image
    question: Can I get a small thumbnail of my vehicle's image?
  - id: getApiFordconnectVehiclesV1ByVehicleIdImagesFull
    intent: Get a vehicle's full image
    question: Can I download the full-size image of my vehicle?
  phrasing_ops: 2
  slug: ford-images-api
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The Status API from Ford — 2 operation(s) for status.
  name: Ford Status API
  phrasing_intents:
  - id: postApiFordconnectVehiclesV1ByVehicleIdStatus
    intent: Request a fresh vehicle status snapshot
    question: How do I get the latest status of a vehicle, like fuel and battery?
  - id: postApiFordconnectVehiclesV1ByVehicleIdLocation
    intent: Request a vehicle's location
    question: How do I get the current location of a vehicle?
  phrasing_ops: 2
  slug: ford-status-api
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The Vehicles API from Ford — 2 operation(s) for vehicles.
  name: Ford Vehicles API
  phrasing_intents:
  - id: getApiFordconnectVehiclesV1
    intent: List vehicles enrolled with my account
    question: Which vehicles are enrolled with my FordPass account?
  - id: getApiFordconnectVehiclesV1ByVehicleId
    intent: Get a vehicle's information
    question: How do I get the VIN and model of one specific vehicle?
  phrasing_ops: 2
  slug: ford-vehicles-api
- baseURL: https://api.mps.ford.com
  baseurl_source: declared
  description: The OAuth API from Ford — 1 operation(s) for oauth.
  name: Ford O Auth API
  phrasing_intents:
  - id: postOauth2V20Token
    intent: Exchange an authorization code for a token
    question: How do I turn an authorization code into an access token?
  phrasing_ops: 1
  slug: ford-oauth-api
artifact_total: 24
collections:
- collection_type: open
  name: FordConnect Charging API
  slug: open-ford-charging-api
- collection_type: open
  name: FordConnect Charging Commands API
  slug: open-ford-commands-api
- collection_type: open
  name: FordConnect Charging Images API
  slug: open-ford-images-api
- collection_type: open
  name: FordConnect Charging OAuth API
  slug: open-ford-oauth-api
- collection_type: open
  name: FordConnect Charging Status API
  slug: open-ford-status-api
- collection_type: open
  name: FordConnect Charging Vehicles API
  slug: open-ford-vehicles-api
- collection_type: open
  name: FordConnect API
  slug: open-ford
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ford.com/blog/
- group: other
  href: https://artifacts.apis.io/ford/capabilities/ford-capability-edges.yml
  title: Ford Business Capability Map
  type: CapabilityMap
  url: capabilities/ford-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ford/agentic-access/ford-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ford-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ford/security/ford-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ford-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ford/authentication/ford-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ford-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ford/scopes/ford-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ford-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ford
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ford-motor-company
- group: start
  title: ''
  type: Portal
  url: https://developer.ford.com/
- group: start
  title: ''
  type: Portal
  url: https://developerportal.ford.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ford.com/help/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ford.com/help/privacy/
- group: company
  title: ''
  type: Website
  url: https://www.ford.com/
- group: agent
  href: https://artifacts.apis.io/ford/well-known/ford-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ford-well-known.yml
- group: design
  href: https://artifacts.apis.io/ford/vocabulary/ford-data-dictionary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ford-data-dictionary.yml
- group: design
  href: https://artifacts.apis.io/ford/lifecycle/ford-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ford-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ford/conformance/ford-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ford-conformance.yml
- group: design
  href: https://artifacts.apis.io/ford/conventions/ford-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ford-conventions.yml
- group: build
  href: https://artifacts.apis.io/ford/packages/ford-packages.yml
  title: ''
  type: Packages
  url: packages/ford-packages.yml
- group: agent
  href: https://artifacts.apis.io/ford/llms/ford-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ford-llms.txt
- group: auth
  href: https://artifacts.apis.io/ford/security/ford-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ford-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ford/security/ford-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ford-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ford/plans/ford-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ford-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ford/rate-limits/ford-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ford-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ford/finops/ford-finops.yml
  title: ''
  type: FinOps
  url: finops/ford-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ford.com/apis
- group: operate
  title: ''
  type: Support
  url: https://developer.ford.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://developer.ford.com/my-developer-account/my-dashboard
created: '2025-02-25'
description: 'Ford Motor Company is a multinational automotive manufacturer that designs, builds and sells cars, trucks, SUVs and commercial vehicles, and operates a partner-facing API program through the Ford Developer Marketplace at developer.ford.com. The flagship surface is FordConnect, which lets an approved application read connected-vehicle data and issue vehicle commands to enrolled Ford and Lincoln vehicles, with the vehicle owner''s consent captured as fourteen named data categories in the FordPass account-linking flow. Ford also publishes a WLTP emissions lookup for authorized parties. Access is partner-gated rather than self-serve: applications are registered in a Ford developer account and issued a client id plus two rotating secrets. Ford publishes no OpenAPI, pricing, rate limits, changelog or status page on any surface reachable without signing in.'
finops:
- has_sources: true
  method: generated
  name: Ford Finops
  primary_unit: ''
  service_category: Connected Vehicle / Mobility
  slug: ford-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ford.png
layout: provider
modified: '2026-10-06'
name: Ford
nav: Providers
network: true
overview: 'Ford publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Charging API, Commands API, Images API, and 5 more. Tagged areas include Automobiles, Cars, Vehicles, Connected Vehicles, and Automotive.


  The Ford catalog on APIs.io includes 1 Spectral governance ruleset.


  Ford''s developer surface includes engineering blog, authentication, developer portal, documentation, support, and 23 more developer resources.'
plans:
- name: Ford Plans Pricing
  plan_count: 0
  slug: ford-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Ford Rate Limits
  slug: ford-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Ford API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: ford-rules
scopes:
- name: Ford Scopes
  scope_count: 14
  slug: ford-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 13.2
      score: 27.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.53
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 5.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 47.0
    contract_quality: 14.3
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 27.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ford/ford-2026-06-20T181414.png
security:
- kind: authentication
  name: Ford Authentication
  slug: ford-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Ford Domain Security
  slug: ford-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ford Vulnerability Disclosure
  slug: ford-vulnerability-disclosure
  summary_line: Hackerone
slug: ford
tags:
- Automobiles
- Cars
- Vehicles
- Connected Vehicles
- Automotive
- Telematics
- Electric Vehicles
- Fleet Management
- Vehicle Data
- Vehicle Health
- Remote Commands
- OEM
- Mobility
- Ford Pro
- Ford Connect
- Blue Cruise
- EV Charging
- Phone As A Key
- Sync
website: https://www.ford.com/
---
