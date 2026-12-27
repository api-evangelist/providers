---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Blizzard Entertainment Agentic Access
  operation_count: 26
  slug: blizzard-entertainment-agentic-access
  summary_line: 26 operations · 2 acting
api_count: 5
apis:
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve achievement reference data.
  name: Blizzard Entertainment Achievements API
  slug: blizzard-entertainment-achievements-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve Diablo III act reference data.
  name: Blizzard Entertainment Acts API
  slug: blizzard-entertainment-acts-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve artisan and recipe reference data.
  name: Blizzard Entertainment Artisans API
  slug: blizzard-entertainment-artisans-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve live auction-house listings per connected realm.
  name: Blizzard Entertainment Auctions API
  slug: blizzard-entertainment-auctions-api
- baseURL: https://oauth.battle.net
  baseurl_source: declared
  description: User-context authorization endpoints.
  name: Blizzard Entertainment Authorization API
  slug: blizzard-entertainment-authorization-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve Hearthstone card-back data.
  name: Blizzard Entertainment Card Backs API
  slug: blizzard-entertainment-card-backs-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Search and retrieve Hearthstone cards.
  name: Blizzard Entertainment Cards API
  slug: blizzard-entertainment-cards-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Decode Hearthstone deck codes.
  name: Blizzard Entertainment Decks API
  slug: blizzard-entertainment-decks-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve guild profile data.
  name: Blizzard Entertainment Guilds API
  slug: blizzard-entertainment-guilds-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve item type and item reference data.
  name: Blizzard Entertainment Items API
  slug: blizzard-entertainment-items-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve ladder, grandmaster, and season data.
  name: Blizzard Entertainment Ladders API
  slug: blizzard-entertainment-ladders-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve Hearthstone metadata reference data.
  name: Blizzard Entertainment Metadata API
  slug: blizzard-entertainment-metadata-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve mount index and detail data.
  name: Blizzard Entertainment Mounts API
  slug: blizzard-entertainment-mounts-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve realm and connected-realm reference data.
  name: Blizzard Entertainment Realms API
  slug: blizzard-entertainment-realms-api
- baseURL: https://oauth.battle.net
  baseurl_source: declared
  description: Token issuance and inspection endpoints.
  name: Blizzard Entertainment Token API
  slug: blizzard-entertainment-token-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve character class and skill reference data.
  name: Blizzard Entertainment Characters API
  slug: blizzard-entertainment-characters-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Retrieve player career and hero profile data.
  name: Blizzard Entertainment Profiles API
  slug: blizzard-entertainment-profiles-api
- baseURL: https://oauth.battle.net
  baseurl_source: declared
  description: OpenID Connect userinfo endpoint.
  name: Blizzard Entertainment User Info API
  slug: blizzard-entertainment-user-info-api
artifact_total: 66
collections:
- collection_type: open
  name: Diablo III Community API
  slug: open-blizzard-diablo-iii
- collection_type: open
  name: Diablo III Community Achievements API
  slug: open-blizzard-entertainment-achievements-api
- collection_type: open
  name: Diablo III Community Achievements Acts API
  slug: open-blizzard-entertainment-acts-api
- collection_type: open
  name: Diablo III Community Achievements Artisans API
  slug: open-blizzard-entertainment-artisans-api
- collection_type: open
  name: Diablo III Community Achievements Auctions API
  slug: open-blizzard-entertainment-auctions-api
- collection_type: open
  name: Diablo III Community Achievements Authorization API
  slug: open-blizzard-entertainment-authorization-api
- collection_type: open
  name: Diablo III Community Achievements Card Backs API
  slug: open-blizzard-entertainment-card-backs-api
- collection_type: open
  name: Diablo III Community Achievements Cards API
  slug: open-blizzard-entertainment-cards-api
- collection_type: open
  name: Diablo III Community Achievements Characters API
  slug: open-blizzard-entertainment-characters-api
- collection_type: open
  name: Diablo III Community Achievements Decks API
  slug: open-blizzard-entertainment-decks-api
- collection_type: open
  name: Diablo III Community Achievements Guilds API
  slug: open-blizzard-entertainment-guilds-api
