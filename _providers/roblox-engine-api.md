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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Roblox Engine API Agentic Access
  operation_count: 21
  slug: roblox-engine-api-agentic-access
  summary_line: 21 operations · 10 acting
api_count: 1
apis:
- description: The Roblox Engine API documents all classes, data types, enumerations, global functions, variables, and libraries available when scripting Roblox experiences in Luau. This is the primary reference for
  name: Roblox Engine API
  slug: roblox-engine-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Roblox group management
  name: Roblox Engine API Groups API
  slug: roblox-engine-api-groups-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Cross-server messaging service
  name: Roblox Engine API Messaging API
  slug: roblox-engine-api-messaging-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Place publishing and management
  name: Roblox Engine API Places API
  slug: roblox-engine-api-places-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Experience (universe) management
  name: Roblox Engine API Universes API
  slug: roblox-engine-api-universes-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Roblox user information
  name: Roblox Engine API Users API
  slug: roblox-engine-api-users-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access and manage Roblox account information, including Service Efficiency billing accounts. [Retrieve](#ServiceEfficiencyApi_GetAccountForUser) and [update](#ServiceEfficiencyApi_UpdateAccountForUser
  name: Roblox Engine API Accounts API
  slug: roblox-engine-api-accounts-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Run ads on Roblox with the Ads API: create and manage ad campaigns, ads, creatives, and billing for your experiences. [Find experiences you can advertise](#ListAdvertisableUniverses) and [get campaign'
  name: Roblox Engine API Advertising API
  slug: roblox-engine-api-advertising-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Query analytics data, compare your metrics against benchmarks, manage custom dashboards, manage analytics alerts, and access error reports for your experiences programmatically. See the [Analytics gui
  name: Roblox Engine API Analytics API
  slug: roblox-engine-api-analytics-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: The Asset Metadata Retrieval Service API from Roblox Engine API, for asset metadata retrieval service.
  name: Roblox Engine API Asset Metadata Retrieval Service API
  slug: roblox-engine-api-asset-metadata-retrieval-service-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Customize user avatars and manage outfits programmatically, including [retrieving a user's avatar configuration](#avatar_get_v4_avatar_users__userId_), body colors, scales, [thumbnail generation](#Clo
  name: Roblox Engine API Avatars API
  slug: roblox-engine-api-avatars-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Create and manage experience badges to recognize player achievements. [Create](#post_legacy_badges_v1_universes__universeId__badges) and [update](#patch_legacy_badges_v1_badges__badgeId_) badges with '
  name: Roblox Engine API Badges API
  slug: roblox-engine-api-badges-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage user restrictions using the Ban API, which includes real-time alt account detection. [Universe-level bans](#Cloud_UpdateUserRestriction__Using_Universes) affect all places, while [place-level b
  name: Roblox Engine API Bans and blocks API
  slug: roblox-engine-api-bans-and-blocks-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: The Catalog API from Roblox Engine API, for catalog.
  name: Roblox Engine API Catalog API
  slug: roblox-engine-api-catalog-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your in-experience config values in real time without restarting servers. See the [Configs guide](https://create.roblox.com/docs/cloud/guides/configs) for Open Cloud setup and usage.
  name: Roblox Engine API Configs API
  slug: roblox-engine-api-configs-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage user connections, such as [viewing pending trusted friend requests](#friends_get_v1_my_trusted_friends_requests), [retrieving the pending trusted friend request count](#friends_get_v1_user_trus
  name: Roblox Engine API Connections API
  slug: roblox-engine-api-connections-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your presence on the [Creator Store](/production/creator-store). [Create](#Cloud_CreateCreatorStoreProduct) and [update](#Cloud_UpdateCreatorStoreProduct) product listings for your assets, [che
  name: Roblox Engine API Creator Store API
  slug: roblox-engine-api-creator-store-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage persistent player data using standard data stores, ordered data stores, and memory stores. See the [Data Stores Guide](/cloud/guides/data-stores) for implementation examples. Common use cases i
  name: Roblox Engine API Data and memory stores API
  slug: roblox-engine-api-data-and-memory-stores-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage developer products for repeatable in-experience purchases like in-game currency, consumables, or temporary boosts. [Create](#DeveloperProducts_CreateDeveloperProductV2) and [update](
  name: Roblox Engine API Developer products API
  slug: roblox-engine-api-developer-products-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage and analyze experiments for your experiences programmatically. See the [Experiments guide](https://create.roblox.com/docs/production/experiments) for setup and usage.
  name: Roblox Engine API Experiments API
  slug: roblox-engine-api-experiments-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Create and manage scheduled game events for a universe — announce content updates, drops, and live moments, and let players discover and RSVP to them. Common use cases include: - **Create an event**: '
  name: Roblox Engine API Game Events API
  slug: roblox-engine-api-game-events-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage game passes to monetize your experiences. Game passes provide one-time purchases that grant permanent benefits to players. [Create](#GamePasses_CreateGamePass) and [update](#GamePass
  name: Roblox Engine API Game passes API
  slug: roblox-engine-api-game-passes-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access Roblox's generative AI capabilities for content creation and translation. These APIs enable you to [translate in-game text](#Cloud_TranslateText) between supported languages and [generate speec
  name: Roblox Engine API Generative AI API
  slug: roblox-engine-api-generative-ai-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your favorites, experience notifications, and assets you voted on. [List experiences opted-in for notifications for a user](#get_legacy_followings_v1_users__userId__universes), [manage favorite
  name: Roblox Engine API Interactions API
  slug: roblox-engine-api-interactions-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access user inventories to verify ownership and display player collections. For detailed implementation details, see the [Inventory guide](/cloud/guides/inventory). You can [retrieve and check](#Cloud
  name: Roblox Engine API Inventories API
  slug: roblox-engine-api-inventories-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Extend [built-in Roblox localization features](production/localization) with automation. Common use cases include: - Content translation: Update localized names and descriptions for [badges](#patch_le'
  name: Roblox Engine API Localization API
  slug: roblox-engine-api-localization-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Run Luau scripts headlessly in a Roblox place via Open Cloud for automated testing, game configuration, and procedural generation, with full DataModel and engine Luau API access. Tasks can run for up '
  name: Roblox Engine API Luau Execution API
  slug: roblox-engine-api-luau-execution-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Configure and manage matchmaking for your experiences. Matchmaking APIs help you create fair, balanced matches by considering player skill, preferences, and latency. Common use cases include: - Player'
  name: Roblox Engine API Matchmaking API
  slug: roblox-engine-api-matchmaking-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Retrieve configuration metadata and system information from various Roblox services, including settings, quotas, and limits.
  name: Roblox Engine API Metadata API
  slug: roblox-engine-api-metadata-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Send personalized notifications to re-engage players and keep them informed about your experience. Each user can receive one notification per day from a given experience. See the [Experience Notificat
  name: Roblox Engine API Notifications API
  slug: roblox-engine-api-notifications-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Monitor and manage game servers and inspect play sessions for an experience. Common use cases include: - Server discovery: [List active game servers](#GameServers_ListGameServers) for a specific place'
  name: Roblox Engine API Observability API
  slug: roblox-engine-api-observability-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage private servers for your experiences, including server creation, access control, and subscription management.
  name: Roblox Engine API Private servers API
  slug: roblox-engine-api-private-servers-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Query public platform data as a qualified researcher. Submit a structured query, check its status, and download its results once it completes. You can also retrieve your own researcher role grants.
  name: Roblox Engine API Research API
  slug: roblox-engine-api-research-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Manage Service Efficiency accounts and billing for users and groups, and configure consumer settings for a universe. Common use cases include: - Account management: [Retrieve](#ServiceEfficiencyApi_Ge'
  name: Roblox Engine API Service Efficiency API
  slug: roblox-engine-api-service-efficiency-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Legacy endpoints for sponsoring Marketplace items, such as avatar items, bundles, and passes, and for ad click tracking. These endpoints use cookie authentication. To create and manage ad campaigns fr
  name: Roblox Engine API Sponsored items API
  slug: roblox-engine-api-sponsored-items-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage Team Create collaborative sessions for your experiences, including session monitoring, membership management, and collaboration settings. [Retrieve place](#Annotations_GetPlacePreference) and [
  name: Roblox Engine API Team Create API
  slug: roblox-engine-api-team-create-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Upload and manage creator-provided homepage thumbnail variants for an experience, then choose which player groups see each variant. Unlike the Thumbnails feature, these APIs manage homepage images and
  name: Roblox Engine API Thumbnail Personalization API
  slug: roblox-engine-api-thumbnail-personalization-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Generate and retrieve thumbnails for [users](#Cloud_GenerateUserThumbnail), [experiences](#post_legacy_game_internationalization_v1_game_thumbnails_games__gameId__language_codes__languageCode__image),
  name: Roblox Engine API Thumbnails API
  slug: roblox-engine-api-thumbnails-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage item trades between users on the Roblox platform. [Check trade eligibility](#trades_get_v2_users__userId__can_trade_with) between users, [retrieve trade details](#trades_get_v2_trades__tradeId_
  name: Roblox Engine API Trades API
  slug: roblox-engine-api-trades-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access user profile pages. [Retrieve user descriptions](#users_get_v1_description), [badges](#badges_get_v1_users__userId__badges), [avatar configuration](#avatar_get_v1_users__userId__avatar), and [w
  name: Roblox Engine API User profiles API
  slug: roblox-engine-api-user-profiles-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Asset management and operations
  name: Roblox Engine API Assets API
  slug: roblox-engine-api-assets-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Persistent data storage for experiences
  name: Roblox Engine API Datastores API
  slug: roblox-engine-api-datastores-api
artifact_total: 75
collections:
- collection_type: postman
  name: Roblox Open Cloud Assets API
  slug: postman-roblox-engine-api-assets-api
- collection_type: postman
  name: Roblox Open Cloud Assets Data Stores API
  slug: postman-roblox-engine-api-data-stores-api
- collection_type: postman
  name: Roblox Open Cloud Assets Groups API
  slug: postman-roblox-engine-api-groups-api
- collection_type: postman
  name: Roblox Open Cloud Assets Messaging API
  slug: postman-roblox-engine-api-messaging-api
- collection_type: postman
  name: Roblox Open Cloud Assets Places API
  slug: postman-roblox-engine-api-places-api
- collection_type: postman
  name: Roblox Open Cloud Assets Universes API
  slug: postman-roblox-engine-api-universes-api
- collection_type: postman
  name: Roblox Open Cloud Assets Users API
  slug: postman-roblox-engine-api-users-api
- collection_type: open
  name: Roblox Open Cloud Assets API
  slug: open-roblox-engine-api-assets-api
- collection_type: open
  name: Roblox Open Cloud Assets Data Stores API
  slug: open-roblox-engine-api-data-stores-api
- collection_type: open
  name: Roblox Open Cloud Assets Groups API
  slug: open-roblox-engine-api-groups-api
- collection_type: open
  name: Roblox Open Cloud Assets Messaging API
  slug: open-roblox-engine-api-messaging-api
- collection_type: open
  name: Roblox Open Cloud Assets Places API
  slug: open-roblox-engine-api-places-api
- collection_type: open
  name: Roblox Open Cloud Assets Universes API
  slug: open-roblox-engine-api-universes-api
- collection_type: open
  name: Roblox Open Cloud Assets Users API
  slug: open-roblox-engine-api-users-api
- collection_type: open
  name: Roblox Open Cloud API
  slug: open-roblox-open-cloud
common:
- group: agent
  href: https://artifacts.apis.io/roblox-engine-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/roblox-engine-api/changelog/roblox-engine-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roblox-engine-api-changelog.yml
- group: operate
  title: ''
  type: Support
  url: https://www.roblox.com/info/help
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/rules/roblox-open-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/roblox-open-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/rules/roblox-engine-api-rules.yml
  title: ''
  type: Spectral
  url: rules/roblox-engine-api-rules.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/rules/roblox-engine-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/roblox-engine-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/json-ld/roblox-engine-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roblox-engine-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/vocabulary/roblox-engine-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roblox-engine-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/data-model/roblox-engine-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roblox-engine-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/conventions/roblox-engine-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/roblox-engine-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/conventions/roblox-engine-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roblox-engine-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/errors/roblox-engine-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roblox-engine-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roblox-engine-api/conformance/roblox-engine-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roblox-engine-api-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roblox-engine-api/llms/roblox-engine-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roblox-engine-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/roblox-engine-api/well-known/roblox-engine-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roblox-engine-api-security.txt
- group: agent
  href: https://artifacts.apis.io/roblox-engine-api/well-known/roblox-engine-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roblox-engine-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/roblox-engine-api/hosts/roblox-engine-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roblox-engine-api-hosts.yml
- group: other
  href: https://artifacts.apis.io/roblox-engine-api/vendors/roblox-engine-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roblox-engine-api-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roblox.com/
- group: auth
  title: ''
  type: Security
  url: https://about.roblox.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://about.roblox.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.roblox.com/login
- group: other
  title: ''
  type: Leadership
  url: https://about.roblox.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://create.roblox.com/docs/studio/setup
- group: auth
  href: https://artifacts.apis.io/roblox-engine-api/scopes/roblox-engine-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/roblox-engine-api-scopes.yml
- group: other
  href: https://artifacts.apis.io/roblox-engine-api/capabilities/roblox-engine-api-capability-edges.yml
  title: Roblox Engine API Business Capability Map
  type: CapabilityMap
  url: capabilities/roblox-engine-api-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/roblox-engine-api/plans/roblox-engine-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roblox-engine-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roblox-engine-api/rate-limits/roblox-engine-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roblox-engine-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roblox-engine-api/finops/roblox-engine-api-finops.yml
  title: ''
  type: FinOps
  url: finops/roblox-engine-api-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/roblox-engine-api/overview
- group: agent
  href: https://artifacts.apis.io/roblox-engine-api/agentic-access/roblox-engine-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roblox-engine-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/roblox-engine-api/security/roblox-engine-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roblox-engine-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roblox-engine-api/security/roblox-engine-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roblox-engine-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/roblox-engine-api/authentication/roblox-engine-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roblox-engine-api-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roblox
- group: company
  title: ''
  type: Website
  url: https://www.roblox.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://create.roblox.com
- group: docs
  title: ''
  type: Documentation
  url: https://create.roblox.com/docs
- group: operate
  title: ''
  type: DevForum
  url: https://devforum.roblox.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Roblox
- group: company
  title: ''
  type: Blog
  url: https://blog.roblox.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roblox.com/info/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://en.help.roblox.com/hc/en-us/articles/115004647846
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/roblox-engine-api/refs/heads/main/json-ld/roblox-engine-api-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/roblox-engine-api/refs/heads/main/vocabulary/roblox-engine-api-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/roblox-engine-api/terms/roblox-engine-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roblox-engine-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roblox-engine-api/privacy/roblox-engine-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roblox-engine-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roblox-engine-api/eligibility/roblox-engine-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roblox-engine-api-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roblox-engine-api/ai-preferences/roblox-engine-api-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roblox-engine-api-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roblox-engine-api/data-license/roblox-engine-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roblox-engine-api-data-license.yml
created: '2024-11-07'
description: Roblox provides a suite of developer APIs for building experiences on the Roblox platform. The Engine API documents all classes, data types, enumerations, functions, events, callbacks, and properties for in-experience scripting in Luau. The Open Cloud REST API provides external programmatic access to Roblox platform resources including experiences, places, data stores, users, groups, assets, messaging, and more. In March 2026 Roblox launched new unified Open Cloud reference documentation.
examples:
- key_count: 2
  name: Roblox Get Universe Example
  slug: roblox-get-universe-example
- key_count: 2
  name: Roblox Set Datastore Entry Example
  slug: roblox-set-datastore-entry-example
finops:
- has_sources: false
  method: generated
  name: Roblox Engine API Finops
  primary_unit: request
  service_category: API
  slug: roblox-engine-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roblox-engine-api.png
json_schemas:
- name: Roblox Universe
  property_count: 7
  slug: roblox-universe
- name: Roblox User
  property_count: 9
  slug: roblox-user
json_structures:
- name: Roblox Universe Structure
  property_count: 0
  slug: roblox-universe-structure
jsonld:
- class_count: 30
  name: Roblox Engine Api Context
  property_count: 0
  slug: roblox-engine-api-context
layout: provider
modified: '2026-05-19'
name: Roblox Engine API
nav: Providers
network: true
overview: 'Roblox Engine API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Groups API, Messaging API, Places API, and 39 more. Tagged areas include Gaming, Game Development, Metaverse, Roblox, and Open Cloud.


  The Roblox Engine API catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Roblox Engine API''s developer surface includes changelog, support, getting-started guide, authentication, documentation, GitHub presence, engineering blog, and 43 more developer resources.'
plans:
- name: Roblox Engine API Plans Pricing
  plan_count: 3
  slug: roblox-engine-api-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Roblox Engine API Rate Limits
  slug: roblox-engine-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Roblox Engine API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: roblox-engine-api-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Roblox Engine API API Rules
  rule_count: 66
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 18
  slug: roblox-engine-api-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Roblox Engine API — roblox open cloud rules
  rule_count: 11
  severity_counts:
    error: 2
    hint: 0
    info: 4
    warn: 5
  slug: roblox-open-cloud-rules
scopes:
- name: Roblox Engine API Scopes
  scope_count: 48
  slug: roblox-engine-api-scopes
  summary_line: 48 scopes · authorizationCode
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 54.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.47
  coverage:
    artifact_dirs: 45
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 54.0
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/roblox-engine-api/roblox-engine-api-2026-06-20T193143.png
security:
- kind: authentication
  name: Roblox Engine API Authentication
  slug: roblox-engine-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Roblox Engine API Domain Security
  slug: roblox-engine-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Roblox Engine API Vulnerability Disclosure
  slug: roblox-engine-api-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-asset
  slug: create-asset
  url: https://artifacts.apis.io/roblox-engine-api/skills/create-asset.md
slug: roblox-engine-api
tags:
- Gaming
- Game Development
- Metaverse
- Roblox
- Open Cloud
website: https://www.roblox.com
---
