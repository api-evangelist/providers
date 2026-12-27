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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 525
  human_in_the_loop: 31
  name: Roblox Agentic Access
  operation_count: 1106
  slug: roblox-agentic-access
  summary_line: 1106 operations · 525 acting · 31 human-in-the-loop
api_count: 1
apis:
- description: The Data Stores Open Cloud API reads and writes persistent key-value data for an experience from outside the engine, including standard data stores and ordered data stores. Used by build pipelines, Li
  name: Roblox Open Cloud Data Stores
  slug: roblox-open-cloud-datastores
- description: The Messaging Service Open Cloud API publishes messages to a topic that running game servers can subscribe to via the in-engine MessagingService class, enabling cross-server and external-to-engine bro
  name: Roblox Open Cloud Messaging Service
  slug: roblox-open-cloud-messaging-service
- description: The Place Publishing Open Cloud API uploads .rbxl or .rbxlx files to a place in a universe and either saves or publishes the new version, enabling CI/CD pipelines for Roblox experiences.
  name: Roblox Open Cloud Place Publishing
  slug: roblox-open-cloud-place-publishing
- description: The Assets Open Cloud API creates, updates, and reads assets (audio, decals, images, models, mesh parts) on behalf of a user or group, used by asset pipelines and content factories.
  name: Roblox Open Cloud Assets
  slug: roblox-open-cloud-assets
- description: The Roblox Engine API is the in-engine scripting surface used inside experiences and Studio plugins. It is written in Luau, Roblox's typed dialect of Lua 5.1, and exposes thousands of classes includin
  name: Roblox Engine API (Luau)
  slug: roblox-engine-api-luau
- description: The Roblox Studio Plugin API is a superset of the Engine API available to plugins running inside Roblox Studio. It exposes plugin-only services for toolbars, dock widgets, selection, ChangeHistoryServ
  name: Roblox Studio Plugin API
  slug: roblox-studio-plugin-api
