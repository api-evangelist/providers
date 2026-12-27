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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 434
  human_in_the_loop: 18
  name: Stream Agentic Access
  operation_count: 659
  slug: getstream-agentic-access
  summary_line: 659 operations · 434 acting · 18 human-in-the-loop
api_count: 7
apis:
- description: 'Build scalable activity feeds and timelines - add activities to feeds, follow and unfollow feeds, aggregate and rank activities, and fan out to followers. Powers social timelines, notification feeds, '
  name: Stream Activity Feeds API
  slug: getstream-activity-feeds-api
- description: Create and manage audio/video calls and livestreams - get-or-create calls, manage call members and permissions, start and stop recording, transcription, and broadcasting. Metered on participant minute
  name: Stream Video and Audio API
  slug: getstream-video-audio-api
- baseURL: https://api.stream-io-api.com
  baseurl_source: declared
  description: The product:common API from Stream — 54 operation(s) for product:common.
  name: Stream Product:common API
  slug: getstream-product-common-api
- baseURL: https://api.stream-io-api.com
  baseurl_source: declared
  description: The product:feeds API from Stream — 69 operation(s) for product:feeds.
  name: Stream Product:feeds API
  slug: getstream-product-feeds-api
- baseURL: https://api.stream-io-api.com
  baseurl_source: declared
  description: The product:moderation API from Stream — 56 operation(s) for product:moderation.
  name: Stream Product:moderation API
  slug: getstream-product-moderation-api
- baseURL: https://api.stream-io-api.com
  baseurl_source: declared
  description: The product:video API from Stream — 121 operation(s) for product:video.
  name: Stream Product:video API
  slug: getstream-product-video-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Application-level utilities such as rate limits and search.
  name: Stream Application API
  slug: getstream-application-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Create and control bulk messaging campaigns.
  name: Stream Campaigns API
  slug: getstream-campaigns-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Query, create, update, truncate, and delete chat channels.
  name: Stream Channels API
  slug: getstream-channels-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Register and manage push notification devices.
  name: Stream Devices API
  slug: getstream-devices-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Query and partially update channel members.
  name: Stream Members API
  slug: getstream-members-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Send, retrieve, update, delete, and search messages and replies.
  name: Stream Messages API
  slug: getstream-messages-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Ban, flag, and mute users, messages, and channels.
  name: Stream Moderation API
  slug: getstream-moderation-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Inspect application permissions.
  name: Stream Permissions API
  slug: getstream-permissions-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Add and remove emoji reactions on messages.
  name: Stream Reactions API
  slug: getstream-reactions-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: List, create, and delete custom roles.
  name: Stream Roles API
  slug: getstream-roles-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Query and retrieve message threads.
  name: Stream Threads API
  slug: getstream-threads-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: Upsert, query, update, deactivate, and reactivate users.
  name: Stream Users API
  slug: getstream-users-api
- baseURL: https://chat.stream-io-api.com
  baseurl_source: declared
  description: The product:chat API from Stream, for product:chat.
  name: Stream Product:chat API
  slug: getstream-product-chat-api
artifact_total: 79
asyncapis:
- description: AsyncAPI 2.6 description of Stream (GetStream.io) Chat's **real-time WebSocket** surface. Unlike the request/response server-side REST API (`https://chat.stream-io-api.com`, modeled in `openapi/getstr
  name: Stream Chat Realtime WebSocket API
  slug: getstream-asyncapi
- description: AsyncAPI description of the Stream (GetStream) Chat realtime WebSocket API. Clients connect to `wss://chat.stream-io-api.com/connect` with a JWT user token and receive a stream of JSON events. Event t
  name: Stream Chat WebSocket API
  slug: stream-io-asyncapi
collections:
- collection_type: open
  name: Stream Chat API (Server-side REST) Application API
  slug: open-getstream-application-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Campaigns API
  slug: open-getstream-campaigns-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Channels API
  slug: open-getstream-channels-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Devices API
  slug: open-getstream-devices-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Members API
  slug: open-getstream-members-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Messages API
  slug: open-getstream-messages-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Moderation API
  slug: open-getstream-moderation-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Permissions API
  slug: open-getstream-permissions-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Reactions API
  slug: open-getstream-reactions-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Roles API
  slug: open-getstream-roles-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Threads API
  slug: open-getstream-threads-api
- collection_type: open
  name: Stream Chat API (Server-side REST) Application Users API
  slug: open-getstream-users-api
