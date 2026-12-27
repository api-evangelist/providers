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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: Sensibo Agentic Access
  operation_count: 19
  slug: sensibo-agentic-access
  summary_line: 19 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Read and command the air conditioner state.
  name: Sensibo AC States API
  phrasing_intents:
  - id: getAcStates
    intent: List recent AC states for a pod
    question: What has my air conditioner been doing recently?
  - id: setAcState
    intent: Set a complete AC state
    question: How do I turn on the AC and set its mode and temperature?
  - id: patchAcStateProperty
    intent: Change one AC state property
    question: Can I turn the AC on without resending the whole state?
  phrasing_ops: 3
  slug: sensibo-ac-states-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Smart-mode automation driven by temperature and humidity thresholds.
  name: Sensibo Climate React API
  phrasing_intents:
  - id: getClimateReact
    intent: Get a pod's Climate React settings
    question: What temperature thresholds and AC states does Climate React use on my pod?
  - id: toggleClimateReact
    intent: Turn Climate React on or off
    question: How do I switch Climate React on or off for a pod?
  - id: setClimateReact
    intent: Set Climate React thresholds and states
    question: How do I make Climate React turn on the AC when the temperature goes above a set point?
  phrasing_ops: 3
  slug: sensibo-climate-react-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Individual device (pod) detail and status.
  name: Sensibo Devices API
  phrasing_intents:
  - id: getPod
    intent: Get a Sensibo device's full details
    question: What model, room and connection status does a specific pod have?
  phrasing_ops: 1
  slug: sensibo-devices-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Time-series measurements and the device event log.
  name: Sensibo Historical Data API
  phrasing_intents:
  - id: getHistoricalMeasurements
    intent: Get temperature and humidity history for a pod
    question: How do I pull temperature and humidity history from my air quality pod?
  - id: getEvents
    intent: Read the event log of a pod
    question: What state changes and alerts has my pod recorded?
  phrasing_ops: 2
  slug: sensibo-historical-data-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Latest temperature, humidity, and air quality readings.
  name: Sensibo Measurements API
  phrasing_intents:
  - id: getMeasurements
    intent: Get the latest sensor readings for a pod
    question: What is the current temperature, humidity and air quality on my Sensibo pod?
  phrasing_ops: 1
  slug: sensibo-measurements-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Recurring day-and-time AC state schedules.
  name: Sensibo Schedules API
  phrasing_intents:
  - id: listSchedules
    intent: List a pod's recurring schedules
    question: What recurring schedules are set up on my air conditioner pod?
  - id: createSchedule
    intent: Create a recurring schedule for a pod
    question: How do I have my air conditioner turn on at a set time every weekday?
  - id: getSchedule
    intent: Get one schedule on a pod
    question: What time and AC state does a particular schedule on my pod use?
  - id: toggleSchedule
    intent: Enable or disable a pod schedule
    question: How do I temporarily turn off a recurring schedule on my air conditioner?
  - id: deleteSchedule
    intent: Delete a pod schedule
    question: How do I remove a recurring schedule from my air conditioner?
  phrasing_ops: 5
  slug: sensibo-schedules-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: One-shot countdown timers that apply an AC state.
  name: Sensibo Timers API
  phrasing_intents:
  - id: getTimer
    intent: Get a pod's active timer
    question: Is there a countdown timer running on my air conditioner right now?
  - id: setTimer
    intent: Set a countdown timer on a pod
    question: How do I have my air conditioner turn on automatically in a set number of minutes?
  - id: deleteTimer
    intent: Clear a pod's active timer
    question: How do I cancel the countdown timer on my air conditioner?
  phrasing_ops: 3
  slug: sensibo-timers-api
- baseURL: https://home.sensibo.com/api/v2
  baseurl_source: declared
  description: Account-level access to the devices enrolled on a Sensibo account.
  name: Sensibo Users API
  phrasing_intents:
  - id: listPods
    intent: List the smart AC devices on my account
    question: Which air conditioners and air quality pods are enrolled on my Sensibo account?
  phrasing_ops: 1
  slug: sensibo-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Sensibo AC States API
  slug: open-sensibo-ac-states-api
- collection_type: open
  name: Sensibo AC States Climate React API
  slug: open-sensibo-climate-react-api
- collection_type: open
  name: Sensibo AC States Devices API
  slug: open-sensibo-devices-api
- collection_type: open
  name: Sensibo AC States Historical Data API
  slug: open-sensibo-historical-data-api
- collection_type: open
  name: Sensibo AC States Measurements API
  slug: open-sensibo-measurements-api
- collection_type: open
  name: Sensibo AC States Schedules API
  slug: open-sensibo-schedules-api
- collection_type: open
  name: Sensibo AC States Timers API
  slug: open-sensibo-timers-api
- collection_type: open
  name: Sensibo AC States Users API
  slug: open-sensibo-users-api
- collection_type: open
  name: Sensibo API
  slug: open-sensibo
common:
- group: other
  href: https://artifacts.apis.io/sensibo/capabilities/sensibo-capability-edges.yml
  title: Sensibo Business Capability Map
  type: CapabilityMap
  url: capabilities/sensibo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sensibo/agentic-access/sensibo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sensibo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sensibo/security/sensibo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensibo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sensibo/authentication/sensibo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sensibo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sensibo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sensibo
- group: company
  title: ''
  type: Website
  url: https://sensibo.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.sensibo.com/api/
- group: commercial
  href: https://artifacts.apis.io/sensibo/plans/sensibo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sensibo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sensibo/rate-limits/sensibo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sensibo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sensibo/finops/sensibo-finops.yml
  title: ''
  type: FinOps
  url: finops/sensibo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sensibo.com/blogs/articles.atom
created: '2026-07-03'
description: Sensibo builds smart air conditioning controllers and indoor air quality monitors (Sensibo Sky, Air, Air Pro, and Elements) that add app, voice, and API control to existing mini-split, window, and portable AC and heat-pump units. The Sensibo REST API (base https://home.sensibo.com/api/v2) gives developers full control over enrolled devices ("pods") - reading temperature, humidity, and air quality measurements, getting and setting the AC state (power, mode, target temperature, fan, swing), configuring the Climate React smart automation, and managing schedules and timers. Authentication is a per-account API key passed as an apiKey query parameter, generated from home.sensibo.com/me/api. OAuth2 is available for commercial integrations.
finops:
- has_sources: true
  method: generated
  name: Sensibo Finops
  primary_unit: ''
  service_category: Smart Home and IoT
  slug: sensibo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sensibo.png
layout: provider
modified: '2026-07-03'
name: Sensibo
nav: Providers
network: true
overview: 'Sensibo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AC States API, Climate React API, Devices API, and 5 more. Tagged areas include Smart Home, IoT, Air Conditioning, HVAC, and Air Quality.


  The Sensibo catalog on APIs.io includes 1 Spectral governance ruleset.


  Sensibo''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Sensibo Plans Pricing
  plan_count: 3
  slug: sensibo-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: Sensibo Rate Limits
  slug: sensibo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Sensibo API Rules
  rule_count: 73
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 1
  slug: sensibo-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.92
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sensibo/sensibo-2026-09-02T154910.png
security:
- kind: authentication
  name: Sensibo Authentication
  slug: sensibo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sensibo Domain Security
  slug: sensibo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sensibo
tags:
- Smart Home
- IoT
- Air Conditioning
- HVAC
- Air Quality
- Climate Control
- Connected Devices
website: https://sensibo.com
---
