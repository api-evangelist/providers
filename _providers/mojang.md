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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Mojang Agentic Access
  operation_count: 29
  slug: mojang-agentic-access
  summary_line: 29 operations · 10 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Profanity filter, friends, chat preferences
  name: Mojang Attributes API
  slug: mojang-attributes-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Exchange Xbox Live tokens for Minecraft access tokens
  name: Mojang Authentication API
  slug: mojang-authentication-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Player privacy blocklist
  name: Mojang Blocklist API
  slug: mojang-blocklist-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Cape selection and visibility
  name: Mojang Capes API
  slug: mojang-capes-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Account ownership and entitlement checks
  name: Mojang Entitlements API
  slug: mojang-entitlements-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Friends graph (list, add, remove)
  name: Mojang Friends API
  slug: mojang-friends-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  conformant_ops: 1
  description: Signature keypairs and Mojang public keys
  name: Mojang Keys API
  slug: mojang-keys-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Online / playing presence reporting
  name: Mojang Presence API
  slug: mojang-presence-api
- baseURL: https://sessionserver.mojang.com
  baseurl_source: declared
  description: Server-policy artifacts (blocked servers)
  name: Mojang Server API
  slug: mojang-server-api
- baseURL: https://sessionserver.mojang.com
  baseurl_source: declared
  description: Login-handshake session verification
  name: Mojang Session API
  slug: mojang-session-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Skin selection, upload, and reset
  name: Mojang Skins API
  slug: mojang-skins-api
- baseURL: https://sessionserver.mojang.com
  baseurl_source: declared
  description: Player skin and cape texture lookup
  name: Mojang Textures API
  slug: mojang-textures-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Player UUID and username lookup
  name: Mojang Identity API
  slug: mojang-identity-api
- baseURL: https://api.minecraftservices.com
  baseurl_source: declared
  description: Authenticated profile and name management
  name: Mojang Profile API
  slug: mojang-profile-api
artifact_total: 169
collections:
- collection_type: open
  name: Minecraft Services Attributes API
  slug: open-mojang-attributes-api
- collection_type: open
  name: Minecraft Services Attributes Authentication API
  slug: open-mojang-authentication-api
- collection_type: open
  name: Minecraft Services Attributes Blocklist API
  slug: open-mojang-blocklist-api
- collection_type: open
  name: Minecraft Services Attributes Capes API
  slug: open-mojang-capes-api
- collection_type: open
  name: Minecraft Services Attributes Entitlements API
  slug: open-mojang-entitlements-api
- collection_type: open
  name: Minecraft Services Attributes Friends API
  slug: open-mojang-friends-api
- collection_type: open
  name: Minecraft Services Attributes Identity API
  slug: open-mojang-identity-api
- collection_type: open
  name: Minecraft Services Attributes Keys API
  slug: open-mojang-keys-api
- collection_type: open
  name: Minecraft Services API
  slug: open-mojang-minecraft-services
- collection_type: open
  name: Minecraft Services Attributes Presence API
  slug: open-mojang-presence-api
- collection_type: open
  name: Minecraft Services Attributes Profile API
  slug: open-mojang-profile-api
- collection_type: open
  name: Mojang Public API
  slug: open-mojang-public-api
- collection_type: open
  name: Minecraft Services Attributes Server API
  slug: open-mojang-server-api
- collection_type: open
  name: Minecraft Services Attributes Session API
  slug: open-mojang-session-api
- collection_type: open
  name: Mojang Session Server
  slug: open-mojang-session-server
- collection_type: open
  name: Minecraft Services Attributes Skins API
  slug: open-mojang-skins-api
- collection_type: open
  name: Minecraft Services Attributes Textures API
  slug: open-mojang-textures-api
common:
- group: build
  href: https://artifacts.apis.io/mojang/packages/mojang-packages.yml
  title: ''
  type: SDKs
  url: packages/mojang-packages.yml
- group: build
  href: https://artifacts.apis.io/mojang/packages/mojang-packages.yml
  title: ''
  type: Packages
  url: packages/mojang-packages.yml
- group: design
  href: https://artifacts.apis.io/mojang/rules/mojang-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mojang-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mojang/rules/mojang-rules.yml
  title: ''
  type: Spectral
  url: rules/mojang-rules.yml
- group: design
  href: https://artifacts.apis.io/mojang/rules/mojang-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mojang-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mojang/json-ld/mojang-session-server-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojang-session-server-context.jsonld
- group: design
  href: https://artifacts.apis.io/mojang/json-ld/mojang-public-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojang-public-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/mojang/json-ld/mojang-minecraft-services-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojang-minecraft-services-context.jsonld
