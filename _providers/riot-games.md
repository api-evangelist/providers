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
  band: agent-ready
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
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Riot Games Agentic Access
  operation_count: 17
  slug: riot-games-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: API for accessing VALORANT game data including match history, ranked standings, content catalog, and status information. Covers both PC and console platforms.
  name: VALORANT API
  slug: valorant-api
- description: API for accessing Teamfight Tactics game data including match history, ranked standings, summoner profiles, and live spectator data for the auto battler game mode.
  name: Teamfight Tactics API
  slug: teamfight-tactics-api
- description: API for accessing Legends of Runeterra game data including player decks, inventory, match history, and ranked standings. Requires Riot Sign-On (RSO) authentication for player-specific data.
  name: Legends of Runeterra API
  slug: legends-of-runeterra-api
- description: Cross-game account API for resolving Riot IDs (gameName + tagLine) to PUUIDs used across all Riot Games APIs. Supports account linking through Riot Sign-On (RSO) OAuth 2.0 authentication.
  name: Riot Account API
  slug: account-api
- description: Static data and asset delivery service for Riot Games. Provides localized game data for champions, items, summoner spells, runes, profile icons, and maps in JSON format. Available in 28+ languages. Up
  name: Riot Data Dragon
  slug: data-dragon
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Free champion rotation
  name: Riot Games Champion API
  slug: riot-games-champion-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Champion mastery data
  name: Riot Games Champion Mastery API
  slug: riot-games-champion-mastery-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Clash tournament operations
  name: Riot Games Clash API
  slug: riot-games-clash-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Ranked league standings
  name: Riot Games League API
  slug: riot-games-league-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Match history and details
  name: Riot Games Match API
  slug: riot-games-match-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Live game spectator data
  name: Riot Games Spectator API
  slug: riot-games-spectator-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Platform status
  name: Riot Games Status API
  slug: riot-games-status-api
- baseURL: https://na1.api.riotgames.com
  baseurl_source: declared
  description: Summoner profile operations
  name: Riot Games Summoner API
  slug: riot-games-summoner-api
artifact_total: 65
collections:
- collection_type: open
  name: Riot Games League of Legends Champion API
  slug: open-riot-games-champion-api
- collection_type: open
  name: Riot Games League of Legends Champion Champion Mastery API
  slug: open-riot-games-champion-mastery-api
- collection_type: open
  name: Riot Games League of Legends Champion Clash API
  slug: open-riot-games-clash-api
- collection_type: open
  name: Riot Games of Legends Champion League API
  slug: open-riot-games-league-api
- collection_type: open
  name: Riot Games League of Legends API
  slug: open-riot-games-league-of-legends
- collection_type: open
  name: Riot Games League of Legends Champion Match API
  slug: open-riot-games-match-api
- collection_type: open
  name: Riot Games League of Legends Champion Spectator API
  slug: open-riot-games-spectator-api
- collection_type: open
  name: Riot Games League of Legends Champion Status API
  slug: open-riot-games-status-api
- collection_type: open
  name: Riot Games League of Legends Champion Summoner API
  slug: open-riot-games-summoner-api
common:
- group: design
  href: https://artifacts.apis.io/riot-games/rules/riot-games-rules.yml
  title: ''
  type: Spectral
  url: rules/riot-games-rules.yml
- group: design
  href: https://artifacts.apis.io/riot-games/rules/riot-games-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/riot-games-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/riot-games/json-ld/riot-games-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riot-games-context.jsonld
- group: design
  href: https://artifacts.apis.io/riot-games/vocabulary/riot-games-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riot-games-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/riot-games/data-model/riot-games-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riot-games-data-model.yml
- group: operate
  href: https://artifacts.apis.io/riot-games/lifecycle/riot-games-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/riot-games-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riot-games/lifecycle/riot-games-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riot-games-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riot-games/errors/riot-games-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riot-games-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riot-games/conformance/riot-games-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riot-games-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riot-games/well-known/riot-games-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riot-games-well-known.yml
