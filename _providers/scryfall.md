---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scryfall Agentic Access
  operation_count: 46
  slug: scryfall-agentic-access
  summary_line: 46 operations
api_count: 1
apis:
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 1
  description: Large daily exports of the entire Scryfall card database.
  name: Scryfall Bulk Data API
  slug: scryfall-bulk-data-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 0
  description: Look up, search, and fetch Magic card objects in many ways.
  name: Scryfall Cards API
  slug: scryfall-cards-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 17
  description: Convenience lists of Magic data points (card names, types, supertypes, etc.).
  name: Scryfall Catalogs API
  slug: scryfall-catalogs-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 2
  description: Records of card-object migrations and merges.
  name: Scryfall Migrations API
  slug: scryfall-migrations-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  description: Oracle rulings, WotC release notes, and Scryfall notes for a card.
  name: Scryfall Rulings API
  slug: scryfall-rulings-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 3
  description: 'List and retrieve Magic: The Gathering set metadata.'
  name: Scryfall Sets API
  slug: scryfall-sets-api
- baseURL: https://api.scryfall.com
  baseurl_source: declared
  conformant_ops: 0
  description: All card symbols and their semantics.
  name: Scryfall Symbology API
  slug: scryfall-symbology-api
artifact_total: 83
collections:
- collection_type: open
  name: Scryfall Bulk Data API
  slug: open-scryfall-bulk-data-api
- collection_type: open
  name: Scryfall Cards API
  slug: open-scryfall-cards-api
- collection_type: open
  name: Scryfall Catalogs API
  slug: open-scryfall-catalogs-api
- collection_type: open
  name: Scryfall Migrations API
  slug: open-scryfall-migrations-api
- collection_type: open
  name: Scryfall Rulings API
  slug: open-scryfall-rulings-api
- collection_type: open
  name: Scryfall Sets API
  slug: open-scryfall-sets-api
- collection_type: open
  name: Scryfall Symbology API
  slug: open-scryfall-symbology-api
common:
- group: agent
  href: https://artifacts.apis.io/scryfall/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/scryfall/agentic-access/scryfall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scryfall-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scryfall/rules/scryfall-rules.yml
  title: ''
  type: Spectral
  url: rules/scryfall-rules.yml
- group: design
  href: https://artifacts.apis.io/scryfall/rules/scryfall-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/scryfall-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/scryfall/data-model/scryfall-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scryfall-data-model.yml
- group: design
  href: https://artifacts.apis.io/scryfall/errors/scryfall-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scryfall-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scryfall/conformance/scryfall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scryfall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/scryfall/well-known/scryfall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scryfall-security.txt
- group: auth
  href: https://artifacts.apis.io/scryfall/well-known/scryfall-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scryfall-api-security.txt
- group: agent
  href: https://artifacts.apis.io/scryfall/well-known/scryfall-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scryfall-well-known.yml
- group: other
  href: https://artifacts.apis.io/scryfall/hosts/scryfall-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scryfall-hosts.yml
- group: build
  href: https://artifacts.apis.io/scryfall/integrations/scryfall-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/scryfall-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/scryfall/vendors/scryfall-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scryfall-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://scryfall.com/register
- group: auth
  title: ''
  type: Security
  url: https://scryfall.com/settings/security
- group: other
  title: ''
  type: Leadership
  url: https://scryfall.com/team
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/scryfall/api-types/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/scryfall/api-types/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/scryfall/api-types/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/scryfall/overview
- group: auth
  href: https://artifacts.apis.io/scryfall/security/scryfall-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scryfall-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scryfall/security/scryfall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scryfall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scryfall.com
- group: docs
  title: ''
  type: Documentation
  url: https://scryfall.com/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://scryfall.com/docs/api/cards
- group: start
  title: ''
  type: GettingStarted
  url: https://scryfall.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://scryfall.com/blog/category/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://scryfall.com/blog/category/api
- group: operate
  title: ''
  type: Support
  url: https://scryfall.com/contact