- collection_type: open
  name: Diablo III Community Achievements Items API
  slug: open-blizzard-entertainment-items-api
- collection_type: open
  name: Diablo III Community Achievements Ladders API
  slug: open-blizzard-entertainment-ladders-api
- collection_type: open
  name: Diablo III Community Achievements Metadata API
  slug: open-blizzard-entertainment-metadata-api
- collection_type: open
  name: Diablo III Community Achievements Mounts API
  slug: open-blizzard-entertainment-mounts-api
- collection_type: open
  name: Diablo III Community Achievements Profiles API
  slug: open-blizzard-entertainment-profiles-api
- collection_type: open
  name: Diablo III Community Achievements Realms API
  slug: open-blizzard-entertainment-realms-api
- collection_type: open
  name: Diablo III Community Achievements Token API
  slug: open-blizzard-entertainment-token-api
- collection_type: open
  name: Diablo III Community Achievements UserInfo API
  slug: open-blizzard-entertainment-userinfo-api
- collection_type: open
  name: Hearthstone Game Data API
  slug: open-blizzard-hearthstone
- collection_type: open
  name: Battle.net OAuth API
  slug: open-blizzard-oauth
- collection_type: open
  name: StarCraft II Community API
  slug: open-blizzard-starcraft-ii
- collection_type: open
  name: World of Warcraft Game Data API
  slug: open-blizzard-world-of-warcraft
common:
- group: agent
  href: https://artifacts.apis.io/blizzard-entertainment/well-known/blizzard-entertainment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blizzard-entertainment-well-known.yml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/rules/blizzard-entertainment-rules.yml
  title: ''
  type: Spectral
  url: rules/blizzard-entertainment-rules.yml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/vocabulary/blizzard-entertainment-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blizzard-entertainment-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/blizzard-entertainment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/conventions/blizzard-entertainment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blizzard-entertainment-conventions.yml
- group: auth
  href: https://artifacts.apis.io/blizzard-entertainment/scopes/blizzard-entertainment-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/blizzard-entertainment-scopes.yml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/conformance/blizzard-entertainment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blizzard-entertainment-conformance.yml
- group: other
  href: https://artifacts.apis.io/blizzard-entertainment/hosts/blizzard-entertainment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blizzard-entertainment-hosts.yml
- group: agent
  href: https://artifacts.apis.io/blizzard-entertainment/agentic-access/blizzard-entertainment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blizzard-entertainment-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/blizzard-entertainment/security/blizzard-entertainment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blizzard-entertainment-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/blizzard-entertainment/authentication/blizzard-entertainment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blizzard-entertainment-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blizzard
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blizzard-entertainment
- group: company
  title: ''
  type: Website
  url: https://www.blizzard.com/
- group: start
  title: ''
  type: Portal
  url: https://develop.battle.net/
- group: docs
  title: ''
  type: Documentation
  url: https://develop.battle.net/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://develop.battle.net/documentation/guides/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://develop.battle.net/documentation/guides/using-oauth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blizzard.com/legal/8b946525-de01-481a-9f4f-89af2c4f5d29/blizzard-end-user-license-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blizzard.com/legal/fba4d00f-c7e4-4883-b8b9-1b4500a402ea/blizzard-entertainment-privacy-notice
- group: operate
  title: ''
  type: Forums
  url: https://us.forums.blizzard.com/en/blizzard/c/api-discussion/18
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/rules/blizzard-entertainment-rules.yml
  title: ''
  type: SpectralRules
  url: rules/blizzard-entertainment-rules.yml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/vocabulary/blizzard-entertainment-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/blizzard-entertainment-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/blizzard-entertainment/json-ld/blizzard-entertainment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blizzard-entertainment-context.jsonld
- group: operate
  href: https://artifacts.apis.io/blizzard-entertainment/rate-limits/blizzard-entertainment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blizzard-entertainment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blizzard-entertainment/finops/blizzard-entertainment-finops.yml
  title: ''
  type: FinOps
  url: finops/blizzard-entertainment-finops.yml
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  href: https://artifacts.apis.io/blizzard-entertainment/privacy/blizzard-entertainment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blizzard-entertainment-privacy-policy.yml
created: '2026-05-05'
description: Blizzard Entertainment is an American video game developer and publisher and a subsidiary of Activision Blizzard. Blizzard exposes a Battle.net Developer Portal that provides public OAuth 2.0 protected APIs returning game data and player profile data for its major franchises including World of Warcraft, Diablo III, StarCraft II, and Hearthstone.
features:
- description: Single platform exposes Game Data and Community APIs for World of Warcraft, Diablo III, StarCraft II, and Hearthstone
  name: Multi-Game Coverage
