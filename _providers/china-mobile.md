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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: China Mobile Agentic Access
  operation_count: 45
  slug: china-mobile-agentic-access
  summary_line: 45 operations · 21 acting
api_count: 2
apis:
- description: 'OneNET is China Mobile''s IoT PaaS, operated by its CMIOT subsidiary, for device connection, device management, data storage and data visualisation. It is the company''s most genuinely developer-facing '
  name: OneNET IoT Open Platform API
  slug: onenet-iot-platform
- description: The 物联卡能力开放平台 (IoT Card Capability Open Platform) exposes cellular M2M SIM lifecycle and subscriber-information operations to enterprise IoT customers. Interface documentation is published openly — th
  name: China Mobile IoT Card Capability Open Platform API
  slug: iot-card-capability-platform
- description: The 通信能力开放平台 (Communication Capability Open Platform) is China Mobile's commercial network-capability channel and the surface where its Open Gateway work actually meets buyers. Its published developer
  name: China Mobile Communication Capability Open Platform
  slug: communication-capability-platform
- description: 中国移动互联网能力开放平台 at dev.10086.cn is the operator's application-facing capability marketplace, describing itself as offering 移动认证/号码认证 (mobile and number authentication), 大数据服务 (big data services), 通信能力 (
  name: China Mobile Internet Capability Open Platform
  slug: internet-capability-open-platform
- baseURL: https://openapi.heclouds.com
  baseurl_source: declared
  description: The Application Development API from China Mobile — 35 operation(s) for application development.
  name: China Mobile Application Development API
  slug: china-mobile-application-development-api
- baseURL: https://openapi.heclouds.com
  baseurl_source: declared
  description: The Device Management API from China Mobile — 9 operation(s) for device management.
  name: China Mobile Device Management API
  slug: china-mobile-device-management-api
- baseURL: https://openapi.heclouds.com
  baseurl_source: declared
  description: 语音通话 — voice notification and click-to-dial
  name: China Mobile Voice Call Service API
  slug: china-mobile-voice-call-service-api
artifact_total: 19
asyncapis:
- description: 'OneNET pushes events to application servers over plain HTTP(S) POST. Two distinct outbound surfaces are documented anonymously: the platform-wide 数据推送 (HTTP data push) service, which delivers rule-eng'
  name: China Mobile OneNET event and callback surface
  slug: china-mobile-onenet-asyncapi
- description: ''
  name: China Mobile Onenet Webhooks
  slug: china-mobile-onenet-webhooks
collections:
- collection_type: open
  name: China Mobile OneNET Studio Application API
  slug: open-china-mobile-onenet-studio
- collection_type: open
  name: China Mobile OneNET Voice Call Service (VCS) API
  slug: open-china-mobile-vcs
common:
- group: other
  href: https://artifacts.apis.io/china-mobile/overlays/china-mobile-onenet-studio-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/china-mobile-onenet-studio-overlay.yaml
- group: other
  href: https://artifacts.apis.io/china-mobile/overlays/china-mobile-vcs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/china-mobile-vcs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/china-mobile/mcp/china-mobile-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/china-mobile-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.chinamobileltd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.iot.10086.cn/
- group: start
  title: ''
  type: Portal
  url: https://dev.10086.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://open.iot.10086.cn/doc/
- group: docs
  title: ''
  type: APIReference
  url: https://open.iot.10086.cn/doc/iot_platform/book/api/introduce.html
- group: start
  title: ''
  type: GettingStarted
  url: https://open.iot.10086.cn/doc/easy-manual
- group: operate
  title: ''
  type: Support
  url: https://open.iot.10086.cn/servicesupport/workorder/list
- group: operate
  title: ''
  type: HelpCenter
  url: https://open.iot.10086.cn/doc/problem
- group: commercial
  title: ''
  type: Pricing
  url: https://open.iot.10086.cn/doc/introduce/book/fee.html
- group: start
  title: ''
  type: SignUp
  url: https://open.iot.10086.cn/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open.iot.10086.cn/about/serviceprot/
- group: start
  title: ''
  type: Console
  url: https://open.iot.10086.cn/console
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cmri
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/cm-heclouds
- group: operate
  title: ''
  type: ChangeLog
  url: https://open.iot.10086.cn/doc/iot_platform/book/release/update_log.html
- group: agent
  href: https://artifacts.apis.io/china-mobile/agentic-access/china-mobile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/china-mobile-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/china-mobile/security/china-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/china-mobile-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/china-mobile/authentication/china-mobile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/china-mobile-authentication.yml
- group: build
  href: https://artifacts.apis.io/china-mobile/packages/china-mobile-packages.yml
  title: ''
  type: Packages
  url: packages/china-mobile-packages.yml
