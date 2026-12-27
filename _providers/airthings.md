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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Airthings Agentic Access
  operation_count: 39
  slug: airthings-agentic-access
  summary_line: 39 operations · 8 acting
api_count: 2
apis:
- baseURL: https://consumer-api.airthings.com/v1
  baseurl_source: contract
  description: The Accounts API from Airthings — 1 operation(s) for accounts.
  name: Airthings Accounts API
  phrasing_intents:
  - id: getAccountsIds
    intent: List accounts the user belongs to
    question: Which Airthings accounts does the current user have access to?
  phrasing_ops: 1
  slug: airthings-accounts-api
- baseURL: https://consumer-api.airthings.com/v1
  baseurl_source: contract
  description: The Device API from Airthings — 1 operation(s) for device.
  name: Airthings Device API
  phrasing_intents:
  - id: getDevices
    intent: List a user's connected air quality devices
    question: Which air quality monitors are connected to my account?
  phrasing_ops: 1
  slug: airthings-device-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Devices API from Airthings — 13 operation(s) for devices.
  name: Airthings Devices API
  phrasing_intents:
  - id: getV1Devices
    intent: List devices in an account
    question: Which air quality devices are in my account?
  - id: patchV1Devices
    intent: Rename devices
    question: How do I rename several devices at once?
  - id: patchV1DevicesLabels
    intent: Set labels on devices
    question: Can I label devices that have an active measuring segment?
  - id: getV1DevicesBySerialNumber
    intent: Get a device's details
    question: What model and serial number does a device have?
  - id: getV1DevicesBySerialNumberBattery
    intent: Get a device's battery history
    question: How has a device's battery voltage changed over time?
  - id: getV1DevicesBySerialNumberHourlyRadonSamples
    intent: Get hourly radon readings
    question: What were the hourly radon readings for a device?
  - id: getV1DevicesBySerialNumberLatestBattery
    intent: Get a device's latest battery reading
    question: What is the device's current battery voltage?
  - id: getV1DevicesBySerialNumberLatestSamples
    intent: Get a device's latest readings
    question: What are the latest radon, temperature and humidity readings from a device?
  phrasing_ops: 14
  slug: airthings-devices-api
- baseURL: https://consumer-api.airthings.com/v1
  baseurl_source: contract
  description: The Health API from Airthings — 1 operation(s) for health.
  name: Airthings Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API health
    question: Is the Airthings Health API up and responding?
  phrasing_ops: 1
  slug: airthings-health-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Locations API from Airthings — 4 operation(s) for locations.
  name: Airthings Locations API
  phrasing_intents:
  - id: getV1Locations
    intent: List locations in an account
    question: Which buildings and sites are in my account?
  - id: postV1Locations
    intent: Add a new location
    question: How do I add a new building to my account?
  - id: getV1LocationsByLocationId
    intent: Get a location's details
    question: What are the details of one building in my account?
  - id: postV1LocationsByLocationIdDevices
    intent: Add a device to a location
    question: How do I attach a device to a building?
  - id: getV1LocationsByLocationIdLatestSamples
    intent: Get the latest samples from a location
    question: What is the most recent radon, temperature and VOC reading from a building?
  phrasing_ops: 5
  slug: airthings-locations-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Organizations API from Airthings — 1 operation(s) for organizations.
  name: Airthings Organizations API
  phrasing_intents:
  - id: getV1Organizations
    intent: List organizations
    question: Which organizations can I access?
  phrasing_ops: 1
  slug: airthings-organizations-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Segments API from Airthings — 8 operation(s) for segments.
  name: Airthings Segments API
  phrasing_intents:
  - id: getV1Segments
    intent: List measurement segments
    question: Which radon measurement segments belong to my account?
  - id: getV1SegmentsBySegmentId
    intent: Get a measurement segment
    question: What are the details of one measurement segment?
  - id: getV1SegmentsBySegmentIdHourlyRadonSamples
    intent: Get hourly radon samples for a segment
    question: How did radon levels change hour by hour in a segment?
  - id: getV1SegmentsBySegmentIdMoldSamples
    intent: Get mold samples for a segment
    question: What mold readings were recorded in a segment?
  - id: getV1SegmentsBySegmentIdOccupancySamples
    intent: Get occupancy samples for a segment
    question: How many people were in a space during a segment?
  - id: getV1SegmentsBySegmentIdSamples
    intent: Get all samples for a segment
    question: What are the overall samples for a measurement segment?
  - id: getV1SegmentsBySegmentIdVentilationSamples
    intent: Get ventilation samples for a segment
    question: How was ventilation measured in a segment?
  - id: getV1SegmentsBySegmentIdVirusRiskSamples
    intent: Get virus risk samples for a segment
    question: What was the virus risk level in a segment over time?
  phrasing_ops: 8
  slug: airthings-segments-api
