---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Cloud-based REST API for controlling Sonos players and groups: playback, volume, grouping, favorites, playlists, home theater, audio clips, and cloud-queue playback sessions, with OAuth 2.0 auth and e'
  name: Sonos Control API
  slug: sonos-control-api
artifact_total: 8
asyncapis:
- description: ''
  name: Sonos Events Webhooks
  slug: sonos-events-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.sonos.com/en-us/blog
- group: company
  title: ''
  type: Website
  url: https://www.sonos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sonos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sonos.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sonos.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sonos.com/docs/authorize
- group: start
  title: ''
  type: SignUp
  url: https://developer.sonos.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sonos.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonos.com/
- group: design
  href: https://artifacts.apis.io/sonos/lifecycle/sonos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonos-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/sonos/authentication/sonos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sonos/scopes/sonos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sonos-scopes.yml
- group: design
  href: https://artifacts.apis.io/sonos/conventions/sonos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonos-conventions.yml
- group: design
  href: https://artifacts.apis.io/sonos/asyncapi/sonos-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sonos-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sonos/well-known/sonos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonos-well-known.yml
- group: design
  href: https://artifacts.apis.io/sonos/conformance/sonos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonos-conformance.yml
- group: design
  href: https://artifacts.apis.io/sonos/errors/sonos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonos/data-model/sonos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonos-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sonos/mcp/sonos-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sonos-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sonos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/sonos/security/sonos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonos-domain-security.yml
created: '2026-07-17'
description: Sonos is a consumer audio company whose wireless home-sound systems are controlled programmatically through the Sonos Control API — a cloud-based REST API that lets third-party integrations discover a household's players and groups and drive playback, volume, grouping, favorites, playlists, home theater options, audio clips, and cloud-queue sessions. The API authenticates with OAuth 2.0 (authorization code grant) using the single playback-control-all scope, is organized into per-resource namespaces (households, groups, groupVolume, playback, playbackMetadata, playbackSession, playerVolume, favorites, playlists, audioClip, homeTheater), and delivers real-time state through an event-subscription (webhook callback) model.
image: https://www.sonos.com/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Sonos
nav: Providers
network: true
overview: 'Sonos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Audio, Music, and Smart Home.


  The Sonos catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sonos'' developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, authentication, and 15 more developer resources.'
random_paper: 2
scopes:
- name: Sonos Scopes
  scope_count: 1
  slug: sonos-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 33.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sonos/sonos-2026-09-02T160228.png
security:
- kind: authentication
  name: Sonos Authentication
  slug: sonos-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sonos Domain Security
  slug: sonos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Announce an audio clip on a Sonos player
  slug: sonos-audio-clip
  url: https://artifacts.apis.io/sonos/skills/sonos-audio-clip.md
- name: Control playback on a Sonos group
  slug: sonos-control-playback
  url: https://artifacts.apis.io/sonos/skills/sonos-control-playback.md
- name: Play a favorite or playlist on Sonos
  slug: sonos-play-favorite
  url: https://artifacts.apis.io/sonos/skills/sonos-play-favorite.md
slug: sonos
tags:
- Company
- Consumer
- Audio
- Music
- Smart Home
- IoT
- Streaming
- Speakers
- Home Automation
- Voice
website: https://www.sonos.com/
---