- group: design
  href: https://artifacts.apis.io/mojang/json-ld/mojang-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojang-context.jsonld
- group: design
  href: https://artifacts.apis.io/mojang/vocabulary/mojang-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mojang-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mojang/data-model/mojang-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mojang-data-model.yml
- group: design
  href: https://artifacts.apis.io/mojang/errors/mojang-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mojang-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mojang/conformance/mojang-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mojang-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mojang/llms/mojang-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mojang-llms.txt
- group: agent
  href: https://artifacts.apis.io/mojang/well-known/mojang-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mojang-well-known.yml
- group: other
  href: https://artifacts.apis.io/mojang/hosts/mojang-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mojang-hosts.yml
- group: build
  href: https://artifacts.apis.io/mojang/integrations/mojang-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mojang-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mojang/vendors/mojang-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mojang-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.minecraft.net/hc/en-us/articles/360045950932-Minecraft-Getting-Started-with-Redstone
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Mojang/brigadier/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Mojang/brigadier/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Mojang/brigadier/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/mojang/agentic-access/mojang-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mojang-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mojang/security/mojang-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojang-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mojang/authentication/mojang-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mojang-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.minecraft.net
- group: docs
  title: ''
  type: Documentation
  url: https://minecraft.wiki/w/Mojang_API
- group: docs
  title: Microsoft / Xbox Authentication Flow
  type: Documentation
  url: https://minecraft.wiki/w/Microsoft_authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mojang
- group: build
  title: Brigadier Command Parser
  type: GitHubRepository
  url: https://github.com/Mojang/brigadier
- group: build
  title: DataFixerUpper
  type: GitHubRepository
  url: https://github.com/Mojang/DataFixerUpper
- group: build
  title: Bedrock Network Protocol Docs
  type: GitHubRepository
  url: https://github.com/Mojang/bedrock-protocol-docs
- group: build
  title: Bedrock Edition Add-on Samples
  type: GitHubRepository
  url: https://github.com/Mojang/bedrock-samples
- group: build
  title: Minecraft Creator Tools
  type: GitHubRepository
  url: https://github.com/Mojang/minecraft-creator-tools
- group: build
  title: Minecraft VS Code Debugger
  type: GitHubRepository
  url: https://github.com/Mojang/minecraft-debugger
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: operate
  href: https://artifacts.apis.io/mojang/rate-limits/mojang-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mojang-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mojang/vocabulary/mojang-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/mojang-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/mojang/rules/mojang-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mojang-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/mojang/json-ld/mojang-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mojang-api-context.jsonld
coverage:
  checked: '2026-11-05'
  detail: Mojang runs live public APIs on api.mojang.com, sessionserver.mojang.com and api.minecraftservices.com but publishes no OpenAPI or developer docs of its own; the only reference is the community minecraft.wiki page, so the contracts here remain community-derived.
  evidence:
  - status: 404
    url: https://api.minecraftservices.com/openapi.json
  - status: 404
    url: https://sessionserver.mojang.com/openapi.json
  - status: 404
    url: https://api.mojang.com/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: 'Mojang Studios is the developer of Minecraft. The Mojang / Minecraft Services API surface covers Minecraft player identity (UUID and profile lookup), skins and capes, name history and name change, server session verification, blocked server lists, player attributes (privacy, chat, friends settings), friends graph, presence, public keys for profile signature verification, and account entitlements. Endpoints span three hosts: the legacy api.mojang.com, the session-server sessionserver.mojang.com (Yggdrasil), and the modern Microsoft-side api.minecraftservices.com. Most read endpoints are public and unauthenticated; player-account endpoints require a Bearer Minecraft access token obtained via the Xbox Live / XSTS authentication chain.'
examples:
- key_count: 5
  name: Minecraft Services Authenticated Profile Example
  slug: minecraft-services-authenticated-profile-example
- key_count: 1
  name: Minecraft Services Ban Status Example
  slug: minecraft-services-ban-status-example
- key_count: 1
  name: Minecraft Services Blocklist Example
  slug: minecraft-services-blocklist-example
- key_count: 4
  name: Minecraft Services Cape Example
  slug: minecraft-services-cape-example
- key_count: 1
  name: Minecraft Services Cape Selection Example
  slug: minecraft-services-cape-selection-example
- key_count: 2
  name: Minecraft Services Change Skin Request Example
  slug: minecraft-services-change-skin-request-example
- key_count: 3
  name: Minecraft Services Entitlement Item Example
  slug: minecraft-services-entitlement-item-example
- key_count: 3
  name: Minecraft Services Entitlements Example
  slug: minecraft-services-entitlements-example
