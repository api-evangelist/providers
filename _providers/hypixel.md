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
    delegated_identity: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hypixel Agentic Access
  operation_count: 68
  slug: hypixel-agentic-access
  summary_line: 68 operations
api_count: 1
apis:
- baseURL: https://api.hypixel.net/v2
  baseurl_source: declared
  description: Hypixel Housing — active public houses, per-player public houses, and per-house information.
  name: Hypixel Housing API
  slug: hypixel-housing-api
- baseURL: https://api.hypixel.net/v2
  baseurl_source: declared
  description: Network-wide telemetry — boosters, counts, leaderboards, punishment statistics.
  name: Hypixel Other API
  slug: hypixel-other-api
- baseURL: https://api.hypixel.net/v2
  baseurl_source: declared
  description: Hypixel network player profiles, recent games, online status, friends, and guild lookups.
  name: Hypixel Player Data API
  slug: hypixel-player-data-api
- baseURL: https://api.hypixel.net/v2
  baseurl_source: declared
  conformant_ops: 5
  description: Static reference data — games, achievements, challenges, quests, guild achievements, vanity pets and companions.
  name: Hypixel Resources API
  slug: hypixel-resources-api
- baseURL: https://api.hypixel.net/v2
  baseurl_source: declared
  conformant_ops: 7
  description: Hypixel SkyBlock — auctions, bazaar, profiles, museum, garden, bingo, fire sales, and SkyBlock-specific reference data.
  name: Hypixel SkyBlock API
  slug: hypixel-skyblock-api
artifact_total: 64
collections:
- collection_type: open
  name: Hypixel Public Housing API
  slug: open-hypixel-housing-api
- collection_type: open
  name: Hypixel Public Housing Other API
  slug: open-hypixel-other-api
- collection_type: open
  name: Hypixel Public Housing Player Data API
  slug: open-hypixel-player-data-api
- collection_type: open
  name: Hypixel Public API
  slug: open-hypixel-public-api
- collection_type: open
  name: Hypixel Public Housing Resources API
  slug: open-hypixel-resources-api
- collection_type: open
  name: Hypixel Public Housing SkyBlock API
  slug: open-hypixel-skyblock-api
common:
- group: design
  href: https://artifacts.apis.io/hypixel/rules/hypixel-rules.yml
  title: ''
  type: Spectral
  url: rules/hypixel-rules.yml
- group: design
  href: https://artifacts.apis.io/hypixel/rules/hypixel-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hypixel-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hypixel/json-ld/hypixel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypixel-context.jsonld
- group: design
  href: https://artifacts.apis.io/hypixel/data-model/hypixel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hypixel-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hypixel.net/bounty
- group: design
  href: https://artifacts.apis.io/hypixel/errors/hypixel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hypixel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hypixel/conformance/hypixel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hypixel-conformance.yml
- group: other
  href: https://artifacts.apis.io/hypixel/overlays/hypixel-resources-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hypixel-resources-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-translate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypixel-translate-security.txt
- group: auth
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypixel-security.txt
- group: auth
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-resourcepacks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypixel-resourcepacks-security.txt
- group: auth
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypixel-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hypixel-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hypixel/well-known/hypixel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hypixel-well-known.yml
- group: other
  href: https://artifacts.apis.io/hypixel/hosts/hypixel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypixel-hosts.yml
- group: other
  href: https://artifacts.apis.io/hypixel/vendors/hypixel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypixel-vendors.yml
- group: build
  href: https://artifacts.apis.io/hypixel/packages/hypixel-packages.yml
  title: ''
  type: Packages
  url: packages/hypixel-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.hypixel.net
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hypixel.net
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hypixel.net/privacy
- group: start
  title: ''
  type: Login
  url: https://hypixel.net/login/
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/Redocly/redoc
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/HypixelDev/PublicAPI/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/HypixelDev/PublicAPI/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/HypixelDev/PublicAPI/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/hypixel/agentic-access/hypixel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hypixel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hypixel/security/hypixel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hypixel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hypixel/security/hypixel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypixel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hypixel/authentication/hypixel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypixel-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://hypixel.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hypixel.net/
- group: operate
  title: ''
  type: ApiHelpForum
  url: https://hypixel.net/forums/api-help.111/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hypixel.net/tos