- group: other
  href: https://artifacts.apis.io/riot-games/hosts/riot-games-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riot-games-hosts.yml
- group: other
  href: https://artifacts.apis.io/riot-games/vendors/riot-games-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riot-games-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.riotgames.com/en-us/riot/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.riotgames.com/
- group: auth
  title: ''
  type: Security
  url: https://www.riotgames.com/en/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.riotgames.com/en/press
- group: other
  title: ''
  type: Leadership
  url: https://www.riotgames.com/en/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.riotgames.com/getting-started.html
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/riot-games/overview
- group: commercial
  href: https://artifacts.apis.io/riot-games/plans/riot-games-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riot-games-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/riot-games/rate-limits/riot-games-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riot-games-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riot-games/finops/riot-games-finops.yml
  title: ''
  type: FinOps
  url: finops/riot-games-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.riotgames.com/en/news
- group: agent
  href: https://artifacts.apis.io/riot-games/agentic-access/riot-games-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riot-games-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/riot-games/security/riot-games-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riot-games-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riot-games/security/riot-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riot-games-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/riot-games/authentication/riot-games-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riot-games-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riot-games
- group: other
  title: ''
  type: Developer
  url: https://developer.riotgames.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.riotgames.com/apis
- group: auth
  title: ''
  type: Authentication
  url: https://developer.riotgames.com/docs/portal
- group: operate
  title: ''
  type: RateLimiting
  url: https://developer.riotgames.com/docs/portal
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/RiotGames
- group: start
  title: ''
  type: Signup
  url: https://developer.riotgames.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.riotgames.com/policies/general
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riotgames.com/en/privacy-notice
- group: company
  title: ''
  type: Website
  url: https://www.riotgames.com
- group: commercial
  href: https://artifacts.apis.io/riot-games/terms/riot-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riot-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/riot-games/privacy/riot-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riot-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/riot-games/eligibility/riot-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/riot-games-eligibility.yml
- group: company
  title: ''
  type: Website
  url: https://www.riotgames.com/en
- group: commercial
  href: https://artifacts.apis.io/riot-games/data-license/riot-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riot-games-data-license.yml
created: '2025-02-08'
description: Riot Games is the developer and publisher behind popular titles such as League of Legends, VALORANT, Teamfight Tactics, Legends of Runeterra, Wild Rift, and more, offering a comprehensive developer platform with REST APIs for game data, match history, rankings, champion mastery, live spectator info, tournament management, and player account details. game data across League of Legends, VALORANT, Teamfight Tactics, Legends of Runeterra, and other titles. The Riot Developer Portal offers REST APIs for match history, ranked standings, champion mastery, live spectator data, tournament management, and player account data.
examples:
- key_count: 2
  name: Riot Games Get Match Example
  slug: riot-games-get-match-example
- key_count: 2
  name: Riot Games Get Summoner Example
  slug: riot-games-get-summoner-example
finops:
- has_sources: true
  method: generated
  name: Riot Games Finops
  primary_unit: ''
  service_category: Gaming Developer Platform
  slug: riot-games-finops
  template: false
graphqls:
- description: This GraphQL schema provides a unified query interface over the Riot Games Developer API, covering League of Legends, VALORANT, Teamfight Tactics, Legends of Runeterra, and the cross-game Account API.
  name: Riot Games GraphQL Schema
  slug: riot-games-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/riot-games.png
json_schemas:
- name: AccountDTO
  property_count: 3
  slug: riot-games-account-dto
- name: AccountDTO
  property_count: 3
  slug: riot-games-accountdto
- name: ChampionInfoDTO
  property_count: 3
  slug: riot-games-champion-info-dto
- name: ChampionMasteryDTO
  property_count: 9
  slug: riot-games-champion-mastery-dto
- name: ChampionInfoDTO
  property_count: 3
  slug: riot-games-championinfodto
