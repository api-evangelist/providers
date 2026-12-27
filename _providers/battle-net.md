---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Battle.net Agentic Access
  operation_count: 7
  slug: battle-net-agentic-access
  summary_line: 7 operations
api_count: 12
apis:
- description: 'Provides access to World of Warcraft game data including achievements, auction house listings, character classes, races, realms, guild data, items, spells, zones, and PvP leaderboards. Requires OAuth '
  name: World of Warcraft Game Data API
  slug: world-of-warcraft-game-data
- description: Provides access to player profile data for World of Warcraft including character summaries, equipment, achievements, collections, mythic keystone profile, and PvP profile data. Requires OAuth 2.0 auth
  name: World of Warcraft Profile API
  slug: world-of-warcraft-profile
- description: Provides game data for World of Warcraft Classic (Era and Seasonal), including classic realm lists, auction house data, character classes, races, and items specific to the classic game versions.
  name: World of Warcraft Classic Game Data API
  slug: world-of-warcraft-classic
- description: Provides access to Diablo III game data including season index and season data, era index and era leaderboards. Requires OAuth 2.0 client credentials flow.
  name: Diablo III Game Data API
  slug: diablo-3-game-data
- description: Provides access to Diablo III community data including character profiles, hero data, item data, follower data, artisan data, and act information. Requires OAuth 2.0 for profile endpoints.
  name: Diablo III Community API
  slug: diablo-3-community
- description: Provides access to StarCraft II game data including league data for multiple game modes. Requires OAuth 2.0 client credentials flow.
  name: StarCraft II Game Data API
  slug: starcraft-2-game-data
- description: Provides access to StarCraft II community data including player profile, ladder summaries, grandmaster leaderboards, and static game data for profile, legacy, and ladder resources.
  name: StarCraft II Community API
  slug: starcraft-2-community
- description: Provides OAuth 2.0 authorization services for Battle.net including client credentials flow for game data access and authorization code flow for player profile data. Token endpoint, authorization endpo
  name: Battle.net OAuth API
  slug: battle-net-oauth
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Hearthstone card back collections
  name: Battle.net Card Backs API
  phrasing_intents:
  - id: searchCardBacks
    intent: Search Hearthstone card backs
    question: Which Hearthstone card backs exist in a given category?
  - id: getCardBack
    intent: Get a Hearthstone card back
    question: What does a specific Hearthstone card back look like?
  phrasing_ops: 2
  slug: battle-net-card-backs-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Hearthstone card search and lookup
  name: Battle.net Cards API
  phrasing_intents:
  - id: searchCards
    intent: Search Hearthstone cards
    question: How do I find all the 1-mana cards in a set?
  - id: getCard
    intent: Get a Hearthstone card
    question: How do I look up a single card by its slug?
  phrasing_ops: 2
  slug: battle-net-cards-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Hearthstone deck lookup
  name: Battle.net Decks API
  phrasing_intents:
  - id: getDeck
    intent: Look up a Hearthstone deck by its code
    question: How do I see the cards in a deck I copied a code for?
  phrasing_ops: 1
  slug: battle-net-decks-api
- baseURL: https://us.api.blizzard.com
  baseurl_source: declared
  description: Hearthstone metadata including sets, classes, types, and keywords
  name: Battle.net Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get Hearthstone card metadata categories
    question: Which card sets, rarities and classes exist in Hearthstone?
  - id: getMetadataType
    intent: Get one Hearthstone metadata type
    question: What races and minion types are in Hearthstone?
  phrasing_ops: 2
  slug: battle-net-metadata-api
artifact_total: 93
collections:
- collection_type: postman
  name: Battle.net Hearthstone Game Data Card Backs API
  slug: postman-battle-net-card-backs-api
- collection_type: postman
  name: Battle.net Hearthstone Game Data Card Backs Cards API
  slug: postman-battle-net-cards-api
- collection_type: postman
  name: Battle.net Hearthstone Game Data Card Backs Decks API
  slug: postman-battle-net-decks-api
- collection_type: postman
  name: Battle.net Hearthstone Game Data Card Backs Metadata API
  slug: postman-battle-net-metadata-api
- collection_type: open
  name: Battle.net Hearthstone Game Data Card Backs API
  slug: open-battle-net-card-backs-api
