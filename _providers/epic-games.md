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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 1
  name: Epic Games Agentic Access
  operation_count: 17
  slug: epic-games-agentic-access
  summary_line: 17 operations · 5 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Epic Online Services is Epic's free cross-platform backend for games. EOS exposes both a native C/C++ SDK (with Unity, Unreal, and platform wrappers) and a set of REST web services covering identity (
  name: Epic Online Services (EOS)
  slug: epic-online-services
- description: Epic Account Services provides OAuth 2.0 / OIDC sign-in with an Epic Account, exposing user identity, display name, country, preferred language, and linked-account information to integrating games and
  name: Epic Account Services
  slug: epic-account-services
- description: The Epic Games Store publishing surface lets developers upload builds, configure store pages, manage offers, run sales, and integrate with EOS achievements and entitlements. Publishing tools include t
  name: Epic Games Store Publishing
  slug: epic-games-store-publishing
- description: Kids Web Services is Epic's compliance and parental-verification platform for games and online services that handle children's data. KWS exposes REST APIs and an SDK for age verification, parental con
  name: Kids Web Services (KWS)
  slug: kids-web-services
- description: Unreal Engine is profiled separately. See the unreal-engine entry for Unreal SDK / Plugin / Pixel Streaming / RHI / Online Subsystem details.
  name: Unreal Engine (Pointer)
  slug: unreal-engine-pointer
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Achievements API from Epic Games — 2 operation(s) for achievements.
  name: Epic Games Achievements API
  slug: epic-games-achievements-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Auth API from Epic Games — 4 operation(s) for auth.
  name: Epic Games Auth API
  slug: epic-games-auth-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Connect API from Epic Games — 1 operation(s) for connect.
  name: Epic Games Connect API
  slug: epic-games-connect-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Ecom API from Epic Games — 1 operation(s) for ecom.
  name: Epic Games Ecom API
  slug: epic-games-ecom-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Leaderboards API from Epic Games — 2 operation(s) for leaderboards.
  name: Epic Games Leaderboards API
  slug: epic-games-leaderboards-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The PlayerDataStorage API from Epic Games — 1 operation(s) for playerdatastorage.
  name: Epic Games PlayerDataStorage API
  slug: epic-games-playerdatastorage-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Sanctions API from Epic Games — 1 operation(s) for sanctions.
  name: Epic Games Sanctions API
  slug: epic-games-sanctions-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The Stats API from Epic Games — 1 operation(s) for stats.
  name: Epic Games Stats API
  slug: epic-games-stats-api
- baseURL: https://api.epicgames.dev
  baseurl_source: declared
  description: The TitleStorage API from Epic Games — 1 operation(s) for titlestorage.
  name: Epic Games TitleStorage API
  slug: epic-games-titlestorage-api
- description: The EOS Achievements API enables developers to define, unlock, and query player achievements across platforms. Supports definitions, player progress, and unlocking via the EOS SDK or Web API.
  name: Epic Online Services Achievements API
  slug: eos-achievements
- description: The EOS Leaderboards API provides global and per-friend leaderboards backed by player stats. Developers configure leaderboards in the developer portal and query rankings via the EOS SDK or Web API.
  name: Epic Online Services Leaderboards API
  slug: eos-leaderboards
- description: The EOS Stats API tracks player statistics over time, providing the data source that powers leaderboards and achievements. Supports ingest, increment, and query operations on stat values.
  name: Epic Online Services Stats API
  slug: eos-stats
- description: The EOS Friends API exposes a player's Epic Games friends list, allowing games to surface social presence, invitations, and party formation across platforms.
  name: Epic Online Services Friends API
  slug: eos-friends
- description: The EOS Ecom (Ecommerce) Interface API exposes the player's Epic Games Store entitlements, ownership, catalog offers, and checkout flows. Used by titles published on the Epic Games Store to verify pur
  name: Epic Online Services Ecom API
  slug: eos-ecom
- description: The EOS Lobby and Sessions APIs provide matchmaking primitives for multiplayer games, including lobby creation, joining, attribute filtering, and dedicated session management.
  name: Epic Online Services Lobby and Sessions API
  slug: eos-lobby-sessions
- description: The EOS Player Data Storage and Title Storage APIs persist per-player save data and shared title-level configuration in the cloud, with cross-platform availability and versioning.
  name: Epic Online Services Player Data Storage API
  slug: eos-player-data-storage
- description: Easy Anti-Cheat (EAC) integrated into Epic Online Services provides kernel and user-mode anti-cheat protections, server-side validation, and reporting tooling for cross-platform multiplayer titles.
  name: Epic Online Services Anti-Cheat API
  slug: eos-anti-cheat
- description: The EOS Voice Interface delivers in-game voice chat using Vivox backend infrastructure, with positional audio, room management, and moderation controls across platforms.
  name: Epic Online Services Voice API
  slug: eos-voice
artifact_total: 43
collections:
- collection_type: open
  name: Epic Online Services Web Achievements API
  slug: open-epic-games-achievements-api
- collection_type: open
  name: Epic Online Services Web Achievements Auth API
  slug: open-epic-games-auth-api
- collection_type: open
  name: Epic Online Services Web Achievements Connect API
  slug: open-epic-games-connect-api
- collection_type: open
  name: Epic Online Services Web Achievements Ecom API
  slug: open-epic-games-ecom-api
- collection_type: open
  name: Epic Online Services Web Achievements Leaderboards API
  slug: open-epic-games-leaderboards-api
