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
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: verified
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
    pagination_ratio: paginated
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
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Nakama Agentic Access
  operation_count: 27
  slug: nakama-agentic-access
  summary_line: 27 operations · 18 acting
api_count: 1
apis:
- baseURL: ws://127.0.0.1:7350/ws
  baseurl_source: declared
  description: Persistent WebSocket connection carrying realtime features - status presence, realtime chat channels, relayed and authoritative multiplayer matches, matchmaking, parties, and realtime notification del
  name: Nakama Realtime Socket API
  slug: nakama-realtime-api
- description: Administrative API behind the Nakama Developer Console for managing users, storage, leaderboards, matches, runtime configuration, and server status. It is an internal operations surface (not published
  name: Nakama Console API
  slug: nakama-console-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Read, update, and delete the current account and link identities.
  name: Nakama Account API
  slug: nakama-account-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Authenticate users and issue or refresh session tokens.
  name: Nakama Authentication API
  slug: nakama-authentication-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Manage the friend graph.
  name: Nakama Friends API
  slug: nakama-friends-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Create and manage groups (clans) and their members.
  name: Nakama Groups API
  slug: nakama-groups-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Write and list leaderboard records.
  name: Nakama Leaderboards API
  slug: nakama-leaderboards-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: List and delete in-app notifications.
  name: Nakama Notifications API
  slug: nakama-notifications-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Call custom runtime functions.
  name: Nakama RPC API
  slug: nakama-rpc-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: Read, write, list, and delete storage objects.
  name: Nakama Storage API
  slug: nakama-storage-api
- baseURL: http://127.0.0.1:7350/v2
  baseurl_source: declared
  description: List, join, and submit to tournaments.
  name: Nakama Tournaments API
  slug: nakama-tournaments-api
artifact_total: 29
asyncapis:
- description: AsyncAPI 2.6 description of Nakama's **realtime socket API**. Unlike the request/response REST surface (modeled in `openapi/nakama-openapi.yml`), Nakama exposes a genuine bidirectional **WebSocket** t
  name: Nakama Realtime Socket API (WebSocket)
  slug: nakama-asyncapi
collections:
- collection_type: open
  name: Nakama Account API
  slug: open-nakama-account-api
- collection_type: open
  name: Nakama Account Authentication API
  slug: open-nakama-authentication-api
- collection_type: open
  name: Nakama Account Friends API
  slug: open-nakama-friends-api
- collection_type: open
  name: Nakama Account Groups API
  slug: open-nakama-groups-api
- collection_type: open
  name: Nakama Account Leaderboards API
  slug: open-nakama-leaderboards-api
- collection_type: open
  name: Nakama Account Notifications API
  slug: open-nakama-notifications-api
- collection_type: open
  name: Nakama Account RPC API
  slug: open-nakama-rpc-api
- collection_type: open
  name: Nakama Account Storage API
  slug: open-nakama-storage-api
- collection_type: open
  name: Nakama Account Tournaments API
  slug: open-nakama-tournaments-api
- collection_type: open
  name: Nakama API
  slug: open-nakama
common:
- group: agent
  href: https://artifacts.apis.io/nakama/agentic-access/nakama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nakama-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nakama/security/nakama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nakama-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nakama/authentication/nakama-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nakama-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heroiclabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heroic-labs
- group: company
  title: ''
  type: Website
  url: https://heroiclabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://heroiclabs.com/docs/
- group: commercial
  href: https://artifacts.apis.io/nakama/plans/nakama-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nakama-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nakama/rate-limits/nakama-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nakama-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nakama/finops/nakama-finops.yml
  title: ''
  type: FinOps
  url: finops/nakama-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://heroiclabs.com/blog/
created: '2026-07-01'
description: Nakama by Heroic Labs is an open-source (Apache-2.0) game and app backend server providing user accounts and authentication, social features (friends, groups, chat), collaborative storage, realtime multiplayer and authoritative matches, matchmaking, leaderboards and tournaments, notifications, and a server runtime with custom RPCs in Go, TypeScript/JavaScript, and Lua. Nakama exposes a gRPC-gateway-generated REST API plus a realtime WebSocket socket API, and is available self-hosted or as the managed Heroic Cloud.
finops:
- has_sources: true
  method: generated
  name: Nakama Finops
  primary_unit: ''
  service_category: Game Backend and Realtime Infrastructure
  slug: nakama-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nakama.png
layout: provider
modified: '2026-07-01'
name: Nakama
nav: Providers
network: true
overview: 'Nakama publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Realtime Socket API, Account API, Authentication API, and 8 more. Tagged areas include Gaming, Game Backend, Backend, Real-Time, and Multiplayer.


  The Nakama catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nakama''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Nakama Plans Pricing
  plan_count: 3
  slug: nakama-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Nakama Rate Limits
  slug: nakama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Nakama — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 7
  slug: nakama-asyncapi-spectral-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 30.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.6
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 11.4
    contract_quality: 52.5
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/nakama/nakama-2026-08-07T184611.png
security:
- kind: authentication
  name: Nakama Authentication
  slug: nakama-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Nakama Domain Security
  slug: nakama-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nakama
tags:
- Gaming
- Game Backend
- Backend
- Real-Time
- Multiplayer
- Matchmaking
- Leaderboards
- Social
- Open Source
website: https://heroiclabs.com/
---
