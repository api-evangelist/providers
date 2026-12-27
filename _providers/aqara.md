---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 3
  name: Aqara Agentic Access
  operation_count: 28
  slug: aqara-agentic-access
  summary_line: 28 operations · 16 acting · 3 human-in-the-loop
api_count: 4
apis:
- baseURL_template: '{host}/open/api/v1'
  baseurl_source: spec_template
  description: APIs for automation creation, editing, query, deletion, and capability query
  name: Aqara Automation API
  phrasing_intents:
  - id: getAutomationCapabilities
    intent: List endpoint capabilities for Flow automations
    question: Which device endpoints can be used as triggers, conditions or actions in Flow automations?
  - id: createAutomation
    intent: Create a Flow automation
    question: How do I create a new automation from a JSON script?
  - id: queryAutomationList
    intent: List automations
    question: What automations have I created, and are they enabled?
  - id: queryAutomationDetails
    intent: Get an automation's definition
    question: What exactly is in a saved automation?
  - id: updateAutomation
    intent: Edit an automation's name, status or config
    question: How do I rename an automation or turn it on and off?
  - id: updateAutomationStatus
    intent: Enable or disable several automations at once
    question: Can I turn a batch of automations on or off in one request?
  - id: updateAutomationSpace
    intent: Move several automations to a space
    question: How do I associate a batch of automations with a space?
  - id: deleteAutomations
    intent: Delete several automations
    question: Can I delete multiple automations in one request?
  phrasing_ops: 10
  slug: aqara-automation-api
- baseURL_template: '{host}/v4.0/open/api'
  baseurl_source: spec_template
  description: Device query, property read/write, and command execution APIs
  name: Aqara Device API
  phrasing_intents:
  - id: getDeviceTypes
    intent: List device types
    question: What kinds of devices can I create with my Aqara app?
  - id: getDevices
    intent: List devices in a space
    question: Which devices are online in my home?
  - id: getDeviceDefinitions
    intent: Get a device's trait and property definitions
    question: What properties and traits does a given device model expose?
  - id: executeDeviceTrait
    intent: Control devices by trait
    question: How do I turn a light on or off by its trait?
  - id: getTraitValues
    intent: Read current trait values
    question: What are the current values of a device's traits right now?
  - id: executeDeviceCommand
    intent: Control devices by command
    question: How do I send a raw command to a device by endpoint and function code?
  - id: executeDeviceCommandAwait
    intent: Send a command and wait for the device response
    question: How do I send a remote control command and wait for the device to report back?
  - id: deleteDevicePoint
    intent: Delete a device function
    question: How do I remove a function from a device?
  phrasing_ops: 10
  slug: aqara-device-api
- baseURL_template: '{host}/open/api/v1'
  baseurl_source: spec_template
  description: APIs for managing gateway subdevice pairing, binding, and unbinding operations
  name: Aqara Gateway API
  phrasing_intents:
  - id: getGateways
    intent: List Matter and Zigbee gateways
    question: Which Matter and Zigbee gateways are in my Aqara Studio?
  - id: joinSubdevice
    intent: Start sub-device joining on a gateway
    question: How do I put a Zigbee gateway into pairing mode for a new sub-device?
  - id: stopSubdeviceJoin
    intent: Stop sub-device joining on a gateway
    question: How do I exit pairing mode on a Zigbee gateway?
  - id: getDeviceBindResult
    intent: Check sub-device joining results
    question: Did the sub-devices I paired actually bind to their gateways?
  phrasing_ops: 4
  slug: aqara-gateway-api
- baseURL_template: '{host}/v4.0/open/api'
  baseurl_source: spec_template
  description: Space management APIs
  name: Aqara Space API
  phrasing_intents:
  - id: getSpaces
    intent: List spaces in the home hierarchy
    question: How do I list all the rooms or zones in my Aqara home?
  - id: createSpace
    intent: Create a room or zone
    question: How do I add a new room or zone to my home?
  - id: updateSpaceName
    intent: Rename a room or zone
    question: How do I rename an existing room or zone?
  phrasing_ops: 3
  slug: aqara-space-api
- baseURL_template: '{host}/open/api/v1'
  baseurl_source: spec_template
  description: Studio statistics query API
  name: Aqara Studio API
  phrasing_intents:
  - id: getStudioStatistics
    intent: Get Studio statistics
    question: How many devices, automations and spaces are in my Aqara Studio account?
  phrasing_ops: 1
  slug: aqara-studio-api
artifact_total: 29
asyncapis:
- description: 'This document describes the asynchronous messages exchanged between the client and the Studio WebSocket service: - The client sends authentication, heartbeat, subscribe, and unsubscribe requests. - St'
  name: Studio WebSocket API
  slug: data-export-api-en
- description: 本文件描述客户端与 Studio WebSocket 服务之间的异步消息： - 客户端发送鉴权、心跳、订阅、取消订阅请求。 - Studio 返回请求响应，并在订阅命中或设备事件发生时主动推送消息。 - 本契约覆盖设备、Trait 和对象事件订阅，不覆盖 SubscribeEventRequest、UnsubscribeEventRequest 等独立告警事件订阅。 - Studio 局域网 St
  name: Studio WebSocket API
  slug: data-export-api-zh
- description: 第三方接收端视角。Studio Open 向配置的 endpoint 发送 HTTP/1.1 POST。 支持 HTTP/HTTPS，HTTPS 必须验证证书；不跟随重定向。地址禁止 query、fragment 和 userinfo，保留路径中的连续斜杠和已有百分号转义。 业务正文只推送 v1，完整 Schema 复用 WebSocket。实时 best-effort，无持久化消息队列、历史补发
  name: Studio HTTP Push Receiver API
  slug: http-push-zh