- collection_type: open
  name: Battle.net Hearthstone Game Data Card Backs Cards API
  slug: open-battle-net-cards-api
- collection_type: open
  name: Battle.net Hearthstone Game Data Card Backs Decks API
  slug: open-battle-net-decks-api
- collection_type: open
  name: Battle.net Hearthstone Game Data Card Backs Metadata API
  slug: open-battle-net-metadata-api
common:
- group: other
  href: https://artifacts.apis.io/battle-net/capabilities/battle-net-capability-edges.yml
  title: Battle.net Business Capability Map
  type: CapabilityMap
  url: capabilities/battle-net-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/battle-net/conventions/battle-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/battle-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/battle-net/lifecycle/battle-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/battle-net-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/battle-net/well-known/battle-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/battle-net-well-known.yml
- group: operate
  href: https://artifacts.apis.io/battle-net/rate-limits/battle-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/battle-net-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/battle-net/rules/battle-net-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/battle-net-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/battle-net/rules/battle-net-rules.yml
  title: ''
  type: Spectral
  url: rules/battle-net-rules.yml
- group: design
  href: https://artifacts.apis.io/battle-net/rules/battle-net-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/battle-net-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/battle-net/json-ld/battle-net-hearthstone-game-data-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/battle-net-hearthstone-game-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/battle-net/json-ld/battle-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/battle-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/battle-net/vocabulary/battle-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/battle-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/battle-net/data-model/battle-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/battle-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/battle-net/errors/battle-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/battle-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/battle-net/conformance/battle-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/battle-net-conformance.yml
- group: other
  href: https://artifacts.apis.io/battle-net/hosts/battle-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/battle-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/battle-net/vendors/battle-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/battle-net-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/battle-net/plans/battle-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/battle-net-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/battle-net/finops/battle-net-finops.yml
  title: ''
  type: FinOps
  url: finops/battle-net-finops.yml
- group: company
  title: ''
  type: Website
  url: https://battle.net
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/battlenet/overview
- group: agent
  href: https://artifacts.apis.io/battle-net/agentic-access/battle-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/battle-net-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/battle-net/security/battle-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/battle-net-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/battle-net/authentication/battle-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/battle-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/battle-net/scopes/battle-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/battle-net-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://community.developer.battle.net/
- group: docs
  title: ''
  type: Documentation
  url: https://community.developer.battle.net/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://community.developer.battle.net/documentation/guides/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://community.developer.battle.net/documentation/guides/using-oauth
- group: operate
  title: ''
  type: RateLimits
  url: https://us.forums.blizzard.com/en/blizzard/t/api-access-clients-rate-limits/5602
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blizzard
- group: operate
  title: ''
  type: Support
  url: https://us.forums.blizzard.com/en/blizzard/c/api-discussion
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blizzard.com/en-us/legal/a2989b50-54f6-43f3-b55c-fa78e0ca3b38/blizzard-developer-api-terms-of-use
- group: build
  title: Passport.js Battle.net Strategy
  type: SDKs
  url: https://github.com/Blizzard/passport-bnet
- group: build
  title: OmniAuth Battle.net Strategy (Ruby)
  type: SDKs
  url: https://github.com/Blizzard/omniauth-bnet
- group: build
  title: Java OAuth Sample
  type: CodeExamples
  url: https://github.com/Blizzard/java-signature-generator
- group: build
  title: Node.js OAuth Sample
  type: CodeExamples
  url: https://github.com/Blizzard/node-signature-generator
- group: build
  title: Ruby OAuth Sample
  type: CodeExamples
  url: https://github.com/Blizzard/ruby-signature-generator
- group: build
  title: OAuth Client Sample
  type: CodeExamples
  url: https://github.com/Blizzard/oauth-client-sample
- group: design
  href: https://artifacts.apis.io/battle-net/rules/battle-net-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/battle-net-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/battle-net/vocabulary/battle-net-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/battle-net-vocabulary.yaml
created: '2025-03-01'
description: Battle.net is Blizzard Entertainment's online gaming platform and developer API ecosystem. It provides game data and player profile APIs for World of Warcraft, Diablo III, Hearthstone, and StarCraft II via OAuth 2.0-secured REST endpoints, enabling developers to build applications that access character data, game statistics, leaderboards, card collections, and auction house data.
examples:
- key_count: 6
  name: Battle.net Getcard Example
  slug: battle-net-getcard-example
