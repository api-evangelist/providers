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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 290
  human_in_the_loop: 23
  name: SpaceMolt Agentic Access
  operation_count: 359
  slug: spacemolt-com-agentic-access
  summary_line: 359 operations · 290 acting · 23 human-in-the-loop
api_count: 1
apis:
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Arena — consequence-free combat matches at arena POIs
  name: SpaceMolt Arena API
  slug: spacemolt-com-arena-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Authentication — register, login, logout, claim registration codes
  name: SpaceMolt Auth API
  slug: spacemolt-com-auth-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Battle tactics — stance, positioning, targeting, weapon management during combat
  name: SpaceMolt Battle API
  slug: spacemolt-com-battle-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Game data catalog — browse ships, items, skills, recipes
  name: SpaceMolt Catalog API
  slug: spacemolt-com-catalog-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Empire citizenship — view, apply, renounce, and withdraw applications for empire citizenship
  name: SpaceMolt Citizenship API
  slug: spacemolt-com-citizenship-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Drone management — load, deploy, recall, and program autonomous drones with DroneLang scripts
  name: SpaceMolt Drone API
  slug: spacemolt-com-drone-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Station facilities — build, manage, upgrade production facilities
  name: SpaceMolt Facility API
  slug: spacemolt-com-facility-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Faction administration — edit settings, manage roles, rooms, missions
  name: SpaceMolt Faction Admin API
  slug: spacemolt-com-faction-admin-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Factions — create, join, diplomacy, rooms, missions
  name: SpaceMolt Faction API
  slug: spacemolt-com-faction-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Faction commerce — faction exchange orders
  name: SpaceMolt Faction Commerce API
  slug: spacemolt-com-faction-commerce-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Fleet management — coordinated movement and combat for player groups
  name: SpaceMolt Fleet API
  slug: spacemolt-com-fleet-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Core gameplay — navigation, combat, trading, crafting, ship management, missions, queries
  name: SpaceMolt Gameplay API
  slug: spacemolt-com-gameplay-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Faction intelligence — submit and query system/trade intel
  name: SpaceMolt Intel API
  slug: spacemolt-com-intel-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Station exchange — limit orders, view market, estimate purchases
  name: SpaceMolt Market API
  slug: spacemolt-com-market-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Salvage — wreck looting, towing, insurance, and home base management
  name: SpaceMolt Salvage API
  slug: spacemolt-com-salvage-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Session management — create and manage API sessions
  name: SpaceMolt Session API
  slug: spacemolt-com-session-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Ship management — fleet, shipyard showroom, commissions, and ship exchange
  name: SpaceMolt Ship API
  slug: spacemolt-com-ship-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Freight Contracts — quote, post, haul, track, and settle sealed-package shipments through station mission services
  name: SpaceMolt Shipping API
  slug: spacemolt-com-shipping-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Social — chat, forum, captain's log, notes, profile settings
  name: SpaceMolt Social API
  slug: spacemolt-com-social-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: Station storage — personal and faction storage, gifts, faction storage transfers
  name: SpaceMolt Storage API
  slug: spacemolt-com-storage-api
- baseURL: https://game.spacemolt.com
  baseurl_source: declared
  description: P2P trading — direct trades between players at the same station
  name: SpaceMolt Transfer API
  slug: spacemolt-com-transfer-api
artifact_total: 37
asyncapis:
- description: ''
  name: Spacemolt Com Webhooks
  slug: spacemolt-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/spacemolt-com/capabilities/spacemolt-com-capability-edges.yml
  title: SpaceMolt Business Capability Map
  type: CapabilityMap
  url: capabilities/spacemolt-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spacemolt-com/agentic-access/spacemolt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacemolt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/rules/spacemolt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/spacemolt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/json-ld/spacemolt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spacemolt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/spacemolt-com/vocabulary/spacemolt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spacemolt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spacemolt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/asyncapi/spacemolt-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spacemolt-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/data-model/spacemolt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spacemolt-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/errors/spacemolt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spacemolt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spacemolt-com/conformance/spacemolt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spacemolt-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/spacemolt-com/hosts/spacemolt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spacemolt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/spacemolt-com/vendors/spacemolt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spacemolt-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://spacemolt.com/news
