---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: SoundCloud Agentic Access
  operation_count: 19
  slug: soundcloud-agentic-access
  summary_line: 19 operations · 12 acting
api_count: 1
apis:
- description: REST API for SoundCloud covering tracks (upload, metadata, stream), users (/me, profiles), playlists (CRUD), search (title/username/description), social (follow, like, comment), and audio playback. OA
  name: SoundCloud API
  slug: platform
- baseURL: https://api.soundcloud.com
  baseurl_source: declared
  description: Playlist CRUD
  name: SoundCloud Playlists API
  phrasing_intents:
  - id: createPlaylist
    intent: Create a playlist
    question: How do I create a new playlist on SoundCloud?
  - id: getPlaylist
    intent: Get a playlist
    question: How do I fetch a playlist by ID?
  - id: updatePlaylist
    intent: Update a playlist
    question: How do I rename or change a playlist's metadata?
  phrasing_ops: 3
  slug: soundcloud-playlists-api
- baseURL: https://api.soundcloud.com
  baseurl_source: declared
  description: Search and resolution
  name: SoundCloud Search API
  phrasing_intents:
  - id: searchTracks
    intent: Search tracks
    question: How do I find tracks by keyword?
  - id: resolveUrl
    intent: Resolve a SoundCloud URL to a resource
    question: How do I turn a SoundCloud URL into a track or user object?
  phrasing_ops: 2
  slug: soundcloud-search-api
- baseURL: https://api.soundcloud.com
  baseurl_source: declared
  description: Follow and like actions
  name: SoundCloud Social API
  phrasing_intents:
  - id: followUser
    intent: Follow a user
    question: How do I follow another SoundCloud user?
  - id: unfollowUser
    intent: Unfollow a user
    question: How do I stop following a user?
  - id: likeTrack
    intent: Like a track
    question: How do I like a track?
  - id: unlikeTrack
    intent: Unlike a track
    question: How do I remove a like from a track?
  - id: likePlaylist
    intent: Like a playlist
    question: How do I like a playlist?
  - id: unlikePlaylist
    intent: Unlike a playlist
    question: How do I remove a like from a playlist?
  phrasing_ops: 6
  slug: soundcloud-social-api
- baseURL: https://api.soundcloud.com
  baseurl_source: declared
  description: Track CRUD, streaming, and comments
  name: SoundCloud Tracks API
  phrasing_intents:
  - id: searchTracks
    intent: Search tracks
    question: How do I find tracks by genre or BPM?
  - id: createTrack
    intent: Upload an audio track
    question: How do I upload a new song with its metadata?
  - id: getTrack
    intent: Get a track
    question: How do I fetch the details of one track?
  - id: updateTrack
    intent: Update a track's metadata and artwork
    question: How do I change the title or artwork of an existing track?
  - id: getTrackStream
    intent: Stream a track
    question: How do I get a streaming link for a track?
  - id: listTrackComments
    intent: List comments on a track
    question: What comments have been left on a track?
  - id: createTrackComment
    intent: Comment on a track
    question: How do I leave a comment on a track?
  phrasing_ops: 7
  slug: soundcloud-tracks-api
- baseURL: https://api.soundcloud.com
  baseurl_source: declared
  description: Authenticated user and profile actions
  name: SoundCloud Users API
  phrasing_intents:
  - id: createOAuthToken
    intent: Get an access token for SoundCloud
    question: How do I get an access token for the SoundCloud API?
  - id: getMe
    intent: Get my SoundCloud profile
    question: What profile details are available for the user I'm authenticated as?
  phrasing_ops: 2
  slug: soundcloud-users-api
artifact_total: 21
collections:
- collection_type: open
  name: SoundCloud Playlists API
  slug: open-soundcloud-playlists-api
- collection_type: open
  name: SoundCloud Playlists Search API
  slug: open-soundcloud-search-api
- collection_type: open
  name: SoundCloud Playlists Social API
  slug: open-soundcloud-social-api
- collection_type: open
  name: SoundCloud Playlists Tracks API
  slug: open-soundcloud-tracks-api
- collection_type: open
  name: SoundCloud Playlists Users API
  slug: open-soundcloud-users-api
- collection_type: open
  name: SoundCloud API
  slug: open-soundcloud
common:
- group: other
  href: https://artifacts.apis.io/soundcloud/capabilities/soundcloud-capability-edges.yml
  title: SoundCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/soundcloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soundcloud/agentic-access/soundcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soundcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soundcloud/security/soundcloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soundcloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soundcloud/security/soundcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soundcloud/authentication/soundcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundcloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soundcloud/scopes/soundcloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soundcloud-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundcloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/soundcloud
- group: company
  title: ''
  type: Website
  url: https://soundcloud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.soundcloud.com/
- group: commercial
  href: https://artifacts.apis.io/soundcloud/plans/soundcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundcloud-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soundcloud/rate-limits/soundcloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soundcloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soundcloud/finops/soundcloud-finops.yml
  title: ''
  type: FinOps
  url: finops/soundcloud-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://soundcloud.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://developers.soundcloud.com/blog/blog.rss
created: '2026-05-08'
description: SoundCloud is a music and audio streaming platform with a developer REST API for tracks, users, playlists, search, comments, likes, and uploads. Authentication is OAuth 2.1 with PKCE; access tokens expire approximately every hour.
finops:
- has_sources: true
  method: generated
  name: SoundCloud Finops
  primary_unit: ''
  service_category: Music Streaming
  slug: soundcloud-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundcloud.png
layout: provider
modified: '2026-05-30'
name: SoundCloud
nav: Providers
network: true
overview: 'SoundCloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Playlists API, Search API, Social API, and 3 more. Tagged areas include Music, Streaming, Audio, OAuth, and Tracks.


  The SoundCloud catalog on APIs.io includes 1 Spectral governance ruleset.


  SoundCloud''s developer surface includes authentication, engineering blog, and 13 more developer resources.'
plans:
- name: SoundCloud Plans Pricing
  plan_count: 2
  slug: soundcloud-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: SoundCloud Rate Limits
  slug: soundcloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SoundCloud API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: soundcloud-rules
scopes:
- name: SoundCloud Scopes
  scope_count: 1
  slug: soundcloud-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: thin
  composite: 32.5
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
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.7
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/soundcloud/soundcloud-2026-06-20T194220.png
security:
- kind: authentication
  name: SoundCloud Authentication
  slug: soundcloud-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SoundCloud Domain Security
  slug: soundcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SoundCloud Vulnerability Disclosure
  slug: soundcloud-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soundcloud
tags:
- Music
- Streaming
- Audio
- OAuth
- Tracks
- Playlists
- Authentication
website: https://soundcloud.com/
---
