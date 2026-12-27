---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Govee Agentic Access
  operation_count: 5
  slug: govee-agentic-access
  summary_line: 5 operations · 1 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://openapi.api.govee.com/router/api/v1
  baseurl_source: declared
  description: Send capability commands to a device.
  name: Govee Device Control API
  phrasing_intents:
  - id: controlDevice
    intent: Send a command to a Govee device
    question: How do I turn a Govee light on or off?
  phrasing_ops: 1
  slug: govee-device-control-api
- baseURL: https://openapi.api.govee.com/router/api/v1
  baseurl_source: declared
  description: Query the live state of a device.
  name: Govee Device State API
  phrasing_intents:
  - id: getDeviceState
    intent: Get a device's current state
    question: What is the current state of my Govee light?
  phrasing_ops: 1
  slug: govee-device-state-api
- baseURL: https://openapi.api.govee.com/router/api/v1
  baseurl_source: declared
  description: Enumerate account devices and their capabilities.
  name: Govee Devices API
  phrasing_intents:
  - id: getDevices
    intent: List the smart devices in my account
    question: Which Govee smart lights and devices are linked to my account?
  phrasing_ops: 1
  slug: govee-devices-api
- baseURL: https://openapi.api.govee.com/router/api/v1
  baseurl_source: declared
  description: Dynamic light scenes and DIY scenes.
  name: Govee Scenes API
  phrasing_intents:
  - id: getDeviceScenes
    intent: List a device's dynamic light scenes
    question: What built-in light scenes does my device support?
  - id: getDeviceDiyScenes
    intent: List a device's DIY scenes
    question: Which custom DIY scenes have I saved on my device?
  phrasing_ops: 2
  slug: govee-scenes-api
artifact_total: 25
asyncapis:
- description: ''
  name: Govee Webhooks
  slug: govee-webhooks
collections:
- collection_type: open
  name: Govee Developer Device Control API
  slug: open-govee-device-control-api
- collection_type: open
  name: Govee Developer Device Control Device State API
  slug: open-govee-device-state-api
- collection_type: open
  name: Govee Developer Device Control Devices API
  slug: open-govee-devices-api
- collection_type: open
  name: Govee Developer Device Control Scenes API
  slug: open-govee-scenes-api
- collection_type: open
  name: Govee Developer API
  slug: open-govee
common:
- group: docs
  title: ''
  type: APIReference
  url: https://developer.govee.com/reference
- group: design
  href: https://artifacts.apis.io/govee/rules/govee-rules.yml
  title: ''
  type: Spectral
  url: rules/govee-rules.yml
- group: design
  href: https://artifacts.apis.io/govee/json-ld/govee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govee-context.jsonld
- group: design
  href: https://artifacts.apis.io/govee/vocabulary/govee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govee-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/govee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/govee/asyncapi/govee-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/govee-webhooks.yml
- group: design
  href: https://artifacts.apis.io/govee/data-model/govee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govee-data-model.yml
- group: operate
  href: https://artifacts.apis.io/govee/changelog/govee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/govee-changelog.yml
- group: design
  href: https://artifacts.apis.io/govee/errors/govee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/govee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/govee/conformance/govee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govee-conformance.yml
- group: other
  href: https://artifacts.apis.io/govee/overlays/govee-device-control-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/govee-device-control-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/govee/llms/govee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govee-llms.txt
- group: agent
  href: https://artifacts.apis.io/govee/well-known/govee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govee-well-known.yml
- group: other
  href: https://artifacts.apis.io/govee/hosts/govee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govee-hosts.yml
- group: build
  href: https://artifacts.apis.io/govee/integrations/govee-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/govee-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/govee/vendors/govee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.govee.com/policies/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://security.govee.com/security/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://us.govee.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://us.govee.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://us.govee.com/account/login
- group: other
  href: https://artifacts.apis.io/govee/capabilities/govee-capability-edges.yml
  title: Govee Business Capability Map
  type: CapabilityMap
  url: capabilities/govee-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://us.govee.com/blogs
- group: agent
  href: https://artifacts.apis.io/govee/agentic-access/govee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/govee-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/govee/security/govee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govee-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/govee/authentication/govee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/govee-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Govee-API
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/govee
- group: company
  title: ''
  type: Website
  url: https://us.govee.com
- group: operate
  title: ''
  type: Support
  url: https://us.govee.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://developer.govee.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.govee.com/
- group: commercial
  href: https://artifacts.apis.io/govee/plans/govee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/govee/rate-limits/govee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/govee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/govee/finops/govee-finops.yml
  title: ''
  type: FinOps
  url: finops/govee-finops.yml
created: '2026-07-03'
description: Govee builds smart lighting and smart-home devices - RGBIC LED strips, light bars, floor and table lamps, string and permanent outdoor lights, plus sensors, humidifiers, heaters, and other connected appliances. The Govee Developer API (v1, hosted at https://openapi.api.govee.com/router/api/v1) is a free, cloud REST API authenticated with a Govee-API-Key header that lets developers enumerate a user's devices and their capabilities, query live device state, and send control commands - power, brightness, RGB and color-temperature, dynamic light scenes, DIY scenes, and per-segment color and brightness. Device events (for capabilities that support them) are delivered over MQTT, and a separate local LAN API allows direct UDP control on the local network.
finops:
- has_sources: true
  method: generated
  name: Govee Finops
  primary_unit: ''
  service_category: IoT and Smart Home
  slug: govee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/govee.png
json_schemas:
- name: CommandResponse
  property_count: 3
  slug: govee-command-response
- name: DeviceControlRequest
  property_count: 2
  slug: govee-device-control-request
- name: DeviceListResponse
  property_count: 3
  slug: govee-device-list-response
- name: DeviceStateRequest
  property_count: 2
  slug: govee-device-state-request
- name: DeviceStateResponse
  property_count: 4
  slug: govee-device-state-response
- name: ScenesResponse
  property_count: 4
  slug: govee-scenes-response
jsonld:
- class_count: 10
  name: Govee Context
  property_count: 14
  slug: govee-context
layout: provider
modified: '2026-10-06'
name: Govee
nav: Providers
network: true
overview: 'Govee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Device Control API, Device State API, Devices API, and 1 more. Tagged areas include Smart Home, Smart Lighting, IoT, LED, and Home Automation.


  The Govee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Govee''s developer surface includes API reference, changelog, engineering blog, authentication, support, documentation, and 29 more developer resources.'
plans:
- name: Govee Plans Pricing
  plan_count: 2
  slug: govee-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Govee Rate Limits
  slug: govee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Govee API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: govee-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.57
  coverage:
    artifact_dirs: 34
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 21.5
    developer_ergonomics: 47.1
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/govee/govee-2026-07-25T220132.png
security:
- kind: authentication
  name: Govee Authentication
  slug: govee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Govee Domain Security
  slug: govee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: govee-list-scenes
  slug: govee-list-scenes
  url: https://artifacts.apis.io/govee/skills/govee-list-scenes.md
slug: govee
tags:
- Smart Home
- Smart Lighting
- IoT
- LED
- Home Automation
- Device Control
website: https://us.govee.com
---
