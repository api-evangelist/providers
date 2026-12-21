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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 62
  human_in_the_loop: 2
  name: Blues Agentic Access
  operation_count: 128
  slug: blues-wireless-agentic-access
  summary_line: 128 operations · 62 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Notecard API is the firmware-level JSON API for interacting with Blues Notecard hardware modules directly over serial or I2C. It supports card, dfu, env, file, hub, note, ntn, var, and web request
  name: Notecard API
  slug: blues-wireless-notecard-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: The alert API from Blues — 1 operation(s) for alert.
  name: Blues Alert API
  slug: blues-wireless-alert-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Authorization operations
  name: Blues Authorization API
  slug: blues-wireless-authorization-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Billing Account operations
  name: Blues Billing Account API
  slug: blues-wireless-billing-account-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Device operations
  name: Blues Device API
  slug: blues-wireless-device-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Event retrieval operations
  name: Blues Event API
  slug: blues-wireless-event-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: APIs for events and sessions for external devices
  name: Blues external devices API
  slug: blues-wireless-external-devices-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Batch job operations
  name: Blues Jobs API
  slug: blues-wireless-jobs-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: The monitor API from Blues — 2 operation(s) for monitor.
  name: Blues Monitor API
  slug: blues-wireless-monitor-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Organization operations
  name: Blues Organization API
  slug: blues-wireless-organization-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Project operations
  name: Blues Project API
  slug: blues-wireless-project-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Route operations
  name: Blues Route API
  slug: blues-wireless-route-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Project Usage information related to events, route logs, sessions, and data usage
  name: Blues Usage API
  slug: blues-wireless-usage-api
- baseURL: https://api.notefile.net
  baseurl_source: declared
  description: Webhook APIs for non-notecard event ingestion
  name: Blues Webhook API
  slug: blues-wireless-webhook-api
artifact_total: 61
collections:
- collection_type: postman
  name: Notehub alert API
  slug: postman-blues-wireless-alert-api
- collection_type: postman
  name: Notehub alert authorization API
  slug: postman-blues-wireless-authorization-api
- collection_type: postman
  name: Notehub alert billing_account API
  slug: postman-blues-wireless-billing-account-api
- collection_type: postman
  name: Notehub alert device API
  slug: postman-blues-wireless-device-api
- collection_type: postman
  name: Notehub alert event API
  slug: postman-blues-wireless-event-api
- collection_type: postman
  name: Notehub alert external devices API
  slug: postman-blues-wireless-external-devices-api
- collection_type: postman
  name: Notehub alert jobs API
  slug: postman-blues-wireless-jobs-api
- collection_type: postman
  name: Notehub alert monitor API
  slug: postman-blues-wireless-monitor-api
- collection_type: postman
  name: Notehub alert organization API
  slug: postman-blues-wireless-organization-api
- collection_type: postman
  name: Notehub alert project API
  slug: postman-blues-wireless-project-api
- collection_type: postman
  name: Notehub alert route API
  slug: postman-blues-wireless-route-api
- collection_type: postman
  name: Notehub alert usage API
  slug: postman-blues-wireless-usage-api
- collection_type: postman
  name: Notehub alert webhook API
  slug: postman-blues-wireless-webhook-api
- collection_type: open
  name: Notehub alert API
  slug: open-blues-wireless-alert-api
- collection_type: open
  name: Notehub alert authorization API
  slug: open-blues-wireless-authorization-api
- collection_type: open
  name: Notehub alert billing_account API
  slug: open-blues-wireless-billing-account-api
- collection_type: open
  name: Notehub alert device API
  slug: open-blues-wireless-device-api
- collection_type: open
  name: Notehub alert event API
  slug: open-blues-wireless-event-api
- collection_type: open
  name: Notehub alert external devices API
  slug: open-blues-wireless-external-devices-api
- collection_type: open
  name: Notehub alert jobs API
  slug: open-blues-wireless-jobs-api
- collection_type: open
  name: Notehub alert monitor API
  slug: open-blues-wireless-monitor-api
- collection_type: open
  name: Notehub alert organization API
  slug: open-blues-wireless-organization-api
- collection_type: open
  name: Notehub alert project API
  slug: open-blues-wireless-project-api
- collection_type: open
  name: Notehub alert route API
  slug: open-blues-wireless-route-api
- collection_type: open
  name: Notehub alert usage API
  slug: open-blues-wireless-usage-api