- group: operate
  title: ''
  type: Contact
  url: https://scryfall.com/contact
- group: commercial
  href: https://artifacts.apis.io/scryfall/plans/scryfall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scryfall-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scryfall/rate-limits/scryfall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scryfall-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/scryfall/rules/scryfall-rules.yml
  title: ''
  type: SpectralRules
  url: rules/scryfall-rules.yml
- group: design
  href: https://artifacts.apis.io/scryfall/vocabulary/scryfall-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scryfall-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/scryfall/json-ld/scryfall-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/scryfall-context.jsonld
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scryfall
- group: build
  title: scryfall/api-types
  type: GitHubRepository
  url: https://github.com/scryfall/api-types
- group: build
  title: scryfall/google-sheets
  type: GitHubRepository
  url: https://github.com/scryfall/google-sheets
- group: build
  title: scryfall/manamoji-slack
  type: GitHubRepository
  url: https://github.com/scryfall/manamoji-slack
- group: build
  title: scryfall/manamoji-discord
  type: GitHubRepository
  url: https://github.com/scryfall/manamoji-discord
- group: build
  title: scryfall/thopter
  type: GitHubRepository
  url: https://github.com/scryfall/thopter
- group: build
  title: scryfall/servo
  type: GitHubRepository
  url: https://github.com/scryfall/servo
- group: build
  title: scryfall/scion
  type: GitHubRepository
  url: https://github.com/scryfall/scion
- group: build
  title: scryfall/gatherer-bugs
  type: GitHubRepository
  url: https://github.com/scryfall/gatherer-bugs
- group: build
  title: scryfall/art-game
  type: GitHubRepository
  url: https://github.com/scryfall/art-game
- group: build
  title: scryfall-client (JavaScript)
  type: SDKs
  url: https://github.com/crookedneighbor/scryfall-client
- group: build
  title: scryfall-sdk (TypeScript)
  type: SDKs
  url: https://www.npmjs.com/package/scryfall-sdk
- group: build
  title: scrython (Python)
  type: SDKs
  url: https://github.com/NandaScott/Scrython
- group: build
  title: scryfall (Rust)
  type: SDKs
  url: https://docs.rs/scryfall
- group: build
  title: cryppadotta/scryfall-mcp
  type: Tools
  url: https://github.com/cryppadotta/scryfall-mcp
- group: build
  title: bmurdock/scryfall-mcp
  type: Tools
  url: https://github.com/bmurdock/scryfall-mcp
- group: build
  title: andershaig/mcp-scryfall
  type: Tools
  url: https://github.com/andershaig/mcp-scryfall
- group: build
  title: JoeMoCode/Scryfall-MCP
  type: Tools
  url: https://github.com/joemocode/scryfall-mcp
- group: build
  title: artillect/mtg-mcp-servers
  type: Tools
  url: https://github.com/artillect/mtg-mcp-servers
- group: commercial
  title: ''
  type: Pricing
  url: https://scryfall.com/donate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scryfall.com/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scryfall.com/privacy
- group: commercial
  href: https://artifacts.apis.io/scryfall/terms/scryfall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scryfall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scryfall/privacy/scryfall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scryfall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scryfall/eligibility/scryfall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scryfall-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/scryfall/data-license/scryfall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scryfall-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Scryfall provides API documentation at https://scryfall.com/docs/api but no OpenAPI/GraphQL/AsyncAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://scryfall.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Scryfall is the most comprehensive free Magic - The Gathering card database. The Scryfall API exposes Cards (search, autocomplete, named, random, collection, by various IDs), Sets, Rulings, Symbology, Catalogs, Bulk Data downloads, and card-object Migrations. The service is community-funded (Patreon / Ko-fi) and offered free of charge under the Wizards of the Coast Fan Content Policy for community software, research, and content. The API is HTTPS-only, requires a descriptive User-Agent and Accept header on every request, and asks that clients keep sustained traffic under 10 requests per second.