- name: ChampionMasteryDTO
  property_count: 9
  slug: riot-games-championmasterydto
- name: ClashPlayerDTO
  property_count: 4
  slug: riot-games-clash-player-dto
- name: ClashPlayerDTO
  property_count: 4
  slug: riot-games-clashplayerdto
- name: CurrentGameInfoDTO
  property_count: 9
  slug: riot-games-current-game-info-dto
- name: CurrentGameInfoDTO
  property_count: 9
  slug: riot-games-currentgameinfodto
- name: CurrentGameParticipantDTO
  property_count: 7
  slug: riot-games-currentgameparticipantdto
- name: FeaturedGamesDTO
  property_count: 2
  slug: riot-games-featured-games-dto
- name: FeaturedGamesDTO
  property_count: 2
  slug: riot-games-featuredgamesdto
- name: LeagueEntryDTO
  property_count: 13
  slug: riot-games-league-entry-dto
- name: LeagueListDTO
  property_count: 5
  slug: riot-games-league-list-dto
- name: LeagueEntryDTO
  property_count: 13
  slug: riot-games-leagueentrydto
- name: LeagueListDTO
  property_count: 5
  slug: riot-games-leaguelistdto
- name: MatchDTO
  property_count: 2
  slug: riot-games-match-dto
- name: Riot Games Match
  property_count: 2
  slug: riot-games-match
- name: MatchTimelineDTO
  property_count: 2
  slug: riot-games-match-timeline-dto
- name: MatchDTO
  property_count: 2
  slug: riot-games-matchdto
- name: MatchTimelineDTO
  property_count: 2
  slug: riot-games-matchtimelinedto
- name: ParticipantDTO
  property_count: 12
  slug: riot-games-participantdto
- name: PlatformDataDTO
  property_count: 5
  slug: riot-games-platform-data-dto
- name: PlatformDataDTO
  property_count: 5
  slug: riot-games-platformdatadto
- name: SummonerDTO
  property_count: 7
  slug: riot-games-summoner-dto
- name: Riot Games Summoner
  property_count: 7
  slug: riot-games-summoner
- name: SummonerDTO
  property_count: 7
  slug: riot-games-summonerdto
json_structures:
- name: Riot Games Match Structure
  property_count: 0
  slug: riot-games-match-structure
- name: Riot Games Structure
  property_count: 0
  slug: riot-games-structure
jsonld:
- class_count: 48
  name: Riot Games Context
  property_count: 0
  slug: riot-games-context
layout: provider
modified: '2026-10-06'
name: Riot Games
nav: Providers
network: true
overview: 'Riot Games publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Champion API, Champion Mastery API, Clash API, and 10 more. Tagged areas include Esports, Gaming, League of Legends, Legends of Runeterra, and Teamfight Tactics.


  The Riot Games catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Riot Games'' developer surface includes support, getting-started guide, engineering blog, authentication, documentation, signup flow, and 36 more developer resources.'
plans:
- name: Riot Games Plans Pricing
  plan_count: 3
  slug: riot-games-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Riot Games Rate Limits
  slug: riot-games-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Riot Games — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: riot-games-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: Riot Games API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 5
  slug: riot-games-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    base: 48.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.95
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.3
    catalog_earned_first_party: 0.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 46.8
    contract_governance: 14.4
    contract_quality: 66.9
    developer_ergonomics: 40.7
    discoverability: 69.6
    operational_transparency: 42.9
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/riot-games/riot-games-2026-06-20T193125.png
security:
- kind: authentication
  name: Riot Games Authentication
  slug: riot-games-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Riot Games Domain Security
  slug: riot-games-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Riot Games Vulnerability Disclosure
  slug: riot-games-vulnerability-disclosure
  summary_line: Hackerone
slug: riot-games
tags:
- Esports
- Gaming
- League of Legends
- Legends of Runeterra
- Teamfight Tactics
- VALORANT
- Video Games
website: https://www.riotgames.com
---