common:
- group: other
  href: https://artifacts.apis.io/aqara/capabilities/aqara-capability-edges.yml
  title: Aqara Business Capability Map
  type: CapabilityMap
  url: capabilities/aqara-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aqara/agentic-access/aqara-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aqara-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aqara/rules/aqara-rules.yml
  title: ''
  type: Spectral
  url: rules/aqara-rules.yml
- group: design
  href: https://artifacts.apis.io/aqara/json-ld/aqara-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aqara-context.jsonld
- group: design
  href: https://artifacts.apis.io/aqara/vocabulary/aqara-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aqara-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aqara/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aqara/data-model/aqara-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aqara-data-model.yml
- group: auth
  href: https://artifacts.apis.io/aqara/authentication/aqara-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aqara-authentication.yml
- group: design
  href: https://artifacts.apis.io/aqara/errors/aqara-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aqara-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aqara/conformance/aqara-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aqara-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aqara/llms/aqara-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aqara-llms.txt
- group: agent
  href: https://artifacts.apis.io/aqara/well-known/aqara-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aqara-well-known.yml
- group: other
  href: https://artifacts.apis.io/aqara/hosts/aqara-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aqara-hosts.yml
- group: other
  href: https://artifacts.apis.io/aqara/vendors/aqara-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aqara-vendors.yml
- group: build
  href: https://artifacts.apis.io/aqara/packages/aqara-packages.yml
  title: ''
  type: SDKs
  url: packages/aqara-packages.yml
- group: build
  href: https://artifacts.apis.io/aqara/packages/aqara-packages.yml
  title: ''
  type: Packages
  url: packages/aqara-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aqara.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aqara.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.aqara.com/en/about-us/news/
- group: start
  title: ''
  type: GettingStarted
  url: http://docs.aqara.com/docs/aqara-studio/overview/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aqara
- group: auth
  href: https://artifacts.apis.io/aqara/security/aqara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aqara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aqara.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aqara.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.aqara.com/en/blog
- group: other
  title: ''
  type: BrandStory
  url: https://www.aqara.com/en/about-us/brand-story/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.aqara.com/en/about-us/contact-us/
- group: commercial
  href: https://artifacts.apis.io/aqara/terms/aqara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aqara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aqara/privacy/aqara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aqara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aqara/eligibility/aqara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aqara-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aqara/data-license/aqara-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aqara-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aqara/aqara-agent-skills
created: '2026-10-28'
description: Aqara provides smart home automation devices and solutions, including sensors, hubs, controllers, cameras, door locks, lighting, and curtain controllers. Their platform integrates with Apple Home, Google Assistant, and other ecosystems, offering a unified app for device management and automation. Aqara focuses on privacy, security, and easy setup for consumers worldwide.
json_schemas:
- name: AutomationCapabilitiesResponse
  property_count: 6
  slug: aqara-automation-capabilities-response
- name: CommandExecuteAwaitResponse
  property_count: 6
  slug: aqara-command-execute-await-response
- name: CreateAutomationRequest
  property_count: 4
  slug: aqara-create-automation-request
- name: CreateSpaceRequest
  property_count: 3
  slug: aqara-create-space-request
- name: DeviceDefinitionsResponse
  property_count: 6
  slug: aqara-device-definitions-response
- name: DevicesResponse
  property_count: 6
  slug: aqara-devices-response
- name: SpacesResponse
  property_count: 6
  slug: aqara-spaces-response
- name: StudioStatisticsResponse
  property_count: 6
  slug: aqara-studio-statistics-response
- name: SubdeviceJoinRequest
  property_count: 3
  slug: aqara-subdevice-join-request
- name: TraitExecuteResponse
  property_count: 6
  slug: aqara-trait-execute-response
- name: TraitValueResponse
  property_count: 6
  slug: aqara-trait-value-response
- name: UpdateAutomationRequest
  property_count: 5
  slug: aqara-update-automation-request
jsonld:
- class_count: 74
  name: Aqara Context
  property_count: 116
  slug: aqara-context
layout: provider
modified: '2026-10-28'
name: Aqara
nav: Providers
network: true
overview: 'Aqara publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Automation API, Device API, Gateway API, and 2 more. Tagged areas include Smart Home, IoT, Consumer Electronics, Home Automation, and Security.


  The Aqara catalog on APIs.io includes 3 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Aqara''s developer surface includes authentication, getting-started guide, documentation, engineering blog, and 28 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Aqara API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: aqara-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 31
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 43.6
    discoverability: 67.9
    operational_transparency: 4.8
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aqara/aqara-2026-11-03T121048.png
security:
- kind: authentication
  name: Aqara Authentication
  slug: aqara-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aqara Domain Security
  slug: aqara-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: aqara-control-device-command
  slug: aqara-control-device-command
  url: https://artifacts.apis.io/aqara/skills/aqara-control-device-command.md
- name: aqara-create-automation
  slug: aqara-create-automation
  url: https://artifacts.apis.io/aqara/skills/aqara-create-automation.md
- name: aqara-manage-spaces
  slug: aqara-manage-spaces
  url: https://artifacts.apis.io/aqara/skills/aqara-manage-spaces.md
- name: aqara-subdevice-join
  slug: aqara-subdevice-join
  url: https://artifacts.apis.io/aqara/skills/aqara-subdevice-join.md
slug: aqara
tags:
- Smart Home
- IoT
- Consumer Electronics
- Home Automation
- Security
website: https://www.aqara.com/en/
---