- collection_type: open
  name: Epic Online Services Web Achievements PlayerDataStorage API
  slug: open-epic-games-playerdatastorage-api
- collection_type: open
  name: Epic Online Services Web Achievements Sanctions API
  slug: open-epic-games-sanctions-api
- collection_type: open
  name: Epic Online Services Web Achievements Stats API
  slug: open-epic-games-stats-api
- collection_type: open
  name: Epic Online Services Web Achievements TitleStorage API
  slug: open-epic-games-titlestorage-api
- collection_type: open
  name: Epic Online Services Web API
  slug: open-epic-games
common:
- group: commercial
  href: https://artifacts.apis.io/epic-games/plans/epic-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epic-games-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epic-games/rate-limits/epic-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epic-games-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epic-games/finops/epic-games-finops.yml
  title: ''
  type: FinOps
  url: finops/epic-games-finops.yml
- group: agent
  href: https://artifacts.apis.io/epic-games/agentic-access/epic-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epic-games-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/epic-games/security/epic-games-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epic-games-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epic-games/security/epic-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epic-games-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/epic-games/authentication/epic-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epic-games-authentication.yml
- group: auth
  href: https://artifacts.apis.io/epic-games/scopes/epic-games-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/epic-games-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.epicgames.com
- group: other
  title: ''
  type: Store
  url: https://store.epicgames.com
- group: start
  title: ''
  type: Portal
  url: https://dev.epicgames.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.epicgames.com/docs
- group: operate
  title: ''
  type: Community
  url: https://dev.epicgames.com/community
- group: docs
  title: ''
  type: APIReference
  url: https://dev.epicgames.com/docs/web-api-ref
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.epicgames.com/docs/epic-online-services/eos-get-started
- group: learn
  title: ''
  type: Tutorials
  url: https://dev.epicgames.com/docs/services/en-US/Tutorials
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EpicGames
- group: operate
  title: ''
  type: Status
  url: https://status.epicgames.com
- group: operate
  title: ''
  type: Support
  url: https://www.epicgames.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.unrealengine.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store.epicgames.com/en-US/eula
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epicgames.com/site/en-US/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epicgames.com/site/en-US/eula
- group: other
  title: ''
  type: X
  url: https://x.com/EpicGames
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/epicgames
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epic-games
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@epic
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/epicgames
- group: start
  title: ''
  type: Portal
  url: https://dev.epicgames.com/portal/
- group: commercial
  href: https://artifacts.apis.io/epic-games/terms/epic-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epic-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epic-games/privacy/epic-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epic-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epic-games/eligibility/epic-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epic-games-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/epic-games/data-license/epic-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epic-games-data-license.yml
created: '2024-01-01'
description: Epic Games is the studio behind Fortnite, the Unreal Engine, the Epic Games Store, MetaHuman, RealityScan, Twinmotion, RAD Game Tools, and the Epic Online Services (EOS) backend. Epic operates a unified developer portal at dev.epicgames.com that hosts the EOS SDK and REST APIs (Auth, Connect, Friends, Presence, Lobby, Sessions, Achievements, Stats, Leaderboards, Player Data Storage, Title Storage, Voice, Sanctions, Anti-Cheat, Reports, P2P, Ecom, User Info), the Unreal Engine documentation, the Epic Games Store publishing tools, and the Kids Web Services (KWS) compliance platform. EOS is cross-platform and runs on Windows, macOS, Linux, PlayStation, Xbox, Switch, iOS, Android, and web. This profile rolls Epic's developer-facing surfaces into a single index; the Unreal Engine surface has its own dedicated profile.
finops:
- has_sources: false
  method: generated
  name: Epic Games Finops
  primary_unit: ''
  service_category: API
  slug: epic-games-finops
  template: true
graphqls:
- description: Epic Games exposes GraphQL surfaces across several developer-facing products. The primary surface historically lived at `https://graphql.epicgames.com/graphql` and powered the Epic Games Store catalog
  name: Epic Games GraphQL
  slug: epic-games-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epic-games.png
layout: provider
modified: '2026-05-23'
name: Epic Games
nav: Providers
network: true
overview: 'Epic Games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Achievements API, Auth API, Connect API, and 20 more. Tagged areas include Achievements, Anti-Cheat, Cross-Platform, EOS, and Epic Online Services.


  The Epic Games catalog on APIs.io includes 1 Spectral governance ruleset.


  Epic Games'' developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, status page, support, and 26 more developer resources.'
plans:
- name: Epic Games Plans Pricing
  plan_count: 1
  slug: epic-games-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Epic Games Rate Limits
  slug: epic-games-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Epic Games API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: epic-games-rules
scopes:
- name: Epic Games Scopes
  scope_count: 1
  slug: epic-games-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 48.7
    developer_ergonomics: 64.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/epic-games/epic-games-2026-06-20T180759.png
security:
- kind: authentication
  name: Epic Games Authentication
  slug: epic-games-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Epic Games Domain Security
  slug: epic-games-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Epic Games Vulnerability Disclosure
  slug: epic-games-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: epic-games
tags:
- Achievements
- Anti-Cheat
- Cross-Platform
- EOS
- Epic Online Services
- Game Backend
- Game Development
- Games
- Identity
- Lobby
- Matchmaking
- Multiplayer
- Sessions
- Unreal Engine
- Voice
- Video Games
- Gaming
website: https://www.epicgames.com
---
