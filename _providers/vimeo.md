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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Vimeo Agentic Access
  operation_count: 17
  slug: vimeo-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- description: AsyncAPI 2.6 specification for Vimeo's documented webhook surface, covering the Vimeo OTT customer and subscription lifecycle topics (customer.created, customer.product.renewed, customer.tvod.created,
  name: Vimeo Webhooks
  slug: webhooks
- baseURL: https://api.vimeo.com
  baseurl_source: declared
  description: The Albums API from Vimeo — 2 operation(s) for albums.
  name: Vimeo Albums API
  phrasing_intents:
  - id: listUserAlbums
    intent: List a user's albums
    question: Which albums has a user created?
  - id: createUserAlbum
    intent: Create an album for a user
    question: How do I create a new album for a user?
  - id: getUserAlbum
    intent: Get one of a user's albums
    question: What are the details of a single album?
  - id: deleteUserAlbum
    intent: Delete an album
    question: How do I delete an album?
  phrasing_ops: 4
  slug: vimeo-albums-api
- baseURL: https://api.vimeo.com
  baseurl_source: declared
  description: The Channels API from Vimeo — 3 operation(s) for channels.
  name: Vimeo Channels API
  phrasing_intents:
  - id: listChannels
    intent: List channels
    question: Which channels exist on my Vimeo account?
  - id: getChannel
    intent: Get a channel
    question: How do I view the details of one channel?
  - id: listChannelVideos
    intent: List videos in a channel
    question: Which videos are in a particular channel?
  phrasing_ops: 3
  slug: vimeo-channels-api
- baseURL: https://api.vimeo.com
  baseurl_source: declared
  description: The Users API from Vimeo — 2 operation(s) for users.
  name: Vimeo Users API
  phrasing_intents:
  - id: getAuthenticatedUser
    intent: Get the user behind the access token
    question: Which Vimeo user is my access token signed for?
  - id: editAuthenticatedUser
    intent: Edit the user behind the access token
    question: Can I update my own profile details?
  - id: getUser
    intent: Get another Vimeo user
    question: Can I look up a user by their ID?
  phrasing_ops: 3
  slug: vimeo-users-api
- baseURL: https://api.vimeo.com
  baseurl_source: declared
  description: The Videos API from Vimeo — 3 operation(s) for videos.
  name: Vimeo Videos API
  phrasing_intents:
  - id: listMyVideos
    intent: List my videos
    question: Which videos have I uploaded to Vimeo?
  - id: uploadVideo
    intent: Upload a video
    question: How do I upload a video to my own account?
  - id: listUserVideos
    intent: List another user's videos
    question: Can I list the videos a different user has uploaded?
  - id: uploadUserVideo
    intent: Upload a video for another user
    question: Can I upload a video on behalf of a different user?
  - id: getVideo
    intent: Get a video
    question: How do I look up one video by its ID?
  - id: editVideo
    intent: Edit a video
    question: Can I change the title or description of an existing video?
  - id: deleteVideo
    intent: Delete a video
    question: How do I delete a video from my account?
  phrasing_ops: 7
  slug: vimeo-videos-api
artifact_total: 18
collections:
- collection_type: open
  name: Vimeo Albums API
  slug: open-vimeo-albums-api
- collection_type: open
  name: Vimeo Webhooks API
  slug: open-vimeo-asyncapi
- collection_type: open
  name: Vimeo Albums Channels API
  slug: open-vimeo-channels-api
- collection_type: open
  name: Vimeo Albums Users API
  slug: open-vimeo-users-api
- collection_type: open
  name: Vimeo Albums Videos API
  slug: open-vimeo-videos-api
- collection_type: open
  name: Vimeo API
  slug: open-vimeo
common:
- group: other
  href: https://artifacts.apis.io/vimeo/capabilities/vimeo-capability-edges.yml
  title: Vimeo Business Capability Map
  type: CapabilityMap
  url: capabilities/vimeo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vimeo/agentic-access/vimeo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vimeo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vimeo/security/vimeo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vimeo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vimeo/security/vimeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vimeo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vimeo/authentication/vimeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vimeo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vimeo/scopes/vimeo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vimeo-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vimeo
- group: company
  title: ''
  type: Website
  url: https://vimeo.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.vimeo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.vimeo.com/
- group: start
  title: ''
  type: Signup
  url: https://vimeo.com/join
- group: commercial
  title: ''
  type: Pricing
  url: https://vimeo.com/upgrade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vimeo
- group: company
  title: ''
  type: Blog
  url: https://vimeo.com/blog/feed
created: '2026-05-11'
description: Vimeo is a video hosting, creation, and streaming platform for creators, businesses, and enterprises that provides ad-free video hosting, live streaming, video editing, analytics, and OTT distribution. The Vimeo REST API enables programmatic upload, management, embedding, and analytics of videos, albums, channels, groups, and users using Bearer token (OAuth 2.0) authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vimeo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.vimeo.com over HTTP.
  name: Vimeo MCP Server
  slug: vimeo
modified: '2026-05-30'
name: Vimeo
nav: Providers
network: true
overview: 'Vimeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Webhooks, Albums API, Channels API, and 2 more. Tagged areas include Video, Streaming, Video Hosting, Live Streaming, and Media.


  The Vimeo catalog on APIs.io includes 1 Spectral governance ruleset.


  Vimeo''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, and 9 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Vimeo API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: vimeo-rules
scopes:
- name: Vimeo Scopes
  scope_count: 6
  slug: vimeo-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 54.8
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vimeo/vimeo-2026-06-20T201045.png
security:
- kind: authentication
  name: Vimeo Authentication
  slug: vimeo-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Vimeo Domain Security
  slug: vimeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vimeo Vulnerability Disclosure
  slug: vimeo-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: vimeo
tags:
- Video
- Streaming
- Video Hosting
- Live Streaming
- Media
- OTT
website: https://vimeo.com
---
