---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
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
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 1
  name: KOOK Agentic Access
  operation_count: 51
  slug: kook-agentic-access
  summary_line: 51 operations · 34 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://www.kookapp.cn/api/v3
  baseurl_source: declared
  description: 使用Websocket或Webhook将Bot连接至服务器
  name: KOOK 将Bot连接到 KOOK 服务器 API
  phrasing_intents:
  - id: getConnectWebsocket
    intent: Connect to KOOK over WebSocket
    question: How do I connect my bot to KOOK servers with a WebSocket?
  - id: getConnectWebhook
    intent: Connect to KOOK over Webhook
    question: How do I connect my bot to KOOK servers with a Webhook?
  phrasing_ops: 2
  slug: kook-bot-kook-api
- baseURL: https://www.kookapp.cn/api/v3
  baseurl_source: declared
  description: '{''$ref'': ''./descriptions/_index.yaml#/event''}'
  name: KOOK 事件通知介绍 API
  phrasing_intents:
  - id: postEvent
    intent: Send an event notification
    question: How do I send an event notification to KOOK?
  - id: getIntimacy
    intent: Get a user's intimacy score
    question: What intimacy score does a user have?
  - id: updateIntimacy
    intent: Update a user's intimacy score
    question: How do I increase a user's intimacy score?
  - id: getJoinedGuilds
    intent: List servers a user has joined
    question: Which servers has the current user joined?
  - id: getJoinedGuildsOld
    intent: List servers a user has joined (legacy)
    question: Is there an older endpoint for joined servers?
  - id: changeUserNickname
    intent: Change a user's nickname in a server
    question: How do I change a user's nickname in a server?
  - id: leaveGuild
    intent: Leave a server
    question: How do I leave a server?
  - id: kickUserById
    intent: Kick a user from a server
    question: How do I kick a user out of a server?
  phrasing_ops: 46
  slug: kook-default-api
- baseURL: https://www.kookapp.cn/api/v3
  baseurl_source: declared
  description: Gateway接口
  name: KOOK Gateway接口 API
  phrasing_intents:
  - id: getIndex
    intent: Get the gateway connection address
    question: Where do I connect my client to the KOOK gateway?
  phrasing_ops: 1
  slug: kook-gateway-api
- baseURL: https://www.kookapp.cn/api/v3
  baseurl_source: declared
  description: '{''$ref'': ''./descriptions/_index.yaml#/kmarkdown-card''}'
  name: KOOK K Markdown与卡片消息 API
  phrasing_intents:
  - id: postKmarkdown
    intent: Send a KMarkdown message in an event
    question: How do I send a formatted KMarkdown message in a KOOK event?
  - id: postCardMessage
    intent: Send a card message in an event
    question: How do I send a card message in a KOOK event?
  phrasing_ops: 2
  slug: kook-kmarkdown-api
artifact_total: 8
asyncapis:
- description: ''
  name: Kook Webhooks
  slug: kook-webhooks
common:
- group: other
  href: https://artifacts.apis.io/kook/capabilities/kook-capability-edges.yml
  title: KOOK Business Capability Map
  type: CapabilityMap
  url: capabilities/kook-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kook/agentic-access/kook-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kook-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kook/rules/kook-rules.yml
  title: ''
  type: Spectral
  url: rules/kook-rules.yml
- group: design
  href: https://artifacts.apis.io/kook/vocabulary/kook-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kook-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kook/asyncapi/kook-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kook-webhooks.yml
- group: design
  href: https://artifacts.apis.io/kook/conformance/kook-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kook-conformance.yml
- group: other
  href: https://artifacts.apis.io/kook/hosts/kook-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kook-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.kookapp.cn/app/login
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kookapp.cn/
- group: auth
  href: https://artifacts.apis.io/kook/security/kook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kookapp.cn/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kookapp.cn/developer.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.kookapp.cn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kookapp.cn/protocol.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kookapp.cn/privacy.html
- group: operate
  title: ''
  type: Contact
  url: https://www.kookapp.cn/contact.html
- group: company
  title: ''
  type: Careers
  url: https://www.kookapp.cn/join.html
- group: commercial
  href: https://artifacts.apis.io/kook/terms/kook-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kook-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kook/privacy/kook-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kook-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kook/eligibility/kook-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kook-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kook/data-license/kook-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kook-data-license.yml
created: '2026-10-26'
description: KOOK is a voice communication platform designed for gamers and communities, offering high-quality audio, low latency, and features such as server creation, screen sharing, and noise reduction. It supports PC, Android, iOS, and web clients, enabling users to create themed servers for gaming, music, reading, language exchange, and more, fostering seamless real-time interaction across devices.
image: https://img.kookapp.cn/assets/logo_1024.png
layout: provider
modified: '2026-10-26'
name: KOOK
nav: Providers
network: true
overview: 'KOOK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including 将Bot连接到 KOOK 服务器 API, 事件通知介绍 API, Gateway接口 API, and 1 more. Tagged areas include Company, Voice Communication, Gaming, Community, and Real-Time.


  The KOOK catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  KOOK''s developer surface includes documentation and 20 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: KOOK API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: kook-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 48.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kook/kook-2026-11-03T134522.png
security:
- kind: domain-security
  name: KOOK Domain Security
  slug: kook-domain-security
  summary_line: TLSv1.2
slug: kook
tags:
- Company
- Voice Communication
- Gaming
- Community
- Real-Time
website: https://www.kookapp.cn/
---