- key_count: 2
  name: Minecraft Services Friend Example
  slug: minecraft-services-friend-example
- key_count: 3
  name: Minecraft Services Friend Update Request Example
  slug: minecraft-services-friend-update-request-example
- key_count: 4
  name: Minecraft Services Friends List Example
  slug: minecraft-services-friends-list-example
- key_count: 1
  name: Minecraft Services Friends Preferences Example
  slug: minecraft-services-friends-preferences-example
- key_count: 5
  name: Minecraft Services Minecraft Access Token Example
  slug: minecraft-services-minecraft-access-token-example
- key_count: 1
  name: Minecraft Services Name Availability Example
  slug: minecraft-services-name-availability-example
- key_count: 3
  name: Minecraft Services Name Change Info Example
  slug: minecraft-services-name-change-info-example
- key_count: 4
  name: Minecraft Services Player Attributes Example
  slug: minecraft-services-player-attributes-example
- key_count: 2
  name: Minecraft Services Player Attributes Update Example
  slug: minecraft-services-player-attributes-update-example
- key_count: 5
  name: Minecraft Services Player Certificates Example
  slug: minecraft-services-player-certificates-example
- key_count: 3
  name: Minecraft Services Presence Entry Example
  slug: minecraft-services-presence-entry-example
- key_count: 2
  name: Minecraft Services Presence Report Example
  slug: minecraft-services-presence-report-example
- key_count: 4
  name: Minecraft Services Privilege Map Example
  slug: minecraft-services-privilege-map-example
- key_count: 1
  name: Minecraft Services Profanity Filter Preferences Example
  slug: minecraft-services-profanity-filter-preferences-example
- key_count: 2
  name: Minecraft Services Profile Example
  slug: minecraft-services-profile-example
- key_count: 1
  name: Minecraft Services Public Key Entry Example
  slug: minecraft-services-public-key-entry-example
- key_count: 3
  name: Minecraft Services Public Keys Example
  slug: minecraft-services-public-keys-example
- key_count: 6
  name: Minecraft Services Skin Example
  slug: minecraft-services-skin-example
- key_count: 2
  name: Minecraft Services Xbox Login Request Example
  slug: minecraft-services-xbox-login-request-example
- key_count: 2
  name: Public Api Name Change Example
  slug: public-api-name-change-example
- key_count: 4
  name: Public Api Profile Example
  slug: public-api-profile-example
- key_count: 3
  name: Public Api Sale Statistics Example
  slug: public-api-sale-statistics-example
- key_count: 1
  name: Public Api Sale Statistics Request Example
  slug: public-api-sale-statistics-request-example
- key_count: 3
  name: Session Server Join Request Example
  slug: session-server-join-request-example
- key_count: 4
  name: Session Server Session Profile Example
  slug: session-server-session-profile-example
- key_count: 3
  name: Session Server Session Property Example
  slug: session-server-session-property-example
image: https://www.minecraft.net/etc.clientlibs/minecraft/clientlibs/main/resources/img/menu/menu-buy--reversed.gif
json_schemas:
- name: AuthenticatedProfile
  property_count: 5
  slug: minecraft-services-authenticated-profile
- name: BanStatus
  property_count: 1
  slug: minecraft-services-ban-status
- name: Blocklist
  property_count: 1
  slug: minecraft-services-blocklist
- name: Cape
  property_count: 4
  slug: minecraft-services-cape
- name: CapeSelection
  property_count: 1
  slug: minecraft-services-cape-selection
- name: ChangeSkinRequest
  property_count: 2
  slug: minecraft-services-change-skin-request
- name: EntitlementItem
  property_count: 3
  slug: minecraft-services-entitlement-item
- name: Entitlements
  property_count: 3
  slug: minecraft-services-entitlements
- name: Friend
  property_count: 2
  slug: minecraft-services-friend
- name: FriendUpdateRequest
  property_count: 3
  slug: minecraft-services-friend-update-request
- name: FriendsList
  property_count: 4
  slug: minecraft-services-friends-list
- name: FriendsPreferences
  property_count: 1
  slug: minecraft-services-friends-preferences
- name: MinecraftAccessToken
  property_count: 5
  slug: minecraft-services-minecraft-access-token
- name: NameAvailability
  property_count: 1
  slug: minecraft-services-name-availability
- name: NameChangeInfo
  property_count: 3
  slug: minecraft-services-name-change-info
- name: PlayerAttributes
  property_count: 4
  slug: minecraft-services-player-attributes
- name: PlayerAttributesUpdate
  property_count: 2
  slug: minecraft-services-player-attributes-update
