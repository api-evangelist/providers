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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://feed.fusion.tempus-ex.com/v2/
  baseurl_source: declared
  description: 'FusionFeed aggregates sports data and media (schedules, rosters, official and automated statistics, telemetry, scoreboard, and live/VOD video) into a single GraphQL-first API (with an interchangeable '
  name: FusionFeed
  slug: fusionfeed
artifact_total: 7
asyncapis:
- description: Live push of sports data from FusionFeed over WebSocket. Subscriptions use the graphql-ws protocol (legacy subscriptions-transport-ws is also supported). Authentication is provided in the connection-i
  name: FusionFeed Realtime (GraphQL Subscriptions)
  slug: tempus-ex-fusionfeed-asyncapi
common:
- group: auth
  href: https://artifacts.apis.io/tempus-ex/security/tempus-ex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempus-ex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempus-ex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tempus-ex.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tempus-ex.com/fusionfeed
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tempus-ex.com/fusionfeed/graphql/explorer-and-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tempus-ex.com/fusionfeed
- group: operate
  title: ''
  type: Support
  url: mailto:support@tempus-ex.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tempus-ex
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tempus-ex.com
- group: operate
  href: https://artifacts.apis.io/tempus-ex/lifecycle/tempus-ex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tempus-ex-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/tempus-ex/authentication/tempus-ex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tempus-ex-authentication.yml
- group: design
  href: https://artifacts.apis.io/tempus-ex/conventions/tempus-ex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tempus-ex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tempus-ex/rate-limits/tempus-ex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tempus-ex-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tempus-ex/lifecycle/tempus-ex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tempus-ex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tempus-ex/errors/tempus-ex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tempus-ex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tempus-ex/conformance/tempus-ex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempus-ex-conformance.yml
- group: design
  href: https://artifacts.apis.io/tempus-ex/data-model/tempus-ex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tempus-ex-data-model.yml
- group: docs
  href: https://artifacts.apis.io/tempus-ex/asyncapi/tempus-ex-fusionfeed-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/tempus-ex-fusionfeed-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/tempus-ex/mcp/tempus-ex-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tempus-ex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tempus-ex/llms/tempus-ex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tempus-ex-llms.txt
- group: agent
  href: https://artifacts.apis.io/tempus-ex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Tempus Ex is a sports data and media technology company (part of Infinite Athlete) whose FusionFeed API aggregates data and media from many on-site sources into a single API for gridiron football (NFL and NCAA) and association football (soccer). FusionFeed provides schedules, game-by-game rosters, official and AI-automated statistics, low-latency X/Y telemetry for players, officials and the ball, scoreboard data, and live/VOD video (HLS and sub-second SRT) including computer-vision products such as bounding boxes, skeletal pose estimation, camera calibration and virtual FusionCams. The API is offered as a GraphQL-first interface (with WebSocket subscriptions via graphql-ws) and an interchangeable REST interface, both versioned under /v2/, with a Fusion Query Language (FQL) for powerful play/event search.
image: https://docs.tempus-ex.com/images/fusionfeed.svg
layout: provider
modified: '2026-07-21'
name: Tempus Ex
nav: Providers
network: true
overview: 'Tempus Ex is listed with 1 API on the [APIs.io](https://apis.io/) network: FusionFeed. Tagged areas include Company, Sports Data, Sports, Video, and Streaming.


  The Tempus Ex catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Tempus Ex''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 16 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 0
  name: Tempus Ex Rate Limits
  slug: tempus-ex-rate-limits
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 47.9
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 34.8
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tempus-ex/tempus-ex-2026-09-02T163041.png
security:
- kind: authentication
  name: Tempus Ex Authentication
  slug: tempus-ex-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Tempus Ex Domain Security
  slug: tempus-ex-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Query football schedules, games and plays
  slug: tempus-ex-query-football-schedule-and-plays
  url: https://artifacts.apis.io/tempus-ex/skills/tempus-ex-query-football-schedule-and-plays.md
- name: Find, clip and thumbnail game video
  slug: tempus-ex-stream-and-clip-game-video
  url: https://artifacts.apis.io/tempus-ex/skills/tempus-ex-stream-and-clip-game-video.md
slug: tempus-ex
tags:
- Company
- Sports Data
- Sports
- Video
- Streaming
- Telemetry
- GraphQL
- REST
- Media
- NFL
- Analytics
- Real-Time
website: https://tempus-ex.com
---