- description: Client credentials flow for public game data and authorization code flow for player-profile data
  name: OAuth 2.0 Authentication
- description: Independent regional endpoints for US, EU, KR, TW, and CN with locale-aware responses
  name: Regional API Hosts
- description: OpenID Connect compatible login that lets third-party apps authenticate Battle.net users
  name: Battle.net Account Login
- description: Game Data APIs are partitioned by namespace (static-, dynamic-, profile-) to separate patch-stable reference data from live state
  name: Static and Dynamic Namespaces
- description: Endpoint exposing live World of Warcraft auction house listings per connected realm
  name: Auction House Data
finops:
- has_sources: false
  method: generated
  name: Blizzard Entertainment Finops
  primary_unit: request
  service_category: API
  slug: blizzard-entertainment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blizzard-entertainment.png
integrations:
- description: Battle.net account linking is widely combined with Discord OAuth for community gating
  name: Discord
- description: Companion overlays and stream tools surface live ladder and profile data
  name: Twitch
- description: Community service that aggregates WoW profile and mythic-plus data via the Game Data API
  name: Raider.IO
jsonld:
- class_count: 38
  name: Blizzard Entertainment Context
  property_count: 9
  slug: blizzard-entertainment-context
layout: provider
modified: '2026-05-19'
name: Blizzard Entertainment
nav: Providers
network: true
overview: 'Blizzard Entertainment publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Achievements API, Acts API, Artisans API, and 15 more. Tagged areas include Games, Entertainment, Video Games, Game Data, and Battle.net.


  The Blizzard Entertainment catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blizzard Entertainment''s developer surface includes authentication, developer portal, documentation, getting-started guide, and 23 more developer resources.'
plans:
- name: Blizzard Entertainment Plans Pricing
  plan_count: 0
  slug: blizzard-entertainment-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Blizzard Entertainment Rate Limits
  slug: blizzard-entertainment-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Blizzard Entertainment API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: blizzard-entertainment-rules
scopes:
- name: Blizzard Entertainment Scopes
  scope_count: 4
  slug: blizzard-entertainment-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.63
  coverage:
    artifact_dirs: 28
    catalog_earned: 64.3
    catalog_earned_first_party: 8.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 29.5
    contract_quality: 60.9
    developer_ergonomics: 15.7
    discoverability: 71.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blizzard-entertainment/blizzard-entertainment-2026-06-20T173354.png
security:
- kind: authentication
  name: Blizzard Entertainment Authentication
  slug: blizzard-entertainment-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Blizzard Entertainment Domain Security
  slug: blizzard-entertainment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: blizzard-hearthstone-cards
  slug: blizzard-entertainment-hearthstone-cards
  url: https://artifacts.apis.io/blizzard-entertainment/skills/blizzard-entertainment-hearthstone-cards.md
- name: blizzard-wow-game-data
  slug: blizzard-entertainment-wow-game-data
  url: https://artifacts.apis.io/blizzard-entertainment/skills/blizzard-entertainment-wow-game-data.md
slug: blizzard-entertainment
tags:
- Games
- Entertainment
- Video Games
- Game Data
- Battle.net
use_cases:
- description: Build mobile and web companion apps that surface character, guild, ladder, and profile data
  name: Companion Apps
- description: Power character optimizer, mythic-plus rank tracker, and deck-tracker sites with first-party data
  name: Theorycrafting and Stats Sites
- description: Pull ladder and seasonal data for esports brackets, statistics, and broadcast overlays
  name: Esports Tooling
- description: Provide authoritative reference data to community add-on libraries and mod managers
  name: Add-on and Mod Ecosystems
- description: Let players authenticate with their Battle.net account in third-party communities and tournament platforms
  name: Account Linking
website: https://www.blizzard.com/
---