- baseURL: https://consumer-api.airthings.com/v1
  baseurl_source: contract
  description: The Sensor API from Airthings — 1 operation(s) for sensor.
  name: Airthings Sensor API
  phrasing_intents:
  - id: getMultipleSensors
    intent: List a user's air quality sensors
    question: Which air quality monitors are registered to my account?
  phrasing_ops: 1
  slug: airthings-sensor-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Spaces API from Airthings — 1 operation(s) for spaces.
  name: Airthings Spaces API
  phrasing_intents:
  - id: patchV1Spaces
    intent: Update a space's name
    question: How do I rename a space in Airthings Spaces?
  phrasing_ops: 1
  slug: airthings-spaces-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Thresholds API from Airthings — 1 operation(s) for thresholds.
  name: Airthings Thresholds API
  phrasing_intents:
  - id: getV1Thresholds
    intent: Get device sensor thresholds
    question: What radon, temperature and VOC thresholds does my device use?
  phrasing_ops: 1
  slug: airthings-thresholds-api
- baseURL: https://ext-api.airthings.com
  baseurl_source: declared
  description: The Webhooks API from Airthings — 2 operation(s) for webhooks.
  name: Airthings Webhooks API
  phrasing_intents:
  - id: getV1Webhooks
    intent: List webhooks for an account
    question: Which webhooks have I added to my account?
  - id: postV1Webhooks
    intent: Add a webhook to an account
    question: How do I get Airthings sensor data pushed to my server?
  - id: deleteV1WebhooksByHookId
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: patchV1WebhooksByHookId
    intent: Edit a webhook's locations
    question: How do I change which locations a webhook receives events from?
  phrasing_ops: 4
  slug: airthings-webhooks-api
artifact_total: 44
common:
- group: other
  href: https://artifacts.apis.io/airthings/capabilities/airthings-capability-edges.yml
  title: Airthings Business Capability Map
  type: CapabilityMap
  url: capabilities/airthings-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/airthings/well-known/airthings-airthings-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airthings-airthings-security.txt
- group: agent
  href: https://artifacts.apis.io/airthings/agentic-access/airthings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/airthings-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/airthings/plans/airthings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airthings-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/airthings/rules/airthings-rules.yml
  title: ''
  type: Spectral
  url: rules/airthings-rules.yml
- group: design
  href: https://artifacts.apis.io/airthings/json-ld/airthings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/airthings-context.jsonld
- group: design
  href: https://artifacts.apis.io/airthings/vocabulary/airthings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/airthings-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/airthings/data-model/airthings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airthings-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://magento.com/security
- group: design
  href: https://artifacts.apis.io/airthings/errors/airthings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airthings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airthings/conformance/airthings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airthings-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airthings/llms/airthings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airthings-llms.txt
- group: auth
  href: https://artifacts.apis.io/airthings/well-known/airthings-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airthings-www-security.txt
- group: auth
  href: https://artifacts.apis.io/airthings/well-known/airthings-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airthings-security.txt
- group: auth
  href: https://artifacts.apis.io/airthings/well-known/airthings-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airthings-help-security.txt
- group: auth
  href: https://artifacts.apis.io/airthings/well-known/airthings-businesshelp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/airthings-businesshelp-security.txt
- group: agent
  href: https://artifacts.apis.io/airthings/well-known/airthings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/airthings-well-known.yml
- group: other
  href: https://artifacts.apis.io/airthings/hosts/airthings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airthings-hosts.yml
- group: other
  href: https://artifacts.apis.io/airthings/vendors/airthings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airthings-vendors.yml
- group: build
  href: https://artifacts.apis.io/airthings/packages/airthings-packages.yml
  title: ''
  type: SDKs
  url: packages/airthings-packages.yml
- group: build
  href: https://artifacts.apis.io/airthings/packages/airthings-packages.yml
  title: ''
  type: Packages
  url: packages/airthings-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airthings.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.airthings.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airthings.com/legal/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.airthings.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.airthings.com/sso/account/login/
- group: company
  title: ''
  type: Blog
  url: https://www.airthings.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.airthings.com/en/articles/3668912-dashboard-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.airthings.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Airthings
- group: auth
  href: https://artifacts.apis.io/airthings/scopes/airthings-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/airthings-scopes.yml
- group: auth
  href: https://artifacts.apis.io/airthings/authentication/airthings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airthings-authentication.yml