- collection_type: open
  name: Notehub alert webhook API
  slug: open-blues-wireless-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/blues-wireless/capabilities/blues-wireless-capability-edges.yml
  title: Blues Business Capability Map
  type: CapabilityMap
  url: capabilities/blues-wireless-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/blues/overview
- group: agent
  href: https://artifacts.apis.io/blues-wireless/agentic-access/blues-wireless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blues-wireless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blues-wireless/security/blues-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blues-wireless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blues-wireless/authentication/blues-wireless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blues-wireless-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://blues.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.blues.io
- group: docs
  title: ''
  type: Documentation
  url: https://dev.blues.io/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blues
- group: company
  title: ''
  type: Blog
  url: https://dev.blues.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.blues.io/blog/whats-new-in-notehub/
- group: commercial
  title: ''
  type: Pricing
  url: https://blues.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.notehub.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buildwithblues
- group: other
  title: ''
  type: X
  url: https://twitter.com/buildwithblues
- group: build
  title: ''
  type: SDKs
  url: https://blues.github.io/opensource/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/plans/blues-wireless-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/rate-limits/blues-wireless-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/finops/blues-wireless-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/vocabulary/blues-wireless-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/blues-wireless/refs/heads/main/json-ld/blues-wireless-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blues/skills
created: '2026-06-12'
description: Blues (formerly Blues Wireless) is an IoT connectivity platform that provides hardware modules called Notecards and a cloud service called Notehub for routing device data from edge devices to cloud applications. The Notehub REST API enables developers to manage fleets of cellular, satellite, LoRa, and Wi-Fi connected devices across 130+ countries. Developers can use the API to retrieve device events, manage projects and fleets, configure routes to downstream cloud services, and monitor device health. Blues follows a consumption-based pricing model with no subscription fees, charging per ingressed event beyond a free monthly allowance bundled with each Notecard hardware purchase.
examples:
- key_count: 14
  name: Blues Notehub Api Examples
  slug: blues-wireless-notehub-api-examples
finops:
- has_sources: true
  method: derived
  name: Blues Finops
  primary_unit: event
  service_category: ''
  slug: blues-wireless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blues-wireless.png
json_schemas:
- name: BillingAccount
  property_count: 3
  slug: blues-wireless-billing-account
- name: Device
  property_count: 20
  slug: blues-wireless-device
- name: Event
  property_count: 60
  slug: blues-wireless-event
- name: Firmware
  property_count: 11
  slug: blues-wireless-firmware
- name: Fleet
  property_count: 8
  slug: blues-wireless-fleet
- name: Job
  property_count: 7
  slug: blues-wireless-job
- name: Monitor
  property_count: 21
  slug: blues-wireless-monitor
- name: Note
  property_count: 7
  slug: blues-wireless-note
- name: Notefile
  property_count: 3
  slug: blues-wireless-notefile
- name: Project
  property_count: 6
  slug: blues-wireless-project
- name: HttpRoute
  property_count: 8
  slug: blues-wireless-route
jsonld:
- class_count: 0
  name: Blues Wireless Context
  property_count: 36
  slug: blues-wireless-context
layout: provider
modified: '2026-06-12'
name: Blues
nav: Providers
network: true
overview: 'Blues publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Alert API, Authorization API, Billing Account API, and 11 more. Tagged areas include IoT, Cellular, Connectivity, Device Management, and Fleet Management.


  The Blues catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blues'' developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 17 more developer resources.'
plans:
- name: Blues Plans Pricing
  plan_count: 4
  slug: blues-wireless-plans-pricing
- name: Blues Price Estimates
  plan_count: 0
  slug: blues-wireless-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: Blues Rate Limits
  slug: blues-wireless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blues — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: blues-wireless-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.57
  coverage:
    artifact_dirs: 25
    catalog_earned: 75.3
    catalog_earned_first_party: 12.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 74.5
    developer_ergonomics: 50.5
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/blues-wireless/blues-wireless-2026-06-20T173533.png
security:
- kind: authentication
  name: Blues Authentication
  slug: blues-wireless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blues Domain Security
  slug: blues-wireless-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blues-wireless
tags:
- IoT
- Cellular
- Connectivity
- Device Management
- Fleet Management
- Satellite
- LoRA
- Wi-Fi
- Notecard
- Notehub
website: https://blues.com
---