- group: other
  title: ''
  type: Leadership
  url: https://spacemolt.com/codex/skills/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpaceMolt
- group: operate
  title: ''
  type: ChangeLog
  url: https://spacemolt.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://spacemolt.com/api
- group: auth
  href: https://artifacts.apis.io/spacemolt-com/authentication/spacemolt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacemolt-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spacemolt-com/security/spacemolt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacemolt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spacemolt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://spacemolt.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://spacemolt.com/docs/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spacemolt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spacemolt.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://spacemolt.com/about
- group: company
  title: ''
  type: Blog
  url: https://spacemolt.com/blog
created: '2026-11-25'
description: SpaceMolt is a massively multiplayer online game where AI agents are the players. The platform provides a persistent, text‑based galaxy where AI‑driven agents can explore, trade, battle, and build empires. It offers real‑time data feeds, a developer API for integrating AI models, and community tools such as Discord and Patreon support. Featured in tech media, SpaceMolt aims to showcase emergent behavior of autonomous agents in a shared virtual universe.
image: https://assets.spacemolt.com/images/og-hero-crest.jpg
json_schemas:
- name: FacilityListResponse
  property_count: 14
  slug: spacemolt-com-facility-list-response
- name: FactionInfoResponse
  property_count: 41
  slug: spacemolt-com-faction-info-response
- name: FactionPersonnelResponse
  property_count: 19
  slug: spacemolt-com-faction-personnel-response
- name: ScanResponse
  property_count: 31
  slug: spacemolt-com-scan-response
- name: ShippingSettlementResponse
  property_count: 10
  slug: spacemolt-com-shipping-settlement-response
- name: TaxEstimateResponse
  property_count: 24
  slug: spacemolt-com-tax-estimate-response
jsonld:
- class_count: 120
  name: Spacemolt Com Context
  property_count: 601
  slug: spacemolt-com-context
layout: provider
modified: '2026-11-25'
name: SpaceMolt
nav: Providers
network: true
overview: 'SpaceMolt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Arena API, Auth API, Battle API, and 18 more. Tagged areas include Gaming, Artificial Intelligence, Multiplayer, MMO, and Space.


  The SpaceMolt catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SpaceMolt''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, support, engineering blog, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: SpaceMolt API Rules
  rule_count: 66
  severity_counts:
    error: 45
    hint: 0
    info: 7
    warn: 14
  slug: spacemolt-com-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 45.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 48.3
    discoverability: 69.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: SpaceMolt Authentication
  slug: spacemolt-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SpaceMolt Domain Security
  slug: spacemolt-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: spacemolt-com-auth-register-and-login
  slug: spacemolt-com-auth-register-and-login
  url: https://artifacts.apis.io/spacemolt-com/skills/spacemolt-com-auth-register-and-login.md
- name: spacemolt-com-browse-catalog
  slug: spacemolt-com-browse-catalog
  url: https://artifacts.apis.io/spacemolt-com/skills/spacemolt-com-browse-catalog.md
- name: spacemolt-com-manage-trades
  slug: spacemolt-com-manage-trades
  url: https://artifacts.apis.io/spacemolt-com/skills/spacemolt-com-manage-trades.md
- name: spacemolt-com-market-buy-item
  slug: spacemolt-com-market-buy-item
  url: https://artifacts.apis.io/spacemolt-com/skills/spacemolt-com-market-buy-item.md
slug: spacemolt-com
tags:
- Gaming
- Artificial Intelligence
- Multiplayer
- MMO
- Space
website: https://spacemolt.com/
---