- group: build
  href: https://artifacts.apis.io/china-mobile/packages/china-mobile-packages.yml
  title: ''
  type: SDKs
  url: packages/china-mobile-packages.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/conventions/china-mobile-conventions.yml
  title: ''
  type: Conventions
  url: conventions/china-mobile-conventions.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/errors/china-mobile-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/china-mobile-error-codes.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/lifecycle/china-mobile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/china-mobile-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/china-mobile/changelog/china-mobile-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/china-mobile-changelog.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/conformance/china-mobile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/china-mobile-conformance.yml
- group: start
  href: https://artifacts.apis.io/china-mobile/sandbox/china-mobile-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/china-mobile-sandbox.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/data-model/china-mobile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/china-mobile-data-model.yml
- group: docs
  href: https://artifacts.apis.io/china-mobile/asyncapi/china-mobile-onenet-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/china-mobile-onenet-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/china-mobile/asyncapi/china-mobile-onenet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/china-mobile-onenet-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/china-mobile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/china-mobile/llms/china-mobile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/china-mobile-llms.txt
- group: commercial
  href: https://artifacts.apis.io/china-mobile/terms/china-mobile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/china-mobile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/china-mobile/eligibility/china-mobile-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/china-mobile-eligibility.yml
created: '2026-07-25'
description: China Mobile Limited is the world's largest mobile network operator by subscribers, serving approximately 1,005 million mobile customers and 110 million gigabit broadband customers across all 31 provinces of mainland China plus Hong Kong, with roaming into more than 200 countries. Listed on the Hong Kong Stock Exchange and the Shanghai Stock Exchange and majority-owned by state-held China Mobile Communications Group, it runs mobile, broadband, cellular IoT, satellite internet, data centre, cloud and AI businesses on annual revenue of about RMB 1,050.2 billion. In the network-API value chain China Mobile sits squarely on the operator side, not the aggregator side. It joined the GSMA Open Gateway initiative in June 2023, sponsors and maintains several CAMARA APIs upstream (Click to Dial, the Model as a Service family, High-throughput Elastic Network, Facial Recognition, and co-sponsors Network Slice Booking), and in October 2024 secured GSMA Open Gateway certification for its
  Network-as-a-Service platform after its Quality on Demand API passed 63 conformance tests on ZTE NEF/SCEF exposure functions. None of that is callable from the open internet. Its API posture is partner-gated and domestic — the capability platforms at dev.10086.cn, ct.open.10086.cn and api.iot.10086.cn publish real product and interface documentation but issue credentials only to registered mainland enterprise customers under contract, and China Mobile is not a shareholder in Aduna, so it reaches developers through its own Chinese-language capability marketplaces rather than through the global CPaaS or aggregator channel. The one genuinely self-serve surface is OneNET, its IoT PaaS, which publishes open developer documentation and a live token-authenticated device API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: China Mobile
nav: Providers
network: true
overview: 'China Mobile publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Application Development API, Device Management API, Voice Call Service API, and 4 more. Tagged areas include Telecommunications, China, Mobile Network Operator, Network APIs, and CAMARA.


  The China Mobile catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  China Mobile''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: China Mobile API Rules
  rule_count: 64
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 3
  slug: china-mobile-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 20.4
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 22.5
    developer_ergonomics: 69.2
    discoverability: 57.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/china-mobile/china-mobile-2026-08-07T163418.png
security:
- kind: authentication
  name: China Mobile Authentication
  slug: china-mobile-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: China Mobile Domain Security
  slug: china-mobile-domain-security
  summary_line: TLSv1.2 · HSTS
skill_count: 4
skills:
- name: Onboard and authenticate against the OneNET open API gateway
  slug: china-mobile-onboard-and-authenticate
  url: https://artifacts.apis.io/china-mobile/skills/china-mobile-onboard-and-authenticate.md
- name: Place a click-to-dial or voice-notification call and track its status
  slug: china-mobile-place-a-click-to-dial-call
  url: https://artifacts.apis.io/china-mobile/skills/china-mobile-place-a-click-to-dial-call.md
- name: Receive OneNET device events over HTTP data push
  slug: china-mobile-receive-device-events
  url: https://artifacts.apis.io/china-mobile/skills/china-mobile-receive-device-events.md
- name: Register a device and read or control it through the thing model
  slug: china-mobile-register-and-control-a-device
  url: https://artifacts.apis.io/china-mobile/skills/china-mobile-register-and-control-a-device.md
slug: china-mobile
tags:
- Telecommunications
- China
- Mobile Network Operator
- Network APIs
- CAMARA
- GSMA Open Gateway
- IoT
- 5G
- Broadband
- Quality on Demand
- Number Authentication
- Satellite
website: https://www.chinamobileltd.com/
---