- collection_type: open
  name: Stream Chat API (Server-side REST)
  slug: open-getstream
common:
- group: operate
  href: https://artifacts.apis.io/getstream/changelog/getstream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getstream-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://getstream.io/signin/
- group: design
  href: https://artifacts.apis.io/getstream/rules/getstream-rules.yml
  title: ''
  type: Spectral
  url: rules/getstream-rules.yml
- group: design
  href: https://artifacts.apis.io/getstream/rules/getstream-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/getstream-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/getstream/json-ld/getstream-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getstream-context.jsonld
- group: design
  href: https://artifacts.apis.io/getstream/vocabulary/getstream-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getstream-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getstream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/getstream/asyncapi/getstream-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/getstream-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/getstream/data-model/getstream-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getstream-data-model.yml
- group: design
  href: https://artifacts.apis.io/getstream/errors/getstream-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getstream-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getstream/conformance/getstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getstream-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getstream/llms/getstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getstream-llms.txt
- group: other
  href: https://artifacts.apis.io/getstream/hosts/getstream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getstream-hosts.yml
- group: other
  href: https://artifacts.apis.io/getstream/vendors/getstream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getstream-vendors.yml
- group: build
  href: https://artifacts.apis.io/getstream/packages/getstream-packages.yml
  title: ''
  type: Packages
  url: packages/getstream-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://getstream.io/glossary/webhook/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getstream.io/
- group: auth
  title: ''
  type: Security
  url: https://getstream.io/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getstream.io/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getstream.io/chat/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://getstream.io/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://getstream.io/blog/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://getstream.io/activity-feeds/docs/javascript
- group: other
  href: https://artifacts.apis.io/getstream/capabilities/getstream-capability-edges.yml
  title: Stream Business Capability Map
  type: CapabilityMap
  url: capabilities/getstream-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getstream/agentic-access/getstream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getstream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/getstream/security/getstream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getstream-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getstream/security/getstream-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getstream-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getstream/security/getstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getstream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/getstream/authentication/getstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getstream-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetStream
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getstream
- group: company
  title: ''
  type: Website
  url: https://getstream.io
- group: docs
  title: ''
  type: Documentation
  url: https://getstream.io/chat/docs/
- group: commercial
  href: https://artifacts.apis.io/getstream/plans/getstream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getstream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getstream/rate-limits/getstream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getstream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getstream/finops/getstream-finops.yml
  title: ''
  type: FinOps
  url: finops/getstream-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://getstream.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/getstream/compliance/getstream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getstream-compliance.yml
- group: docs
  title: ''
  type: Documentation
  url: https://getstream.io/docs/