- name: PlayerCertificates
  property_count: 5
  slug: minecraft-services-player-certificates
- name: PresenceEntry
  property_count: 3
  slug: minecraft-services-presence-entry
- name: PresenceReport
  property_count: 2
  slug: minecraft-services-presence-report
- name: PrivilegeMap
  property_count: 4
  slug: minecraft-services-privilege-map
- name: ProfanityFilterPreferences
  property_count: 1
  slug: minecraft-services-profanity-filter-preferences
- name: Profile
  property_count: 2
  slug: minecraft-services-profile
- name: PublicKeyEntry
  property_count: 1
  slug: minecraft-services-public-key-entry
- name: PublicKeys
  property_count: 3
  slug: minecraft-services-public-keys
- name: Skin
  property_count: 6
  slug: minecraft-services-skin
- name: XboxLoginRequest
  property_count: 2
  slug: minecraft-services-xbox-login-request
- name: AuthenticatedProfile
  property_count: 5
  slug: mojang-authenticated-profile
- name: Blocklist
  property_count: 1
  slug: mojang-blocklist
- name: CapeSelection
  property_count: 1
  slug: mojang-cape-selection
- name: ChangeSkinRequest
  property_count: 2
  slug: mojang-change-skin-request
- name: Entitlements
  property_count: 3
  slug: mojang-entitlements
- name: FriendUpdateRequest
  property_count: 3
  slug: mojang-friend-update-request
- name: FriendsList
  property_count: 4
  slug: mojang-friends-list
- name: JoinRequest
  property_count: 3
  slug: mojang-join-request
- name: MinecraftAccessToken
  property_count: 5
  slug: mojang-minecraft-access-token
- name: NameAvailability
  property_count: 1
  slug: mojang-name-availability
- name: NameChangeInfo
  property_count: 3
  slug: mojang-name-change-info
- name: NameChange
  property_count: 2
  slug: mojang-name-change
- name: PlayerAttributes
  property_count: 4
  slug: mojang-player-attributes
- name: PlayerAttributesUpdate
  property_count: 2
  slug: mojang-player-attributes-update
- name: PlayerCertificates
  property_count: 5
  slug: mojang-player-certificates
- name: PresenceEntry
  property_count: 3
  slug: mojang-presence-entry
- name: PresenceReport
  property_count: 2
  slug: mojang-presence-report
- name: Profile_2
  property_count: 4
  slug: mojang-profile-2
- name: Profile
  property_count: 2
  slug: mojang-profile
- name: PublicKeys
  property_count: 3
  slug: mojang-public-keys
- name: SaleStatisticsRequest
  property_count: 1
  slug: mojang-sale-statistics-request
- name: SaleStatistics
  property_count: 3
  slug: mojang-sale-statistics
- name: SessionProfile
  property_count: 4
  slug: mojang-session-profile
- name: XboxLoginRequest
  property_count: 2
  slug: mojang-xbox-login-request
- name: NameChange
  property_count: 2
  slug: public-api-name-change
- name: Profile
  property_count: 4
  slug: public-api-profile
- name: SaleStatisticsRequest
  property_count: 1
  slug: public-api-sale-statistics-request
- name: SaleStatistics
  property_count: 3
  slug: public-api-sale-statistics
- name: JoinRequest
  property_count: 3
  slug: session-server-join-request
- name: SessionProfile
  property_count: 4
  slug: session-server-session-profile
- name: SessionProperty
  property_count: 3
  slug: session-server-session-property
json_structures:
- name: Minecraft Services Authenticated Profile Structure
  property_count: 5
  slug: minecraft-services-authenticated-profile-structure
- name: Minecraft Services Ban Status Structure
  property_count: 1
  slug: minecraft-services-ban-status-structure
- name: Minecraft Services Blocklist Structure
  property_count: 1
  slug: minecraft-services-blocklist-structure
- name: Minecraft Services Cape Selection Structure
  property_count: 1
  slug: minecraft-services-cape-selection-structure
- name: Minecraft Services Cape Structure
  property_count: 4
  slug: minecraft-services-cape-structure
- name: Minecraft Services Change Skin Request Structure
  property_count: 2
  slug: minecraft-services-change-skin-request-structure
- name: Minecraft Services Entitlement Item Structure
  property_count: 3
  slug: minecraft-services-entitlement-item-structure
- name: Minecraft Services Entitlements Structure
  property_count: 3
  slug: minecraft-services-entitlements-structure
- name: Minecraft Services Friend Structure
  property_count: 2
  slug: minecraft-services-friend-structure
- name: Minecraft Services Friend Update Request Structure
  property_count: 3
  slug: minecraft-services-friend-update-request-structure
