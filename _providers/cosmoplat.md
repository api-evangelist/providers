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
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The MQTT publish/subscribe surface of the COSMOPlat IoT development platform, documented in 数据流转引擎 (data flow engine). Devices publish telemetry to iot.cosmoplat.com:1883 on v1/devices/me/telemetry; t
  name: COSMOPlat IoT Telemetry (MQTT)
  slug: cosmoplat-iot-telemetry-mqtt
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Alarm Records API from Cosmoplat — 2 operation(s) for alarm records.
  name: Cosmoplat Alarm Records API
  slug: cosmoplat-alarm-records-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Alarm Rules API from Cosmoplat — 3 operation(s) for alarm rules.
  name: Cosmoplat Alarm Rules API
  slug: cosmoplat-alarm-rules-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Attribute Data API from Cosmoplat — 1 operation(s) for attribute data.
  name: Cosmoplat Attribute Data API
  slug: cosmoplat-attribute-data-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Device Management API from Cosmoplat — 4 operation(s) for device management.
  name: Cosmoplat Device Management API
  slug: cosmoplat-device-management-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Device RPC API from Cosmoplat — 2 operation(s) for device rpc.
  name: Cosmoplat Device RPC API
  slug: cosmoplat-device-rpc-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Product Management API from Cosmoplat — 3 operation(s) for product management.
  name: Cosmoplat Product Management API
  slug: cosmoplat-product-management-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Rule Chains API from Cosmoplat — 3 operation(s) for rule chains.
  name: Cosmoplat Rule Chains API
  slug: cosmoplat-rule-chains-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Thing Model (Telemetry Profile) API from Cosmoplat — 6 operation(s) for thing model (telemetry profile).
  name: Cosmoplat Thing Model (Telemetry Profile) API
  slug: cosmoplat-thing-model-telemetry-profile-api
- baseURL: mqtt://iot-mqtt.cosmoplat.com:11883
  baseurl_source: declared
  description: The Time-series Data API from Cosmoplat — 1 operation(s) for time-series data.
  name: Cosmoplat Time-series Data API
  slug: cosmoplat-time-series-data-api
artifact_total: 21
asyncapis:
- description: ''
  name: Cosmoplat Event Surface
  slug: cosmoplat-event-surface
- description: Machine-readable transcription of the COSMOPlat 物联开发平台 (IoT development platform) 数据流转引擎 / "data flow engine" documentation published at https://www.cosmoplat.com/help/detail/304/1064 That page publis
  name: COSMOPlat IoT Telemetry (MQTT)
  slug: cosmoplat-iot-telemetry-asyncapi
collections:
- collection_type: open
  name: COSMOPlat IoT Platform OpenAPI
  slug: open-cosmoplat-iot-platform
common:
- group: auth
  href: https://artifacts.apis.io/cosmoplat/security/cosmoplat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosmoplat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cosmoplat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openlab.cosmoplat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cosmoplat.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://www.cosmoplat.com/help/detail/304/1038
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cosmoplat.com/help/detail/304/1026
- group: operate
  title: ''
  type: Support
  url: https://tianyun.cosmoplat.com/#/crworkorder
- group: company
  title: ''
  type: Blog
  url: https://openlab.cosmoplat.com/article-list
- group: company
  title: ''
  type: News
  url: https://www.cosmoplat.com/news/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cosmoplat-dev
- group: start
  title: ''
  type: Login
  url: https://tianyun.cosmoplat.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sec.cosmoplat.com/api/agreement/service/1641867039600051
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sec.cosmoplat.com/api/agreement/private/1641867039600051
- group: other
  title: ''
  type: Products
  url: https://www.cosmoplat.com/product
- group: other
  title: ''
  type: Solutions
  url: https://www.cosmoplat.com/solution
- group: design
  href: https://artifacts.apis.io/cosmoplat/asyncapi/cosmoplat-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/cosmoplat-event-surface.yml
- group: docs
  href: https://artifacts.apis.io/cosmoplat/asyncapi/cosmoplat-iot-telemetry-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/cosmoplat-iot-telemetry-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/cosmoplat/authentication/cosmoplat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cosmoplat-authentication.yml
