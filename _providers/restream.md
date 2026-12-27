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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Restream Agentic Access
  operation_count: 14
  slug: restream-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- description: 'WebSocket API for real-time streaming status updates. Connect to wss://streaming.api.restream.io/ws with an OAuth access token to receive incoming and outgoing stream events, platform status updates, '
  name: Restream Streaming Updates API
  slug: restream-streaming-updates-api
- description: 'WebSocket API for accessing and managing Restream Chat. Receive real-time chat messages from all connected streaming platforms (Twitch, YouTube, Facebook, Discord, LinkedIn, DLive) in a unified event '
  name: Restream Chat API
  slug: restream-chat-api
- baseURL: https://api.restream.io/v2
  baseurl_source: declared
  description: Channel management and configuration
  name: Restream Channels API
  phrasing_intents:
  - id: listChannels
    intent: List all my channels
    question: Which channels do I have set up on Restream?
  - id: getChannel
    intent: Get a channel
    question: What are the settings of one of my channels?
  - id: updateChannel
    intent: Enable or rename a channel
    question: Can I rename a channel or turn it on and off?
  - id: getChannelMeta
    intent: Get a channel's stream metadata
    question: What title, description and tags are set on a channel?
  - id: updateChannelMeta
    intent: Set a channel's stream title and tags
    question: Can I change the stream title or tags on a channel?
  phrasing_ops: 5
  slug: restream-channels-api
- baseURL: https://api.restream.io/v2
  baseurl_source: declared
  description: Live event management and scheduling
  name: Restream Events API
  phrasing_intents:
  - id: listUpcomingEvents
    intent: List my upcoming live events
    question: What live events do I have scheduled before today?
  - id: listInProgressEvents
    intent: List my live events in progress
    question: Which of my live events are currently streaming?
  - id: listEventHistory
    intent: List my historical live events
    question: What live events have I streamed in the past?
  - id: getEvent
    intent: Get a live event's details
    question: Can I see the details of one specific live event?
  - id: getEventStreamKey
    intent: Get a live event's stream key
    question: Where do I find the stream key for a live event?
  phrasing_ops: 5
  slug: restream-events-api
- baseURL: https://api.restream.io/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Public platform information
  name: Restream Platforms API
  phrasing_intents:
  - id: listPlatforms
    intent: List all supported streaming platforms
    question: Which platforms can I stream to with Restream?
  phrasing_ops: 1
  slug: restream-platforms-api
- baseURL: https://api.restream.io/v2
  baseurl_source: declared
  description: Stream key and SRT URL management
  name: Restream Stream Keys API
  phrasing_intents:
  - id: getStreamKey
    intent: Get my stream key and SRT URL
    question: Where do I find the stream key and SRT URL for my live stream?
  phrasing_ops: 1
  slug: restream-stream-keys-api
- baseURL: https://api.restream.io/v2
  baseurl_source: declared
  description: User profile and account management
  name: Restream User API
  phrasing_intents:
  - id: getUserProfile
    intent: Get my user profile
    question: What are my user details in Restream?
  - id: refreshToken
    intent: Refresh an OAuth refresh token
    question: How do I get a new access token when my OAuth token expires?
  phrasing_ops: 2
  slug: restream-user-api
- baseURL: https://api.restream.io
  baseurl_source: declared
  description: Restream API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Restream API
  slug: restream-api
artifact_total: 39
collections:
- collection_type: postman
  name: Restream Channels API
  slug: postman-restream-channels-api
- collection_type: postman
  name: Restream Channels Events API
  slug: postman-restream-events-api
- collection_type: postman
  name: Restream Channels Platforms API
  slug: postman-restream-platforms-api
- collection_type: postman
  name: Restream Channels Stream Keys API
  slug: postman-restream-stream-keys-api
- collection_type: postman
  name: Restream Channels User API
  slug: postman-restream-user-api
- collection_type: open
  name: Restream Channels API
  slug: open-restream-channels-api
- collection_type: open
  name: Restream Channels Events API
  slug: open-restream-events-api
- collection_type: open
  name: Restream Channels Platforms API
  slug: open-restream-platforms-api
- collection_type: open
  name: Restream Channels Stream Keys API
  slug: open-restream-stream-keys-api
- collection_type: open
  name: Restream Channels User API
  slug: open-restream-user-api
- collection_type: open
  name: Restream API
  slug: open-restream