- group: company
  title: ''
  type: Blog
  url: https://getstream.io/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/video-audit-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/stream-ios-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/universal-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/Agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/stream-chat-flutter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/stream-agents-android
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/stream-agents-swift
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/gemini-demo-frontend
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getstream/stream-chat-flutter-ai
coverage:
  checked: '2026-12-09'
  detail: API documentation pages (e.g., https://getstream.io/activity-feeds/docs/) present a signup link and do not expose an OpenAPI spec without authentication.
  evidence:
  - status: 200
    url: https://getstream.io/activity-feeds/docs/
  reason: auth-required
  state: gated
created: '2026-07-03'
description: Stream (GetStream.io) provides scalable, API-first infrastructure for in-app chat messaging, activity feeds, audio/video calling and livestreaming, and AI moderation. The server-side platform is a documented REST API (base https://chat.stream-io-api.com for Chat) with JWT authentication, complemented by client SDKs that open a persistent WebSocket connection to receive real-time events - message.new, typing.start, user.presence.changed, reaction.new, notification.* and periodic health.check heartbeats. Products are metered on monthly active users (Chat) and participant minutes (Video), with Free/Maker, Standard (Startup) and Enterprise tiers.
finops:
- has_sources: true
  method: derived
  name: Stream Finops
  primary_unit: mau
  service_category: ''
  slug: getstream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getstream.png
json_schemas:
- name: Activity Request
  property_count: 26
  slug: getstream-add-activity-request
- name: Add Comment Request
  property_count: 15
  slug: getstream-add-comment-request
- name: ChannelsResponse
  property_count: 2
  slug: getstream-channels-response
- name: CheckPushRequest
  property_count: 10
  slug: getstream-check-push-request
- name: CheckRequest
  property_count: 12
  slug: getstream-check-request
- name: Create Poll Request
  property_count: 13
  slug: getstream-create-poll-request
- name: DeleteUsersRequest
  property_count: 8
  slug: getstream-delete-users-request
- name: Device
  property_count: 4
  slug: getstream-device
- name: Follow Request
  property_count: 11
  slug: getstream-follow-request
- name: Get OG Attachment
  property_count: 23
  slug: getstream-get-ogresponse
- name: Message
  property_count: 9
  slug: getstream-message
- name: QueryCallMembersRequest
  property_count: 7
  slug: getstream-query-call-members-request
- name: QueryCallsRequest
  property_count: 5
  slug: getstream-query-calls-request
- name: QueryChannelsRequest
  property_count: 7
  slug: getstream-query-channels-request
- name: QueryModerationRulesResponse
  property_count: 10
  slug: getstream-query-moderation-rules-response
- name: SendMessageRequest
  property_count: 1
  slug: getstream-send-message-request
- name: SharedLocationResponse
  property_count: 12
  slug: getstream-shared-location-response
- name: SIPInboundRoutingRuleRequest
  property_count: 9
  slug: getstream-sipinbound-routing-rule-request
- name: SIPInboundRoutingRuleResponse
  property_count: 13
  slug: getstream-sipinbound-routing-rule-response-2
- name: SIPInboundRoutingRuleResponse
  property_count: 13
  slug: getstream-sipinbound-routing-rule-response
- name: SubmitActionRequest
  property_count: 22
  slug: getstream-submit-action-request
- name: SubmitModerationFeedbackRequest
  property_count: 9
  slug: getstream-submit-moderation-feedback-request
- name: UpdateActivityPartialRequest
  property_count: 9
  slug: getstream-update-activity-partial-request
- name: UpdateActivityRequest
  property_count: 23
  slug: getstream-update-activity-request
- name: UpdateAppRequest
  property_count: 51
  slug: getstream-update-app-request
- name: Update Follow Request
  property_count: 12
  slug: getstream-update-follow-request
- name: UpdateSIPInboundRoutingRuleRequest
  property_count: 9
  slug: getstream-update-sipinbound-routing-rule-request
- name: UpsertConfigRequest
  property_count: 19
  slug: getstream-upsert-config-request
- name: UpsertModerationRuleRequest
  property_count: 14
  slug: getstream-upsert-moderation-rule-request
- name: User
  property_count: 7
  slug: getstream-user
jsonld:
- class_count: 120
  name: Getstream Context
  property_count: 452
  slug: getstream-context
layout: provider
modified: '2026-07-03'
name: Stream
nav: Providers
network: true
overview: 'Stream publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Product:common API, Product:feeds API, Product:moderation API, and 16 more. Tagged areas include Chat, Messaging, Activity Feeds, Video, and Audio.


  The Stream catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Stream''s developer surface includes changelog, pricing, getting-started guide, authentication, documentation, engineering blog, and 44 more developer resources.'
plans:
- name: Stream Plans Pricing
  plan_count: 4
  slug: getstream-plans-pricing
- name: Stream Price Estimates
  plan_count: 0
  slug: getstream-price-estimates
random_paper: 12
rate_limits:
- limit_count: 4
  name: Stream Rate Limits
  slug: getstream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Stream — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: getstream-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Stream API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 16
  slug: getstream-rules
score:
  band: exemplar
  composite: 73.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 61.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.94
  coverage:
    artifact_dirs: 38
    catalog_earned: 83.8
    catalog_earned_first_party: 12.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 50.6
    discoverability: 80.4
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 73.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.6
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/getstream/getstream-2026-07-25T215745.png
security:
- kind: authentication
  name: Stream Authentication
  slug: getstream-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Stream Domain Security
  slug: getstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stream Vulnerability Disclosure
  slug: getstream-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Stream Trust Center
  slug: getstream-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: getstream-add-activity-and-query
  slug: getstream-add-activity-and-query
  url: https://artifacts.apis.io/getstream/skills/getstream-add-activity-and-query.md
- name: getstream-create-or-update-channel
  slug: getstream-create-or-update-channel
  url: https://artifacts.apis.io/getstream/skills/getstream-create-or-update-channel.md
- name: getstream-send-and-retrieve-message
  slug: getstream-send-and-retrieve-message
  url: https://artifacts.apis.io/getstream/skills/getstream-send-and-retrieve-message.md
slug: getstream
tags:
- Chat
- Messaging
- Activity Feeds
- Video
- Audio
- Moderation
- WebSocket
- Real-Time
- SDK
website: https://getstream.io
---
