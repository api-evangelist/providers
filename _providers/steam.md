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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Steam Agentic Access
  operation_count: 11
  slug: steam-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: ISteamNews exposes per-game news feeds via GetNewsForApp. Path pattern http://api.steampowered.com/ISteamNews/<method>/v<version>/.
  name: ISteamNews
  slug: steam-news-api
- description: ISteamUserStats provides global achievement percentages, schema for game stats and achievements, and per-user achievement / stats retrieval (GetGlobalAchievementPercentagesForApp, GetSchemaForGame, Ge
  name: ISteamUserStats
  slug: steam-user-stats-api
- description: ISteamUser exposes player profile, friend list, and ban-status endpoints (GetPlayerSummaries, GetFriendList, GetPlayerBans, ResolveVanityURL).
  name: ISteamUser
  slug: steam-user-api
- description: ISteamUserAuth issues and validates Steam session tickets (AuthenticateUserTicket, AuthenticateUser) used by partner servers to verify a connecting player's Steam identity.
  name: ISteamUserAuth
  slug: steam-user-auth-api
- description: ISteamApps exposes catalog and server queries (GetAppList, GetServersAtAddress, UpToDateCheck) used to enumerate Steam applications and validate version state.
  name: ISteamApps
  slug: steam-apps-api
- description: ISteamCommunity provides restricted access to Steam Community features (e.g., ReportAbuse) for trusted partners.
  name: ISteamCommunity
  slug: steam-community-api
- description: ISteamEconomy is a secondary economy-system interface (GetAssetClassInfo, GetAssetPrices, FinalizeAssetTransaction) used to look up asset metadata and pricing for in-game items.
  name: ISteamEconomy
  slug: steam-economy-api
- description: IGameInventory is the primary inventory-economy interface used by partner servers to manipulate item ownership (AddItem, ConsumeItem, GetUserInventory, GetItemDefArchive).
  name: IGameInventory
  slug: steam-game-inventory-api
- description: IInventoryService is the modern Steam Inventory Service interface used to add/remove/exchange items, manage definitions, and query inventories at scale.
  name: IInventoryService
  slug: steam-inventory-service-api
- description: ISteamGameServer issues and manages persistent Game Server Login Tokens (GSLTs) used by dedicated game servers to authenticate to Steam.
  name: ISteamGameServer
  slug: steam-game-server-api
- description: ISteamRemoteStorage exposes Steam Cloud and UGC (user-generated content) storage endpoints — fetching files, retrieving UGC details, and listing published files.
  name: ISteamRemoteStorage
  slug: steam-remote-storage-api
- description: ISteamLeaderboards manages per-app leaderboards — creation, score upload/reset, and entry retrieval.
  name: ISteamLeaderboards
  slug: steam-leaderboards-api
- description: IPlayerService exposes player-centric endpoints (GetOwnedGames, GetRecentlyPlayedGames, GetSteamLevel, GetBadges, IsPlayingSharedGame).
  name: IPlayerService
  slug: steam-player-service-api
- description: IGameNotificationsService delivers turn-based and prompt-style in-game notifications to players (UpdateNotificationSettings, UserCreateSession).
  name: IGameNotificationsService
  slug: steam-game-notifications-api
- description: ISteamWebAPIUtil provides helper endpoints — GetServerInfo (Steam server time/version) and GetSupportedAPIList (interfaces and methods callable by the API key).
  name: ISteamWebAPIUtil
  slug: steam-webapi-util-api
- description: IPublishedFileService manages Steam Workshop / UGC published files — query, vote, change visibility, manage tags and previews.
  name: IPublishedFileService
  slug: steam-publishedfile-api
- description: IBroadcastService exposes Steam game-broadcast metadata and stream-discovery endpoints used for in-app broadcast lookups.
  name: IBroadcastService
  slug: steam-broadcast-api
- description: An unofficial-but-widely-used set of storefront endpoints (https://store.steampowered.com/api/) returns app details, package details, currency conversion, and feature lists. Used by community sites an
  name: Steam Store API
  slug: steam-storefront-api
- description: ISteamCheckout is the partner-only interface used to initiate, authorize, and finalize in-game microtransaction purchases through Steam Checkout.
  name: ISteamCheckout
  slug: steam-checkout-api
- description: ISteamMicroTxn / ISteamMicroTxnSandbox handle the full microtransaction lifecycle — InitTxn, FinalizeTxn, GetReport, RefundTxn, QueryTxn — used by F2P and live-service titles.
  name: ISteamMicroTxn
  slug: steam-microtxn-api
- description: ISteamDeepLinkService creates and resolves time-limited deep links into the Steam client and store, useful for marketing campaigns and partner referrals.
  name: ISteamDeepLinkService
  slug: steam-deeplinkservice-api
- baseURL: https://api.steampowered.com
  baseurl_source: spec
  description: The IPlayerService API from Steam — 3 operation(s) for iplayerservice.
  name: Steam IPlayerService API
  phrasing_intents:
  - id: getIPlayerServiceGetOwnedGamesV1
    intent: List a user's owned games
    question: Which games does a particular Steam user own?
  - id: getIPlayerServiceGetRecentlyPlayedGamesV1
    intent: List a user's recently played games
    question: What has a Steam user played most recently?
  - id: getIPlayerServiceGetSteamLevelV1
    intent: Get a user's Steam level
    question: What level has a Steam user reached?
  phrasing_ops: 3
  slug: steam-iplayerservice-api
- baseURL: https://api.steampowered.com
  baseurl_source: spec
  description: The ISteamNews API from Steam — 1 operation(s) for isteamnews.
  name: Steam ISteamNews API
  phrasing_intents:
  - id: getISteamNewsGetNewsForAppV2
    intent: Get news items for a game
    question: What news has a game posted recently?
  phrasing_ops: 1
  slug: steam-isteamnews-api
- baseURL: https://api.steampowered.com
  baseurl_source: spec
  description: The ISteamUser API from Steam — 4 operation(s) for isteamuser.
  name: Steam ISteamUser API
  phrasing_intents:
  - id: getISteamUserGetPlayerSummariesV2
    intent: Get Steam profile summaries for users
    question: How do I get the profile summaries of several Steam users at once?
  - id: getISteamUserGetFriendListV1
    intent: Get a Steam user's friend list
    question: Who are a Steam user's friends?
  - id: getISteamUserGetPlayerBansV1
    intent: Check VAC and community bans for users
    question: Has a particular player been banned on VAC or the community?
  - id: getISteamUserResolveVanityURLV1
    intent: Resolve a Steam vanity URL to a Steam ID
    question: How do I turn a Steam vanity URL into a 64-bit Steam ID?
  phrasing_ops: 4
  slug: steam-isteamuser-api
- baseURL: https://api.steampowered.com
  baseurl_source: spec
  description: The ISteamUserStats API from Steam — 3 operation(s) for isteamuserstats.
  name: Steam ISteamUserStats API
  phrasing_intents:
  - id: getISteamUserStatsGetGlobalAchievementPercentagesForAppV2
    intent: Get global achievement percentages for a game
    question: What percentage of players have unlocked each achievement in a game?
  - id: getISteamUserStatsGetGlobalStatsForGameV1
    intent: Get global statistics for a game
    question: What are the global achievement statistics for my game?
  - id: getISteamUserStatsGetNumberOfCurrentPlayersV1
    intent: Get concurrent player count for a game
    question: How many people are playing a game right now?
  phrasing_ops: 3
  slug: steam-isteamuserstats-api
artifact_total: 37
collections:
- collection_type: open
  name: Steamworks Web IPlayerService API
  slug: open-steam-iplayerservice-api
- collection_type: open
  name: Steamworks Web IPlayerService ISteamNews API
  slug: open-steam-isteamnews-api
- collection_type: open
  name: Steamworks Web IPlayerService ISteamUser API
  slug: open-steam-isteamuser-api
- collection_type: open
  name: Steamworks Web IPlayerService ISteamUserStats API
  slug: open-steam-isteamuserstats-api
- collection_type: open
  name: Steamworks Web API
  slug: open-steam
common:
- group: operate
  title: ''
  type: Support
  url: https://help.steampowered.com/en/
- group: design
  href: https://artifacts.apis.io/steam/rules/steam-rules.yml
  title: ''
  type: Spectral
  url: rules/steam-rules.yml
- group: design
  href: https://artifacts.apis.io/steam/vocabulary/steam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/steam/conformance/steam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steam-conformance.yml
- group: other
  href: https://artifacts.apis.io/steam/overlays/steam-iplayerservice-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/steam-iplayerservice-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/steam/hosts/steam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steam-hosts.yml
- group: build
  href: https://artifacts.apis.io/steam/integrations/steam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/steam-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/steam/packages/steam-packages.yml
  title: ''
  type: SDKs
  url: packages/steam-packages.yml
- group: build
  href: https://artifacts.apis.io/steam/packages/steam-packages.yml
  title: ''
  type: Packages
  url: packages/steam-packages.yml
- group: other
  href: https://artifacts.apis.io/steam/capabilities/steam-capability-edges.yml
  title: Steam Business Capability Map
  type: CapabilityMap
  url: capabilities/steam-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/steam/agentic-access/steam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/steam/security/steam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/steam/authentication/steam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steam-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/valvesoftware
- group: company
  title: ''
  type: Website
  url: https://store.steampowered.com/
- group: docs
  title: ''
  type: Documentation
  url: https://partner.steamgames.com/doc/home
- group: docs
  title: ''
  type: APIReference
  url: https://partner.steamgames.com/doc/webapi
- group: docs
  title: ''
  type: Public Web API Docs
  url: https://steamcommunity.com/dev
- group: start
  title: ''
  type: GettingStarted
  url: https://partner.steamgames.com/doc/gettingstarted
- group: auth
  title: ''
  type: API Key Registration
  url: https://steamcommunity.com/dev/apikey
- group: other
  title: ''
  type: Steam Direct
  url: https://partner.steamgames.com/steamdirect
- group: build
  title: ''
  type: Steamworks SDK
  url: https://partner.steamgames.com/doc/sdk
- group: docs
  title: ''
  type: Steam Workshop Docs
  url: https://partner.steamgames.com/doc/features/workshop
- group: start
  title: ''
  type: Signup
  url: https://partner.steamgames.com/
- group: start
  title: ''
  type: Login
  url: https://store.steampowered.com/login/
- group: operate
  title: ''
  type: StatusPage
  url: https://steamstat.us/
- group: operate
  title: ''
  type: Status (Official)
  url: https://store.steampowered.com/stats/
- group: other
  title: ''
  type: Steam Store
  url: https://store.steampowered.com/
- group: operate
  title: ''
  type: Steam Community
  url: https://steamcommunity.com/
- group: operate
  title: ''
  type: Steamworks Discord
  url: https://discord.gg/steamworks
- group: docs
  title: ''
  type: Steamworks Documentation
  url: https://partner.steamgames.com/doc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://store.steampowered.com/privacy_agreement/
- group: commercial
  title: ''
  type: Subscriber Agreement
  url: https://store.steampowered.com/subscriber_agreement/
- group: commercial
  title: ''
  type: Steam Web API Terms of Use
  url: https://steamcommunity.com/dev/apiterms
- group: operate
  title: ''
  type: Steamworks Forum
  url: https://steamcommunity.com/groups/steamworks
- group: commercial
  href: https://artifacts.apis.io/steam/plans/steam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/steam/rate-limits/steam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/steam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/steam/finops/steam-finops.yml
  title: ''
  type: FinOps
  url: finops/steam-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://store.steampowered.com/feeds/news.xml
- group: other
  href: https://artifacts.apis.io/steam/privacy/steam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/steam-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: Steam documentation provides HTML reference pages but no publicly available OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://partner.steamgames.com/doc/webapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Steam is Valve's PC gaming platform and digital distribution storefront. Valve exposes the Steamworks Web API at https://api.steampowered.com/ — a constellation of HTTP interfaces for games, players, friends, achievements, items, the economy, leaderboards, remote storage, and the Steam Workshop. A subset of read-only interfaces are public (with a Steam Web API key); the full Steamworks set requires a publisher account and partner-restricted methods. There is no per-call fee for the Steamworks Web API itself; Valve monetizes through a $100 Steam Direct submission fee per product and a revenue share on store sales.
finops:
- has_sources: true
  method: generated
  name: Steam Finops
  primary_unit: ''
  service_category: Gaming Distribution
  slug: steam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steam.png
layout: provider
modified: '2026-05-08'
name: Steam
nav: Providers
network: true
overview: 'Steam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including IPlayerService API, ISteamNews API, ISteamUser API, and 22 more. Tagged areas include Gaming, Valve, Distribution, Steamworks, and Marketplace.


  The Steam catalog on APIs.io includes 1 Spectral governance ruleset.


  Steam''s developer surface includes support, authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: Steam Plans Pricing
  plan_count: 3
  slug: steam-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Steam Rate Limits
  slug: steam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Steam API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: steam-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 39.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.3
  coverage:
    artifact_dirs: 26
    catalog_earned: 38.8
    catalog_earned_first_party: 0.0
    catalog_gap: 76.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 53.5
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 40.2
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
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/steam/steam-2026-06-20T194532.png
security:
- kind: authentication
  name: Steam Authentication
  slug: steam-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Steam Domain Security
  slug: steam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: steam
tags:
- Gaming
- Valve
- Distribution
- Steamworks
- Marketplace
- Web API
- Steam
- Video Games
website: https://store.steampowered.com/
---