examples:
- key_count: 12
  name: Scryfall Bulk Data Example
  slug: scryfall-bulk-data-example
- key_count: 42
  name: Scryfall Card Example
  slug: scryfall-card-example
- key_count: 4
  name: Scryfall Card List Example
  slug: scryfall-card-list-example
- key_count: 15
  name: Scryfall Card Symbol Example
  slug: scryfall-card-symbol-example
- key_count: 4
  name: Scryfall Catalog Example
  slug: scryfall-catalog-example
- key_count: 4
  name: Scryfall Error Example
  slug: scryfall-error-example
- key_count: 8
  name: Scryfall Migration Example
  slug: scryfall-migration-example
- key_count: 3
  name: Scryfall Ruling Example
  slug: scryfall-ruling-example
- key_count: 21
  name: Scryfall Set Example
  slug: scryfall-set-example
features:
- description: Every Magic - The Gathering printing across paper, MTGO, and Arena with localized translations.
  name: Comprehensive card database
- description: Powerful Scryfall search syntax supporting color, type, format legality, set, price, oracle text, and more.
  name: Fulltext search query language
- description: Five daily JSON exports - oracle_cards, unique_artwork, default_cards, all_cards, and rulings - for offline ingestion.
  name: Daily bulk-data exports
- description: Six image renderings per card - small, normal, large, png, art_crop, border_crop.
  name: Multi-resolution card imagery
- description: USD / EUR / MTGO Tix pricing across normal, foil, and etched finishes.
  name: Up-to-date market prices
- description: Wizards of the Coast Oracle rulings plus Scryfall editorial notes per card.
  name: Oracle rulings
- description: All Magic mana and text symbols with parser endpoint and downloadable SVG art.
  name: Symbology with SVG renderings
- description: Canonical lists of card names, creature types, supertypes, keyword abilities, and more for autocomplete and validation.
  name: Catalogs of in-game data points
- description: No API key, no paid tier - usage is governed by attribution and a documented rate-limit policy.
  name: Free with attribution
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scryfall.png
integrations:
- description: Cross-referenced card identifiers and purchase links via tcgplayer_id.
  name: TCGplayer
- description: Cross-referenced card identifiers and purchase links via cardmarket_id.
  name: Cardmarket
- description: MTGO price feed integration and purchase links.
  name: Cardhoarder
- description: Cross-referenced via multiverse_ids for canonical Oracle text.
  name: Wizards of the Coast Gatherer
- description: Identifier mapping via mtgo_id and mtgo_foil_id.
  name: Magic Online (MTGO)
- description: Identifier mapping via arena_id.
  name: Magic Arena
- description: Commander-format recommendation data linked from card.related_uris.
  name: EDHREC
- description: Multiple community MCP servers expose Scryfall to Claude Desktop and other MCP clients.
  name: Anthropic Claude (MCP)
- description: Official Scryfall =SCRYFALL() custom function for spreadsheet card lookups.
  name: Google Sheets
- description: Official Scryfall Scion workflow for fast card search from Alfred.
  name: Alfred (macOS)
json_schemas:
- name: Scryfall Bulk Data
  property_count: 12
  slug: scryfall-bulk-data
- name: Scryfall Card Face
  property_count: 20
  slug: scryfall-card-face
- name: Scryfall Card
  property_count: 67
  slug: scryfall-card
- name: Scryfall Card Symbol
  property_count: 15
  slug: scryfall-card-symbol
- name: Scryfall Catalog
  property_count: 4
  slug: scryfall-catalog
- name: Scryfall Error
  property_count: 6
  slug: scryfall-error
- name: Scryfall Image URIs
  property_count: 6
  slug: scryfall-image-uris
- name: Scryfall Legalities
  property_count: 20
  slug: scryfall-legalities
- name: Scryfall List
  property_count: 7
  slug: scryfall-list
- name: Scryfall Migration
  property_count: 8
  slug: scryfall-migration