- group: auth
  href: https://artifacts.apis.io/airthings/security/airthings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/airthings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/airthings/security/airthings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airthings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airthings.com/
- group: commercial
  href: https://artifacts.apis.io/airthings/terms/airthings-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airthings-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airthings/privacy/airthings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airthings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airthings/eligibility/airthings-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airthings-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airthings/data-license/airthings-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airthings-data-license.yml
created: '2026-10-28'
description: Airthings provides smart indoor air quality and radon monitoring solutions. Their products include wireless sensors that track radon, CO₂, temperature, humidity, and VOCs, delivering real‑time data via a cloud platform and mobile apps. The company focuses on improving indoor health for homes, workplaces, and schools, offering insights, alerts, and historical trends to help users maintain safe air quality.
finops:
- has_sources: true
  method: derived
  name: Airthings Finops
  primary_unit: subscription
  service_category: ''
  slug: airthings-finops
  template: false
image: https://www.airthings.com/media/og_image/default/airthings.com_1_1__1.png
json_schemas:
- name: AccountsResponse
  property_count: 1
  slug: airthings-accounts-response
- name: AddDeviceRequest-enriched
  property_count: 3
  slug: airthings-add-device-request-enriched
- name: AddDeviceToLocationResponse
  property_count: 3
  slug: airthings-add-device-to-location-response
- name: AddHookRequest-enriched
  property_count: 10
  slug: airthings-add-hook-request-enriched
- name: AddLocationRequest-enriched
  property_count: 13
  slug: airthings-add-location-request-enriched
- name: DevicesResponse
  property_count: 1
  slug: airthings-devices-response
- name: GetDeviceDetailedResponse-enriched
  property_count: 6
  slug: airthings-get-device-detailed-response-enriched
- name: GetDevicesResponse-enriched
  property_count: 4
  slug: airthings-get-devices-response-enriched
- name: GetLocationResponse-enriched
  property_count: 17
  slug: airthings-get-location-response-enriched
- name: GetLocationSamplesResponse-enriched
  property_count: 3
  slug: airthings-get-location-samples-response-enriched
- name: GetLocationsResponse
  property_count: 1
  slug: airthings-get-locations-response
- name: GetOrganizationsResponse
  property_count: 1
  slug: airthings-get-organizations-response
- name: GetWebhooksResponse-enriched
  property_count: 1
  slug: airthings-get-webhooks-response-enriched
- name: HookResponse-enriched
  property_count: 12
  slug: airthings-hook-response-enriched
- name: HourlyRadonResponse
  property_count: 5
  slug: airthings-hourly-radon-response
- name: MoldResponse
  property_count: 5
  slug: airthings-mold-response
- name: OccupancyResponse
  property_count: 5
  slug: airthings-occupancy-response
- name: PatchSpaceRequest
  property_count: 1
  slug: airthings-patch-space-request
- name: PatchWebhookRequest
  property_count: 1
  slug: airthings-patch-webhook-request
- name: SegmentResponse-enriched
  property_count: 8
  slug: airthings-segment-response-enriched
- name: SensorsResponse
  property_count: 4
  slug: airthings-sensors-response
- name: SensorsThresholdResponse
  property_count: 1
  slug: airthings-sensors-threshold-response
- name: VentilationResponse-enriched
  property_count: 5
  slug: airthings-ventilation-response-enriched
- name: VirusRiskResponse
  property_count: 5
  slug: airthings-virus-risk-response
jsonld:
- class_count: 80
  name: Airthings Context
  property_count: 121
  slug: airthings-context
layout: provider
modified: '2026-10-28'
name: Airthings
nav: Providers
network: true
overview: 'Airthings publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Device API, Devices API, and 8 more. Tagged areas include Company, Air Quality, Radon, Sensors, and IoT.


  The Airthings catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Airthings'' developer surface includes support, engineering blog, getting-started guide, documentation, authentication, and 34 more developer resources.'
plans:
- name: Airthings Plans Pricing
  plan_count: 1
  slug: airthings-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Airthings API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 4
    warn: 3
  slug: airthings-rules
scopes:
- name: Airthings Scopes
  scope_count: 2
  slug: airthings-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.33
  coverage:
    artifact_dirs: 35
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 76.8
    developer_ergonomics: 37.2
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 63.6
      total: 11
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airthings/airthings-2026-11-03T120542.png
security:
- kind: authentication
  name: Airthings Authentication
  slug: airthings-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Airthings Domain Security
  slug: airthings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Airthings Vulnerability Disclosure
  slug: airthings-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: airthings
tags:
- Company
- Air Quality
- Radon
- Sensors
- IoT
website: https://airthings.com/
---