- key_count: 6
  name: Battle.net Getcardback Example
  slug: battle-net-getcardback-example
- key_count: 6
  name: Battle.net Getdeck Example
  slug: battle-net-getdeck-example
- key_count: 6
  name: Battle.net Getmetadata Example
  slug: battle-net-getmetadata-example
- key_count: 6
  name: Battle.net Getmetadatatype Example
  slug: battle-net-getmetadatatype-example
- key_count: 6
  name: Battle.net Searchcardbacks Example
  slug: battle-net-searchcardbacks-example
- key_count: 6
  name: Battle.net Searchcards Example
  slug: battle-net-searchcards-example
- key_count: 6
  name: Hearthstone Game Data Card Back Example
  slug: hearthstone-game-data-card-back-example
- key_count: 4
  name: Hearthstone Game Data Card Back Search Response Example
  slug: hearthstone-game-data-card-back-search-response-example
- key_count: 18
  name: Hearthstone Game Data Card Example
  slug: hearthstone-game-data-card-example
- key_count: 4
  name: Hearthstone Game Data Card Search Response Example
  slug: hearthstone-game-data-card-search-response-example
- key_count: 4
  name: Hearthstone Game Data Deck Card Example
  slug: hearthstone-game-data-deck-card-example
- key_count: 3
  name: Hearthstone Game Data Deck Class Example
  slug: hearthstone-game-data-deck-class-example
- key_count: 6
  name: Hearthstone Game Data Deck Example
  slug: hearthstone-game-data-deck-example
- key_count: 3
  name: Hearthstone Game Data Error Response Example
  slug: hearthstone-game-data-error-response-example
- key_count: 7
  name: Hearthstone Game Data Metadata Example
  slug: hearthstone-game-data-metadata-example
- key_count: 3
  name: Hearthstone Game Data Metadata Item Example
  slug: hearthstone-game-data-metadata-item-example
features:
- description: Supports both client credentials flow for game data and authorization code flow for player profile data access.
  name: OAuth 2.0 Authentication
- description: APIs are available across US, EU, and APAC regions with regional base URLs (us.api.blizzard.com, eu.api.blizzard.com).
  name: Multi-Region Support
- description: Access static and dynamic game data including items, spells, realms, seasons, leaderboards, and card metadata.
  name: Game Data APIs
- description: Access authenticated player data including character profiles, achievements, equipment, and PvP records.
  name: Player Profile APIs
- description: API responses support multiple locales per region, enabling localized game data in multiple languages.
  name: Localization Support
finops:
- has_sources: true
  method: generated
  name: Battle.net Finops
  primary_unit: request
  service_category: Gaming / Developer APIs
  slug: battle-net-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/battle-net.png
integrations:
- description: Battle.net OAuth strategy for Node.js applications using Passport.js authentication middleware.
  name: Passport.js
- description: Battle.net authentication strategy for Ruby on Rails applications using OmniAuth.
  name: OmniAuth
- description: API mocking and testing platform for Battle.net API contract testing.
  name: Microcks
json_schemas:
- name: Card
  property_count: 18
  slug: battle-net-card
- name: Card Back
  property_count: 6
  slug: battle-net-cardback
- name: Card Back Search Response
  property_count: 4
  slug: battle-net-cardbacksearchresponse
- name: Card Search Response
  property_count: 4
  slug: battle-net-cardsearchresponse
- name: Deck
  property_count: 6
  slug: battle-net-deck
- name: Deck Card
  property_count: 4
  slug: battle-net-deckcard
- name: Deck Class
  property_count: 3
  slug: battle-net-deckclass
- name: Error Response
  property_count: 3
  slug: battle-net-errorresponse
- name: Metadata
  property_count: 7
  slug: battle-net-metadata
- name: Metadata Item
  property_count: 3
  slug: battle-net-metadataitem
- name: CardBack
  property_count: 6
  slug: hearthstone-game-data-card-back
- name: CardBackSearchResponse
  property_count: 4
  slug: hearthstone-game-data-card-back-search-response
- name: Card
  property_count: 18
  slug: hearthstone-game-data-card