- group: other
  title: ''
  type: Policies
  url: https://developer.hypixel.net/policies
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HypixelDev
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/HypixelDev/PublicAPI
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: commercial
  href: https://artifacts.apis.io/hypixel/plans/hypixel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypixel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypixel/rate-limits/hypixel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hypixel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hypixel/finops/hypixel-finops.yml
  title: ''
  type: FinOps
  url: finops/hypixel-finops.yml
- group: design
  href: https://artifacts.apis.io/hypixel/rules/hypixel-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hypixel-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hypixel/vocabulary/hypixel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hypixel-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hypixel/json-ld/hypixel-public-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hypixel-public-api-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/hypixel/terms/hypixel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hypixel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hypixel/eligibility/hypixel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hypixel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hypixel/ai-preferences/hypixel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hypixel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hypixel/data-license/hypixel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hypixel-data-license.yml
created: '2026-05-28'
description: Hypixel Public API — the official REST API of the Hypixel Minecraft server network, the largest Minecraft minigame server. The API exposes player profiles and stats, guilds, friends, recent games, online status, server-wide counts, network boosters, punishment statistics, leaderboards, housing, and the full SkyBlock economy (auctions, bazaar, profiles, museum, garden, bingo, fire sales). All endpoints are read-only HTTP GET requests returning JSON, authenticated with a per-application API key issued via the Hypixel Developer Dashboard.
examples:
- key_count: 7
  name: Hypixel Public Api Booster Example
  slug: hypixel-public-api-booster-example
- key_count: 6
  name: Hypixel Public Api Game Example
  slug: hypixel-public-api-game-example
- key_count: 6
  name: Hypixel Public Api Housing House Example
  slug: hypixel-public-api-housing-house-example
- key_count: 18
  name: Hypixel Public Api Sky Block Auction Example
  slug: hypixel-public-api-sky-block-auction-example
- key_count: 5
  name: Hypixel Public Api Sky Block Fire Sale Example
  slug: hypixel-public-api-sky-block-fire-sale-example
- key_count: 10
  name: Hypixel Public Api Sky Block Garden Example
  slug: hypixel-public-api-sky-block-garden-example
- key_count: 6
  name: Hypixel Public Api Sky Block Item Example
  slug: hypixel-public-api-sky-block-item-example
- key_count: 4
  name: Hypixel Public Api Sky Block Museum Example
  slug: hypixel-public-api-sky-block-museum-example
- key_count: 7
  name: Hypixel Public Api Sky Block Profile Example
  slug: hypixel-public-api-sky-block-profile-example
finops:
- has_sources: true
  method: generated
  name: Hypixel Finops
  primary_unit: ''
  service_category: Gaming Network API
  slug: hypixel-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hypixel.png
json_schemas:
- name: ActiveBooster
  property_count: 8
  slug: hypixel-active-booster
- name: Game
  property_count: 6
  slug: hypixel-game
- name: HousingHouse
  property_count: 6
  slug: hypixel-housing-house
- name: ActiveBooster
  property_count: 8
  slug: hypixel-public-api-active-booster
- name: Booster
  property_count: 7
  slug: hypixel-public-api-booster
- name: Game
  property_count: 6
  slug: hypixel-public-api-game
- name: HousingHouse
  property_count: 6
  slug: hypixel-public-api-housing-house
- name: QueuedBooster
  property_count: 8
  slug: hypixel-public-api-queued-booster
- name: SkyBlockAuction
  property_count: 18
  slug: hypixel-public-api-sky-block-auction
- name: SkyBlockFireSale
  property_count: 5
  slug: hypixel-public-api-sky-block-fire-sale
- name: SkyBlockGarden
  property_count: 10
  slug: hypixel-public-api-sky-block-garden
- name: SkyBlockItem
  property_count: 6
  slug: hypixel-public-api-sky-block-item