- description: Roblox OAuth 2.0 lets third-party applications authenticate Roblox users and obtain scoped access tokens to call permitted Open Cloud resources on the user's behalf. Apps are registered in the Creator
  name: Roblox OAuth 2.0
  slug: roblox-oauth2
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access and manage Roblox account information, including Service Efficiency billing accounts. [Retrieve](#ServiceEfficiencyApi_GetAccountForUser) and [update](#ServiceEfficiencyApi_UpdateAccountForUser
  name: Roblox Accounts API
  slug: roblox-accounts-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Run ads on Roblox with the Ads API: create and manage ad campaigns, ads, creatives, and billing for your experiences. [Find experiences you can advertise](#ListAdvertisableUniverses) and [get campaign'
  name: Roblox Advertising API
  slug: roblox-advertising-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Query analytics data, compare your metrics against benchmarks, manage custom dashboards, manage analytics alerts, and access error reports for your experiences programmatically. See the [Analytics gui
  name: Roblox Analytics API
  slug: roblox-analytics-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Upload, update, and manage assets programmatically. Supported asset types include Audio, Decals, Images, Models, Meshes, and Videos. For detailed implementation, see the [Assets Usage Guide](/cloud/gu
  name: Roblox Assets API
  slug: roblox-assets-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Customize user avatars and manage outfits programmatically, including [retrieving a user's avatar configuration](#avatar_get_v4_avatar_users__userId_), body colors, scales, [thumbnail generation](#Clo
  name: Roblox Avatars API
  slug: roblox-avatars-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Create and manage experience badges to recognize player achievements. [Create](#post_legacy_badges_v1_universes__universeId__badges) and [update](#patch_legacy_badges_v1_badges__badgeId_) badges with '
  name: Roblox Badges API
  slug: roblox-badges-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage user restrictions using the Ban API, which includes real-time alt account detection. [Universe-level bans](#Cloud_UpdateUserRestriction__Using_Universes) affect all places, while [place-level b
  name: Roblox Bans and blocks API
  slug: roblox-bans-and-blocks-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your in-experience config values in real time without restarting servers. See the [Configs guide](https://create.roblox.com/docs/cloud/guides/configs) for Open Cloud setup and usage.
  name: Roblox Configs API
  slug: roblox-configs-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage user connections, such as [viewing pending trusted friend requests](#friends_get_v1_my_trusted_friends_requests), [retrieving the pending trusted friend request count](#friends_get_v1_user_trus
  name: Roblox Connections API
  slug: roblox-connections-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your presence on the [Creator Store](/production/creator-store). [Create](#Cloud_CreateCreatorStoreProduct) and [update](#Cloud_UpdateCreatorStoreProduct) product listings for your assets, [che
  name: Roblox Creator Store API
  slug: roblox-creator-store-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage persistent player data using standard data stores, ordered data stores, and memory stores. See the [Data Stores Guide](/cloud/guides/data-stores) for implementation examples. Common use cases i
  name: Roblox Data and memory stores API
  slug: roblox-data-and-memory-stores-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage developer products for repeatable in-experience purchases like in-game currency, consumables, or temporary boosts. [Create](#DeveloperProducts_CreateDeveloperProductV2) and [update](
  name: Roblox Developer products API
  slug: roblox-developer-products-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage and analyze experiments for your experiences programmatically. See the [Experiments guide](https://create.roblox.com/docs/production/experiments) for setup and usage.
  name: Roblox Experiments API
  slug: roblox-experiments-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Create and manage scheduled game events for a universe — announce content updates, drops, and live moments, and let players discover and RSVP to them. Common use cases include: - **Create an event**: '
  name: Roblox Game Events API
  slug: roblox-game-events-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage game passes to monetize your experiences. Game passes provide one-time purchases that grant permanent benefits to players. [Create](#GamePasses_CreateGamePass) and [update](#GamePass
  name: Roblox Game passes API
  slug: roblox-game-passes-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access Roblox's generative AI capabilities for content creation and translation. These APIs enable you to [translate in-game text](#Cloud_TranslateText) between supported languages and [generate speec
  name: Roblox Generative AI API
  slug: roblox-generative-ai-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Manage Roblox groups including memberships, roles, and group settings. Common use cases include: - Membership management: [Accept](#Cloud_AcceptGroupJoinRequest) or [decline](#Cloud_DeclineGroupJoinRe'
  name: Roblox Groups API
  slug: roblox-groups-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage your favorites, experience notifications, and assets you voted on. [List experiences opted-in for notifications for a user](#get_legacy_followings_v1_users__userId__universes), [manage favorite
  name: Roblox Interactions API
  slug: roblox-interactions-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access user inventories to verify ownership and display player collections. For detailed implementation details, see the [Inventory guide](/cloud/guides/inventory). You can [retrieve and check](#Cloud
  name: Roblox Inventories API
  slug: roblox-inventories-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Extend [built-in Roblox localization features](production/localization) with automation. Common use cases include: - Content translation: Update localized names and descriptions for [badges](#patch_le'
  name: Roblox Localization API
  slug: roblox-localization-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Run Luau scripts headlessly in a Roblox place via Open Cloud for automated testing, game configuration, and procedural generation, with full DataModel and engine Luau API access. Tasks can run for up '
  name: Roblox Luau Execution API
  slug: roblox-luau-execution-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Configure and manage matchmaking for your experiences. Matchmaking APIs help you create fair, balanced matches by considering player skill, preferences, and latency. Common use cases include: - Player'
  name: Roblox Matchmaking API
  slug: roblox-matchmaking-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Retrieve configuration metadata and system information from various Roblox services, including settings, quotas, and limits.
  name: Roblox Metadata API
  slug: roblox-metadata-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Send personalized notifications to re-engage players and keep them informed about your experience. Each user can receive one notification per day from a given experience. See the [Experience Notificat
  name: Roblox Notifications API
  slug: roblox-notifications-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Monitor and manage game servers and inspect play sessions for an experience. Common use cases include: - Server discovery: [List active game servers](#GameServers_ListGameServers) for a specific place'
  name: Roblox Observability API
  slug: roblox-observability-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage places, update instance properties, and publish place versions programmatically. See the [Engine Instances Guide](/cloud/guides/instance) and [Place Publishing Guide](/cloud/guides/usage-place-
  name: Roblox Places API
  slug: roblox-places-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Create and manage private servers for your experiences, including server creation, access control, and subscription management.
  name: Roblox Private servers API
  slug: roblox-private-servers-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Query public platform data as a qualified researcher. Submit a structured query, check its status, and download its results once it completes. You can also retrieve your own researcher role grants.
  name: Roblox Research API
  slug: roblox-research-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Manage Service Efficiency accounts and billing for users and groups, and configure consumer settings for a universe. Common use cases include: - Account management: [Retrieve](#ServiceEfficiencyApi_Ge'
  name: Roblox Service Efficiency API
  slug: roblox-service-efficiency-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Legacy endpoints for sponsoring Marketplace items, such as avatar items, bundles, and passes, and for ad click tracking. These endpoints use cookie authentication. To create and manage ad campaigns fr
  name: Roblox Sponsored items API
  slug: roblox-sponsored-items-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage Team Create collaborative sessions for your experiences, including session monitoring, membership management, and collaboration settings. [Retrieve place](#Annotations_GetPlacePreference) and [
  name: Roblox Team Create API
  slug: roblox-team-create-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Upload and manage creator-provided homepage thumbnail variants for an experience, then choose which player groups see each variant. Unlike the Thumbnails feature, these APIs manage homepage images and
  name: Roblox Thumbnail Personalization API
  slug: roblox-thumbnail-personalization-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Generate and retrieve thumbnails for [users](#Cloud_GenerateUserThumbnail), [experiences](#post_legacy_game_internationalization_v1_game_thumbnails_games__gameId__language_codes__languageCode__image),
  name: Roblox Thumbnails API
  slug: roblox-thumbnails-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage item trades between users on the Roblox platform. [Check trade eligibility](#trades_get_v2_users__userId__can_trade_with) between users, [retrieve trade details](#trades_get_v2_trades__tradeId_
  name: Roblox Trades API
  slug: roblox-trades-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Manage experiences (universes), publish updates, and communicate with live servers. See the [Messaging Usage Guide](/cloud/guides/usage-messaging) and [Place Publishing Guide](/cloud/guides/usage-plac
  name: Roblox Universes API
  slug: roblox-universes-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: Access user profile pages. [Retrieve user descriptions](#users_get_v1_description), [badges](#badges_get_v1_users__userId__badges), [avatar configuration](#avatar_get_v1_users__userId__avatar), and [w
  name: Roblox User profiles API
  slug: roblox-user-profiles-api
- baseURL: https://apis.roblox.com
  baseurl_source: declared
  description: 'Retrieve user information, manage inventories, and restrict users from your experience. See the [Inventory Guide](/cloud/guides/inventory) for code examples. Common use cases include: - User lookup: ['
  name: Roblox Users API
  slug: roblox-users-api
artifact_total: 63
common:
- group: agent
  href: https://artifacts.apis.io/roblox/agentic-access/roblox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roblox-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/roblox/rules/roblox-creator-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/roblox-creator-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/roblox/json-ld/roblox-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/roblox-context.jsonld
- group: design
  href: https://artifacts.apis.io/roblox/vocabulary/roblox-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roblox-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roblox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roblox/data-model/roblox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/roblox-data-model.yml
- group: operate
  href: https://artifacts.apis.io/roblox/changelog/roblox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roblox-changelog.yml
- group: design
  href: https://artifacts.apis.io/roblox/conventions/roblox-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/roblox-conventions.yml
- group: design
  href: https://artifacts.apis.io/roblox/conventions/roblox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/roblox-conventions.yml
- group: design
  href: https://artifacts.apis.io/roblox/errors/roblox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roblox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roblox/conformance/roblox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roblox-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roblox/llms/roblox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roblox-llms.txt
- group: auth
  href: https://artifacts.apis.io/roblox/well-known/roblox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roblox-security.txt
- group: agent
  href: https://artifacts.apis.io/roblox/well-known/roblox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roblox-well-known.yml
- group: other
  href: https://artifacts.apis.io/roblox/hosts/roblox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roblox-hosts.yml
- group: build
  href: https://artifacts.apis.io/roblox/integrations/roblox-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/roblox-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/roblox/vendors/roblox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roblox-vendors.yml
- group: build
  href: https://artifacts.apis.io/roblox/packages/roblox-packages.yml
  title: ''
  type: SDKs
  url: packages/roblox-packages.yml
- group: build
  href: https://artifacts.apis.io/roblox/packages/roblox-packages.yml
  title: ''
  type: Packages
  url: packages/roblox-packages.yml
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
  href: https://artifacts.apis.io/roblox/scopes/roblox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/roblox-scopes.yml
- group: auth
  href: https://artifacts.apis.io/roblox/authentication/roblox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roblox-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/roblox/plans/roblox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roblox-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roblox/rate-limits/roblox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roblox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roblox/finops/roblox-finops.yml
  title: ''
  type: FinOps
  url: finops/roblox-finops.yml
- group: auth
  href: https://artifacts.apis.io/roblox/security/roblox-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roblox-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roblox/security/roblox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roblox-domain-security.yml
- group: company
  title: Roblox Website
  type: Website
  url: https://www.roblox.com
- group: start
  title: Roblox Creator Hub
  type: Portal
  url: https://create.roblox.com
- group: docs
  title: Roblox Creator Documentation
  type: Documentation
  url: https://create.roblox.com/docs
- group: docs
  title: Roblox Cloud Documentation
  type: Documentation
  url: https://create.roblox.com/docs/cloud
- group: docs
  title: Open Cloud API Reference
  type: APIReference
  url: https://create.roblox.com/docs/cloud/reference
- group: auth
  title: Open Cloud Authentication
  type: Authentication
  url: https://create.roblox.com/docs/cloud/auth
- group: other
  title: Roblox Creator Store
  type: Marketplace
  url: https://create.roblox.com/store
- group: other
  title: Creator Hub Credentials
  type: Credentials
  url: https://create.roblox.com/dashboard/credentials
- group: operate
  title: Roblox Developer Forum
  type: Forums
  url: https://devforum.roblox.com
- group: other
  title: Luau Language
  type: Language
  url: https://luau.org
- group: build
  title: Luau on GitHub
  type: GitHubRepository
  url: https://github.com/luau-lang/luau
- group: build
  title: Roblox on GitHub
  type: GitHubOrganization
  url: https://github.com/Roblox
- group: operate
  title: Roblox Status
  type: Status
  url: https://status.roblox.com
- group: operate
  title: Roblox Help
  type: Support
  url: https://en.help.roblox.com
- group: commercial
  title: Roblox Terms of Use
  type: TermsOfService
  url: https://www.roblox.com/info/terms
- group: commercial
  title: Roblox Privacy Policy
  type: PrivacyPolicy
  url: https://www.roblox.com/info/privacy
- group: docs
  title: Roblox Community Standards
  type: CommunityGuidelines
  url: https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Community-Standards
- group: company
  title: Roblox Blog
  type: Blog
  url: https://blog.roblox.com
- group: other
  title: Roblox Corporation
  type: ParentCompany
  url: https://corp.roblox.com
- group: other
  title: Roblox on X
  type: X
  url: https://x.com/Roblox
- group: company
  title: Roblox on Facebook
  type: Facebook
  url: https://www.facebook.com/Roblox
- group: company
  title: Roblox on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/roblox
- group: learn
  title: Roblox on YouTube
  type: YouTube
  url: https://www.youtube.com/@Roblox
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Roblox/creator-docs/blob/4fc8478587ee7c1a412403d76baff4d0ede578d4/tools/checks/utils/openapi/spectral.yml
- group: commercial
  href: https://artifacts.apis.io/roblox/terms/roblox-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roblox-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roblox/privacy/roblox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roblox-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/roblox/eligibility/roblox-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roblox-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roblox/ai-preferences/roblox-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roblox-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roblox/data-license/roblox-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roblox-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/roblox/roblox-studio-agent-plugin
created: '2024-01-01'
description: 'Roblox is a user-generated content platform where creators build, publish, and monetize immersive 3D experiences using Roblox Studio and the Luau scripting language. Roblox exposes three distinct developer surfaces: the in-engine Luau scripting API (Roblox Engine API) running inside experiences and Studio plugins, the Roblox Studio plugin API for editor tooling, and the Open Cloud API (apis.roblox.com) for external programmatic access from servers, build pipelines, and back-office tools. The Open Cloud surface covers DataStores, Memory Stores, Messaging Service, Place Publishing, Universes, Assets, Inventory, Users, Groups, Notifications, Subscriptions, and Luau Execution, authenticated either with API keys scoped per-resource or with OAuth 2.0 for third-party apps. Roblox also publishes deep documentation for the Engine API at create.roblox.com/docs and the legacy ROBLOX Web APIs that power the website (subdomains such as users.roblox.com, groups.roblox.com, inventory.roblox.com),
  which remain undocumented for third parties.'
finops:
- has_sources: false
  method: generated
  name: Roblox Finops
  primary_unit: ''
  service_category: API
  slug: roblox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roblox.png
json_schemas:
- name: LuauExecutionSessionTask
  property_count: 12
  slug: roblox-luau-execution-session-task
- name: MarketplaceFiatService.CreatorStoreProduct
  property_count: 15
  slug: roblox-marketplace-fiat-service-creator-store-product
- name: Roblox.Catalog.Api.CatalogSearchDetailedCompleteResponseItemV2
  property_count: 42
  slug: roblox-roblox-catalog-api-catalog-search-detailed-complete-response-item-v2
- name: Roblox.ItemConfiguration.Api.CheckItemConfigurationAccessResponse
  property_count: 2
  slug: roblox-roblox-item-configuration-api-check-item-configuration-access-response
- name: Roblox.ItemConfiguration.Api.CheckItemPublishAccessResponse
  property_count: 2
  slug: roblox-roblox-item-configuration-api-check-item-publish-access-response
- name: Roblox.ItemConfiguration.Api.CheckItemUploadAccessResponse
  property_count: 2
  slug: roblox-roblox-item-configuration-api-check-item-upload-access-response
jsonld:
- class_count: 120
  name: Roblox Context
  property_count: 275
  slug: roblox-context
layout: provider
modified: '2026-05-23'
name: Roblox
nav: Providers
network: true
overview: 'Roblox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Accounts API, Advertising API, Analytics API, and 41 more. Tagged areas include Assets, Datastores, Game Development, Games, and Luau.


  The Roblox catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Roblox''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, API reference, status page, and 55 more developer resources.'
plans:
- name: Roblox Plans Pricing
  plan_count: 1
  slug: roblox-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Roblox Rate Limits
  slug: roblox-rate-limits
rules:
- authorship: provider
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Roblox — creator docs rules
  rule_count: 5
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: roblox-creator-docs-spectral-rules
scopes:
- name: Roblox Scopes
  scope_count: 47
  slug: roblox-scopes
  summary_line: 47 scopes · authorizationCode
score:
  band: strong
  composite: 61.2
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
    base: 54.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.23
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.3
    catalog_earned_first_party: 15.0
    catalog_gap: 37.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 53.8
    contract_quality: 63.3
    developer_ergonomics: 41.3
    discoverability: 87.5
    operational_transparency: 47.6
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/roblox/roblox-2026-06-20T193141.png
security:
- kind: authentication
  name: Roblox Authentication
  slug: roblox-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Roblox Domain Security
  slug: roblox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Roblox Vulnerability Disclosure
  slug: roblox-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: roblox-analytics-create-and-publish-dashboard
  slug: roblox-analytics-create-and-publish-dashboard
  url: https://artifacts.apis.io/roblox/skills/roblox-analytics-create-and-publish-dashboard.md
- name: roblox-create-update-game-pass
  slug: roblox-create-update-game-pass
  url: https://artifacts.apis.io/roblox/skills/roblox-create-update-game-pass.md
- name: roblox-get-and-update-user-account
  slug: roblox-get-and-update-user-account
  url: https://artifacts.apis.io/roblox/skills/roblox-get-and-update-user-account.md
slug: roblox
tags:
- Assets
- Datastores
- Game Development
- Games
- Luau
- Messaging
- Open Cloud
- Roblox
- Scripting
- Studio
- UGC
- Universes
- Video Games
- Gaming
website: https://www.roblox.com
---