- group: design
  href: https://artifacts.apis.io/cosmoplat/conventions/cosmoplat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cosmoplat-conventions.yml
- group: design
  href: https://artifacts.apis.io/cosmoplat/errors/cosmoplat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cosmoplat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cosmoplat/conformance/cosmoplat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cosmoplat-conformance.yml
- group: design
  href: https://artifacts.apis.io/cosmoplat/lifecycle/cosmoplat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cosmoplat-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/cosmoplat/packages/cosmoplat-packages.yml
  title: ''
  type: Packages
  url: packages/cosmoplat-packages.yml
- group: commercial
  href: https://artifacts.apis.io/cosmoplat/plans/cosmoplat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosmoplat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cosmoplat/rate-limits/cosmoplat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cosmoplat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cosmoplat/data-model/cosmoplat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cosmoplat-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cosmoplat/llms/cosmoplat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosmoplat-llms.txt
- group: agent
  href: https://artifacts.apis.io/cosmoplat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/cosmoplat/overlays/cosmoplat-iot-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cosmoplat-iot-platform-overlay.yaml
created: '2026-08-11'
description: COSMOPlat (卡奥斯 COSMOPlat) is the industrial internet platform incubated by Haier Group and operated by COSMOPlat Digital Technology (Qingdao) Co., Ltd. Launched in 2017, it was China's first self-developed industrial internet platform built around mass customization, digitally integrating user interaction, R&D, procurement, production and service across a factory and its supply chain. Its product line spans smart-factory and MES systems, industrial IoT device connectivity, chemical-park management, smart energy control, equipment health management and a D3OS digital-twin offering, and it has been applied across roughly twenty industries and more than twenty countries. The developer-facing surface is the 物联开发平台 (IoT development platform), which publishes a public HTML API reference covering product, device, alarm, rule-chain, thing-model, telemetry and device-RPC operations, alongside an MQTT telemetry publish/subscribe surface. COSMOPlat also runs an open-source developer community
  at openlab.cosmoplat.com and a GitHub organization at cosmoplat-dev.
image: https://www.cosmoplat.com/_nuxt/img/logo_blue_no.7350967.svg
layout: provider
modified: '2026-08-11'
name: Cosmoplat
nav: Providers
network: true
overview: 'Cosmoplat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including IoT Telemetry (MQTT), Alarm Records API, Alarm Rules API, and 7 more. Tagged areas include Company, Industrial Internet, Industrial IoT, IoT, and Manufacturing.


  The Cosmoplat catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Cosmoplat''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, product news, authentication, and 22 more developer resources.'
plans:
- name: Cosmoplat Plans Pricing
  plan_count: 0
  slug: cosmoplat-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Cosmoplat Rate Limits
  slug: cosmoplat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Cosmoplat API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: cosmoplat-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 26.6
    developer_ergonomics: 27.3
    discoverability: 67.9
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 28.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cosmoplat/cosmoplat-2026-08-17T123144.png
security:
- kind: authentication
  name: Cosmoplat Authentication
  slug: cosmoplat-authentication
  summary_line: userPassword/deviceToken · 3 schemes
- kind: domain-security
  name: Cosmoplat Domain Security
  slug: cosmoplat-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: Dispatch a command to a COSMOPlat device
  slug: cosmoplat-dispatch-device-command
  url: https://artifacts.apis.io/cosmoplat/skills/cosmoplat-dispatch-device-command.md
- name: Monitor COSMOPlat device telemetry and work the alarm queue
  slug: cosmoplat-monitor-telemetry-and-alarms
  url: https://artifacts.apis.io/cosmoplat/skills/cosmoplat-monitor-telemetry-and-alarms.md
- name: Onboard a COSMOPlat product and its first device
  slug: cosmoplat-onboard-product-and-device
  url: https://artifacts.apis.io/cosmoplat/skills/cosmoplat-onboard-product-and-device.md
slug: cosmoplat
tags:
- Company
- Industrial Internet
- Industrial IoT
- IoT
- Manufacturing
- Smart Factory
- Device Management
- Digital Transformation
- MQTT
- Telemetry
- China
- Real-Time
website: https://www.cosmoplat.com/
---