- name: SkyBlockMuseum
  property_count: 4
  slug: hypixel-public-api-sky-block-museum
- name: SkyBlockProfile
  property_count: 7
  slug: hypixel-public-api-sky-block-profile
- name: QueuedBooster
  property_count: 8
  slug: hypixel-queued-booster
- name: SkyBlockAuction
  property_count: 18
  slug: hypixel-sky-block-auction
- name: SkyBlockFireSale
  property_count: 5
  slug: hypixel-sky-block-fire-sale
- name: SkyBlockGarden
  property_count: 10
  slug: hypixel-sky-block-garden
- name: SkyBlockItem
  property_count: 6
  slug: hypixel-sky-block-item
- name: SkyBlockMuseum
  property_count: 4
  slug: hypixel-sky-block-museum
- name: SkyBlockProfile
  property_count: 7
  slug: hypixel-sky-block-profile
json_structures:
- name: Hypixel Public Api Active Booster Structure
  property_count: 0
  slug: hypixel-public-api-active-booster-structure
- name: Hypixel Public Api Booster Structure
  property_count: 7
  slug: hypixel-public-api-booster-structure
- name: Hypixel Public Api Game Structure
  property_count: 6
  slug: hypixel-public-api-game-structure
- name: Hypixel Public Api Housing House Structure
  property_count: 6
  slug: hypixel-public-api-housing-house-structure
- name: Hypixel Public Api Queued Booster Structure
  property_count: 0
  slug: hypixel-public-api-queued-booster-structure
- name: Hypixel Public Api Sky Block Auction Structure
  property_count: 18
  slug: hypixel-public-api-sky-block-auction-structure
- name: Hypixel Public Api Sky Block Fire Sale Structure
  property_count: 5
  slug: hypixel-public-api-sky-block-fire-sale-structure
- name: Hypixel Public Api Sky Block Garden Structure
  property_count: 10
  slug: hypixel-public-api-sky-block-garden-structure
- name: Hypixel Public Api Sky Block Item Structure
  property_count: 6
  slug: hypixel-public-api-sky-block-item-structure
- name: Hypixel Public Api Sky Block Museum Structure
  property_count: 4
  slug: hypixel-public-api-sky-block-museum-structure
- name: Hypixel Public Api Sky Block Profile Structure
  property_count: 7
  slug: hypixel-public-api-sky-block-profile-structure
jsonld:
- class_count: 9
  name: Hypixel Context
  property_count: 58
  slug: hypixel-context
- class_count: 11
  name: Hypixel Public Api Context
  property_count: 74
  slug: hypixel-public-api-context
layout: provider
modified: '2026-05-30'
name: Hypixel
nav: Providers
network: true
overview: 'Hypixel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Housing API, Other API, Player Data API, and 2 more. Tagged areas include Gaming, Minecraft, Player Stats, Leaderboards, and Sky Block.


  The Hypixel catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Hypixel''s developer surface includes support, API reference, authentication, and 44 more developer resources.'
plans:
- name: Hypixel Plans Pricing
  plan_count: 2
  slug: hypixel-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Hypixel Rate Limits
  slug: hypixel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hypixel — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: hypixel-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Hypixel API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 2
  slug: hypixel-rules
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Hypixel API Rules
  rule_count: 40
  severity_counts:
    error: 16
    hint: 0
    info: 6
    warn: 18
  slug: hypixel-spectral-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: base
      contribution: -3.0
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 55.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.56
  coverage:
    artifact_dirs: 37
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 75.0
    developer_ergonomics: 48.8
    discoverability: 76.8
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hypixel/hypixel-2026-07-25T221929.png
security:
- kind: authentication
  name: Hypixel Authentication
  slug: hypixel-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hypixel Domain Security
  slug: hypixel-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hypixel Vulnerability Disclosure
  slug: hypixel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hypixel
tags:
- Gaming
- Minecraft
- Player Stats
- Leaderboards
- Sky Block
- Public APIs
- Video Games
website: https://hypixel.net/
---
