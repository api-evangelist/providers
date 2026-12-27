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
  band: agent-aware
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
  score: 20.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: CometChat Agentic Access
  operation_count: 52
  slug: cometchat-agentic-access
  summary_line: 52 operations · 33 acting
api_count: 1
apis:
- description: Client SDKs (JavaScript, React, React Native, Android, iOS, Flutter, Ionic) connect over a managed WebSocket layer for realtime message delivery, typing indicators, presence, and read receipts. The so
  name: CometChat Realtime & Client SDK
  slug: cometchat-realtime-sdk
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Per-user authentication tokens for SDK login
  name: CometChat Auth Tokens API
  slug: cometchat-auth-tokens-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Ban and unban users from groups
  name: CometChat Banned Users API
  slug: cometchat-banned-users-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Block and unblock users
  name: CometChat Blocked Users API
  slug: cometchat-blocked-users-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: List conversations and manage read/delivered state
  name: CometChat Conversations API
  slug: cometchat-conversations-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: User-to-user friend relationships
  name: CometChat Friends API
  slug: cometchat-friends-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Add, list, kick, and scope group members
  name: CometChat Group Members API
  slug: cometchat-group-members-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Create and manage groups
  name: CometChat Groups API
  slug: cometchat-groups-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Send, list, edit, and delete messages
  name: CometChat Messages API
  slug: cometchat-messages-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Add and remove message reactions
  name: CometChat Reactions API
  slug: cometchat-reactions-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Custom roles and permissions
  name: CometChat Roles API
  slug: cometchat-roles-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Create and manage app users
  name: CometChat Users API
  slug: cometchat-users-api
- baseURL: https://{appId}.api-{region}.cometchat.io/v3
  baseurl_source: declared
  description: Register webhooks and manage event triggers
  name: CometChat Webhooks API
  slug: cometchat-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: CometChat REST Management Auth Tokens API
  slug: open-cometchat-auth-tokens-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Banned Users API
  slug: open-cometchat-banned-users-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Blocked Users API
  slug: open-cometchat-blocked-users-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Conversations API
  slug: open-cometchat-conversations-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Friends API
  slug: open-cometchat-friends-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Group Members API
  slug: open-cometchat-group-members-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Groups API
  slug: open-cometchat-groups-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Messages API
  slug: open-cometchat-messages-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Reactions API
  slug: open-cometchat-reactions-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Roles API
  slug: open-cometchat-roles-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Users API
  slug: open-cometchat-users-api
- collection_type: open
  name: CometChat REST Management Auth Tokens Webhooks API
  slug: open-cometchat-webhooks-api
- collection_type: open
  name: CometChat REST Management API
  slug: open-cometchat
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cometchat.com/pricing
- group: other
  href: https://artifacts.apis.io/cometchat/capabilities/cometchat-capability-edges.yml
  title: CometChat Business Capability Map
  type: CapabilityMap
  url: capabilities/cometchat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cometchat/agentic-access/cometchat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cometchat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cometchat/security/cometchat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cometchat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cometchat/authentication/cometchat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cometchat-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cometchat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cometchat
- group: company
  title: ''
  type: Website
  url: https://www.cometchat.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cometchat.com/docs
- group: commercial
  href: https://artifacts.apis.io/cometchat/plans/cometchat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cometchat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cometchat/rate-limits/cometchat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cometchat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cometchat/finops/cometchat-finops.yml
  title: ''
  type: FinOps
  url: finops/cometchat-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cometchat.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cometchat/cometchat-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cometchat/cometchat-replit-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cometchat/cometchat-vercel-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cometchat/cometchat-cursor-plugin
created: '2026-06-20'
description: CometChat is an in-app messaging platform offering chat, voice, and video SDKs plus a server-side REST Management API. The REST API (v3) manages users, auth tokens, groups, group members, messages, conversations, reactions, roles, and webhooks for an app, while client SDKs and a managed realtime WebSocket layer deliver one-to-one and group conversations, presence, and calling.
finops:
- has_sources: true
  method: generated
  name: CometChat Finops
  primary_unit: ''
  service_category: Communication and Messaging
  slug: cometchat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cometchat.png
layout: provider
modified: '2026-06-20'
name: CometChat
nav: Providers
network: true
overview: 'CometChat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Auth Tokens API, Banned Users API, Blocked Users API, and 10 more. Tagged areas include Chat, Messaging, Voice, Video, and SDK.


  The CometChat catalog on APIs.io includes 1 Spectral governance ruleset.


  CometChat''s developer surface includes pricing, authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: CometChat Plans Pricing
  plan_count: 4
  slug: cometchat-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: CometChat Rate Limits
  slug: cometchat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: CometChat API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: cometchat-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cometchat/cometchat-2026-06-20T174808.png
security:
- kind: authentication
  name: CometChat Authentication
  slug: cometchat-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CometChat Domain Security
  slug: cometchat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cometchat
tags:
- Chat
- Messaging
- Voice
- Video
- SDK
- Real-Time
website: https://www.cometchat.com
---