- name: Minecraft Services Friends List Structure
  property_count: 4
  slug: minecraft-services-friends-list-structure
- name: Minecraft Services Friends Preferences Structure
  property_count: 1
  slug: minecraft-services-friends-preferences-structure
- name: Minecraft Services Minecraft Access Token Structure
  property_count: 5
  slug: minecraft-services-minecraft-access-token-structure
- name: Minecraft Services Name Availability Structure
  property_count: 1
  slug: minecraft-services-name-availability-structure
- name: Minecraft Services Name Change Info Structure
  property_count: 3
  slug: minecraft-services-name-change-info-structure
- name: Minecraft Services Player Attributes Structure
  property_count: 4
  slug: minecraft-services-player-attributes-structure
- name: Minecraft Services Player Attributes Update Structure
  property_count: 2
  slug: minecraft-services-player-attributes-update-structure
- name: Minecraft Services Player Certificates Structure
  property_count: 5
  slug: minecraft-services-player-certificates-structure
- name: Minecraft Services Presence Entry Structure
  property_count: 3
  slug: minecraft-services-presence-entry-structure
- name: Minecraft Services Presence Report Structure
  property_count: 2
  slug: minecraft-services-presence-report-structure
- name: Minecraft Services Privilege Map Structure
  property_count: 4
  slug: minecraft-services-privilege-map-structure
- name: Minecraft Services Profanity Filter Preferences Structure
  property_count: 1
  slug: minecraft-services-profanity-filter-preferences-structure
- name: Minecraft Services Profile Structure
  property_count: 2
  slug: minecraft-services-profile-structure
- name: Minecraft Services Public Key Entry Structure
  property_count: 1
  slug: minecraft-services-public-key-entry-structure
- name: Minecraft Services Public Keys Structure
  property_count: 3
  slug: minecraft-services-public-keys-structure
- name: Minecraft Services Skin Structure
  property_count: 6
  slug: minecraft-services-skin-structure
- name: Minecraft Services Xbox Login Request Structure
  property_count: 2
  slug: minecraft-services-xbox-login-request-structure
- name: Public Api Name Change Structure
  property_count: 2
  slug: public-api-name-change-structure
- name: Public Api Profile Structure
  property_count: 4
  slug: public-api-profile-structure
- name: Public Api Sale Statistics Request Structure
  property_count: 1
  slug: public-api-sale-statistics-request-structure
- name: Public Api Sale Statistics Structure
  property_count: 3
  slug: public-api-sale-statistics-structure
- name: Session Server Join Request Structure
  property_count: 3
  slug: session-server-join-request-structure
- name: Session Server Session Profile Structure
  property_count: 4
  slug: session-server-session-profile-structure
- name: Session Server Session Property Structure
  property_count: 3
  slug: session-server-session-property-structure
jsonld:
- class_count: 0
  name: Mojang Api Context
  property_count: 0
  slug: mojang-api-context
- class_count: 36
  name: Mojang Context
  property_count: 75
  slug: mojang-context
- class_count: 32
  name: Mojang Minecraft Services Context
  property_count: 55
  slug: mojang-minecraft-services-context
- class_count: 5
  name: Mojang Public Api Context
  property_count: 8
  slug: mojang-public-api-context
- class_count: 4
  name: Mojang Session Server Context
  property_count: 8
  slug: mojang-session-server-context
layout: provider
modified: '2026-05-30'
name: Mojang
nav: Providers
network: true
overview: 'Mojang is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Attributes API, Authentication API, Blocklist API, and 11 more. Tagged areas include Minecraft, Gaming, Identity, Player Profiles, and Sessions.


  The Mojang catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Mojang''s developer surface includes getting-started guide, authentication, documentation, and 37 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 6
  name: Mojang Rate Limits
  slug: mojang-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mojang — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: mojang-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Mojang API Rules
  rule_count: 75
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 7
  slug: mojang-rules
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Mojang API Rules
  rule_count: 48
  severity_counts:
    error: 12
    hint: 0
    info: 12
    warn: 24
  slug: mojang-spectral-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: -0.49
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 31.8
    contract_quality: 32.5
    developer_ergonomics: 33.7
    discoverability: 78.6
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 17
      marker_coverage: 100.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mojang/mojang-2026-06-20T185707.png
security:
- kind: authentication
  name: Mojang Authentication
  slug: mojang-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mojang Domain Security
  slug: mojang-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mojang
tags:
- Minecraft
- Gaming
- Identity
- Player Profiles
- Sessions
- Public APIs
- Video Games
website: https://www.minecraft.net
---