common:
- group: other
  href: https://artifacts.apis.io/restream/capabilities/restream-capability-edges.yml
  title: Restream Business Capability Map
  type: CapabilityMap
  url: capabilities/restream-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/restream/plans/restream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restream/rate-limits/restream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restream-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/restream/finops/restream-finops.yml
  title: ''
  type: FinOps
  url: finops/restream-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/restream/overview
- group: agent
  href: https://artifacts.apis.io/restream/agentic-access/restream-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/restream-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/restream/security/restream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/restream/authentication/restream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restream-authentication.yml
- group: auth
  href: https://artifacts.apis.io/restream/scopes/restream-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/restream-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/restreamio
- group: commercial
  title: ''
  type: TermsOfService
  url: https://restream.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://restream.io/privacy-policy
- group: start
  title: ''
  type: Signup
  url: https://restream.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.restream.io/login
- group: company
  title: ''
  type: Blog
  url: https://restream.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://restream.io/pricing
- group: company
  title: ''
  type: Website
  url: https://restream.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.restream.io
- group: auth
  title: ''
  type: Authentication
  url: https://developers.restream.io/guide/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/restreamio
- group: build
  title: ''
  type: Integrations
  url: https://restream.io/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.restream.io/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://developers.restream.io/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.restream.io/guide/getting-started
- group: docs
  title: Restream MCP Docs
  type: Documentation
  url: https://restream.io/mcp/docs
- group: operate
  title: ''
  type: Support
  url: https://support.restream.io/en
- group: operate
  title: ''
  type: StatusPage
  url: https://status.restream.io
- group: company
  title: ''
  type: About
  url: https://restream.io/about
- group: agent
  title: Restream site llms.txt
  type: LlmsText
  url: https://restream.io/llms.txt
created: '2025-03-15'
description: Restream is a live streaming and multistreaming platform, founded in 2015 in Vinnytsia, Ukraine, that lets creators and businesses broadcast live video simultaneously to YouTube, Twitch, Facebook, LinkedIn, Kick, X and many other destinations, with a browser-based Studio, unified chat, events, clips, recording and analytics. Its developer platform at developers.restream.io offers OAuth 2.0-secured REST APIs for channels, events, clips, storage and Studio assets, WebSocket APIs for real-time streaming updates and chat, and an MCP server for AI agents.
examples:
- key_count: 4
  name: Restream Get Channel Example
  slug: restream-get-channel-example
- key_count: 4
  name: Restream Get Stream Key Example
  slug: restream-get-stream-key-example
- key_count: 4
  name: Restream List Platforms Example
  slug: restream-list-platforms-example
- key_count: 4
  name: Restream Refresh Token Example
  slug: restream-refresh-token-example
finops:
- has_sources: true
  method: generated
  name: Restream Finops
  primary_unit: ''
  service_category: Live Streaming
  slug: restream-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/restream.png
json_schemas:
- name: Channel
  property_count: 7
  slug: restream-channel
- name: Event
  property_count: 7
  slug: restream-event
- name: Platform
  property_count: 4
  slug: restream-platform
json_structures:
- name: Restream Channel Structure
  property_count: 0
  slug: restream-channel-structure
- name: Restream Event Structure
  property_count: 0
  slug: restream-event-structure
jsonld:
- class_count: 19
  name: Restream Context
  property_count: 6
  slug: restream-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.restream.io over HTTP.
  name: Restream MCP Server
  slug: restream
modified: '2026-12-24'
name: Restream
nav: Providers
network: true
overview: 'Restream publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Channels API, Events API, Platforms API, and 5 more. Tagged areas include Broadcast, Chat, Content Delivery, Live Streaming, and Multistreaming.


  The Restream catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Restream''s developer surface includes authentication, signup flow, engineering blog, pricing, documentation, getting-started guide, support, and 22 more developer resources.'
plans:
- name: Restream Plans Pricing
  plan_count: 5
  slug: restream-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Restream Rate Limits
  slug: restream-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Restream — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: restream-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Restream API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: restream-rules
scopes:
- name: Restream Scopes
  scope_count: 7
  slug: restream-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.2
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 53.8
    developer_ergonomics: 40.7
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 16.7
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/restream/restream-2026-06-20T193034.png
security:
- kind: authentication
  name: Restream Authentication
  slug: restream-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Restream Domain Security
  slug: restream-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: restream
tags:
- Broadcast
- Chat
- Content Delivery
- Live Streaming
- Multistreaming
- Video Streaming
- WebSocket
- MCP
website: https://restream.io
---