- name: Scryfall Prices
  property_count: 6
  slug: scryfall-prices
- name: Scryfall Related Card
  property_count: 6
  slug: scryfall-related-card
- name: Scryfall Ruling
  property_count: 5
  slug: scryfall-ruling
- name: Scryfall Set
  property_count: 21
  slug: scryfall-set
json_structures:
- name: Scryfall Bulk Data Structure
  property_count: 12
  slug: scryfall-bulk-data-structure
- name: Scryfall Card Structure
  property_count: 45
  slug: scryfall-card-structure
- name: Scryfall Card Symbol Structure
  property_count: 15
  slug: scryfall-card-symbol-structure
- name: Scryfall Catalog Structure
  property_count: 4
  slug: scryfall-catalog-structure
- name: Scryfall Migration Structure
  property_count: 8
  slug: scryfall-migration-structure
- name: Scryfall Ruling Structure
  property_count: 5
  slug: scryfall-ruling-structure
- name: Scryfall Set Structure
  property_count: 21
  slug: scryfall-set-structure
jsonld:
- class_count: 2
  name: Scryfall Context
  property_count: 5
  slug: scryfall-context
layout: provider
modified: '2026-05-29'
name: Scryfall
nav: Providers
network: true
overview: 'Scryfall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bulk Data API, Cards API, Catalogs API, and 4 more. Tagged areas include Magic The Gathering, Card Data, Open Data, Free, and Community Funded.


  The Scryfall catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Scryfall''s developer surface includes signup flow, documentation, API reference, getting-started guide, engineering blog, changelog, support, and 54 more developer resources.'
plans:
- name: Scryfall Plans Pricing
  plan_count: 2
  slug: scryfall-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Scryfall Rate Limits
  slug: scryfall-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Scryfall — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: scryfall-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 14
  extends: []
  name: Scryfall API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 7
  slug: scryfall-rules
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: base
      contribution: -3.17
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.62
  coverage:
    artifact_dirs: 38
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 53.2
    contract_governance: 41.7
    contract_quality: 61.6
    developer_ergonomics: 65.7
    discoverability: 78.6
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 25.0
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scryfall/scryfall-2026-06-20T193609.png
security:
- kind: domain-security
  name: Scryfall Domain Security
  slug: scryfall-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Scryfall Vulnerability Disclosure
  slug: scryfall-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: scryfall-search-and-fetch
  slug: scryfall-search-and-fetch
slug: scryfall
solutions:
- description: Powering thousands of fan-built deck builders, collection trackers, and tools.
  name: Community software
- description: Source of authoritative card data and imagery for podcasts, articles, and video content.
  name: Magic content creators
- description: Bulk-data exports enabling longitudinal analysis of Magic's design and economy.
  name: Researchers
tags:
- Magic The Gathering
- Card Data
- Open Data
- Free
- Community Funded
- Public APIs
- Gaming
- Card Games
use_cases:
- description: Powering search, autocomplete, and legality checks in deck-builder web and mobile apps.
  name: Deck building applications
- description: Aggregating USD / EUR / Tix prices across reprints for collection valuation.
  name: Price tracking and portfolio tools
- description: Inline card images, prices, and rulings inside team chat channels.
  name: Discord and Slack card-lookup bots
- description: MCP servers exposing card data, rulings, and search to Claude and other agents.
  name: LLM and AI agent integrations
- description: Bulk-data exports feed academic and journalistic research on Magic's design history and card economy.
  name: Research and dataset publishing
- description: Tracking newly-spoiled cards into and through release day via the Sets and Cards endpoints.
  name: Spoiler and set-release coverage
- description: High-resolution PNG and SVG art for personal-use proxies and educational content.
  name: Custom card-rendering and proxy printing
- description: Format-legality checks for Standard, Pioneer, Modern, Legacy, Vintage, Pauper, Commander, Brawl, Alchemy, and historic formats.
  name: Tournament-legality verification
website: https://scryfall.com
---