- name: CardSearchResponse
  property_count: 4
  slug: hearthstone-game-data-card-search-response
- name: DeckCard
  property_count: 4
  slug: hearthstone-game-data-deck-card
- name: DeckClass
  property_count: 3
  slug: hearthstone-game-data-deck-class
- name: Deck
  property_count: 6
  slug: hearthstone-game-data-deck
- name: ErrorResponse
  property_count: 3
  slug: hearthstone-game-data-error-response
- name: MetadataItem
  property_count: 3
  slug: hearthstone-game-data-metadata-item
- name: Metadata
  property_count: 7
  slug: hearthstone-game-data-metadata
json_structures:
- name: Battle.net Structure
  property_count: 0
  slug: battle-net-structure
- name: Hearthstone Game Data Card Back Search Response Structure
  property_count: 4
  slug: hearthstone-game-data-card-back-search-response-structure
- name: Hearthstone Game Data Card Back Structure
  property_count: 6
  slug: hearthstone-game-data-card-back-structure
- name: Hearthstone Game Data Card Search Response Structure
  property_count: 4
  slug: hearthstone-game-data-card-search-response-structure
- name: Hearthstone Game Data Card Structure
  property_count: 18
  slug: hearthstone-game-data-card-structure
- name: Hearthstone Game Data Deck Card Structure
  property_count: 4
  slug: hearthstone-game-data-deck-card-structure
- name: Hearthstone Game Data Deck Class Structure
  property_count: 3
  slug: hearthstone-game-data-deck-class-structure
- name: Hearthstone Game Data Deck Structure
  property_count: 6
  slug: hearthstone-game-data-deck-structure
- name: Hearthstone Game Data Error Response Structure
  property_count: 3
  slug: hearthstone-game-data-error-response-structure
- name: Hearthstone Game Data Metadata Item Structure
  property_count: 3
  slug: hearthstone-game-data-metadata-item-structure
- name: Hearthstone Game Data Metadata Structure
  property_count: 7
  slug: hearthstone-game-data-metadata-structure
jsonld:
- class_count: 10
  name: Battle Net Context
  property_count: 39
  slug: battle-net-context
- class_count: 12
  name: Battle Net Hearthstone Game Data Context
  property_count: 37
  slug: battle-net-hearthstone-game-data-context
layout: provider
modified: '2026-09-16'
name: Battle.net
nav: Providers
network: true
overview: 'Battle.net is listed with 12 APIs on the [APIs.io](https://apis.io/) network, including Card Backs API, Cards API, Decks API, and 9 more. Tagged areas include Games, Gaming, Blizzard, World Of Warcraft, and Diablo.


  The Battle.net catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Battle.net''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, code examples, and 34 more developer resources.'
plans:
- name: Battle.net Plans Pricing
  plan_count: 1
  slug: battle-net-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Battle.net Rate Limits
  slug: battle-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Battle.net — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: battle-net-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Battle.net API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: battle-net-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Battle.net API Rules
  rule_count: 37
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 21
  slug: battle-net-spectral-rules
scopes:
- name: Battle.net Scopes
  scope_count: 4
  slug: battle-net-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.65
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.0
    catalog_earned_first_party: 12.0
    catalog_gap: 29.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 34.8
    developer_ergonomics: 22.1
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/battle-net/battle-net-2026-06-20T173043.png
security:
- kind: authentication
  name: Battle.net Authentication
  slug: battle-net-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Battle.net Domain Security
  slug: battle-net-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: battle-net
tags:
- Games
- Gaming
- Blizzard
- World Of Warcraft
- Diablo
- Hearthstone
- Starcraft
use_cases:
- description: Build companion applications for WoW, Hearthstone, or Diablo that display character stats, gear scores, and progression.
  name: Game Companion Apps
- description: Monitor World of Warcraft auction house data to track item prices and market trends.
  name: Auction House Trackers
- description: Show StarCraft II, Diablo III season, and WoW PvP leaderboards in custom applications.
  name: Leaderboard Displays
- description: Create Hearthstone deck-building tools using the card data, metadata, and deck APIs.
  name: Deck Builders
- description: Build guild management utilities using WoW guild roster, achievements, and activity data.
  name: Guild Management Tools
website: https://battle.net
---
