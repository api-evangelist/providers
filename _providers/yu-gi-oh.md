---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: YGOPRODeck Agentic Access
  operation_count: 7
  slug: yu-gi-oh-agentic-access
  summary_line: 7 operations
api_count: 5
apis:
- baseURL: https://db.ygoprodeck.com/api/v7
  baseurl_source: declared
  conformant_ops: 1
  description: Recognised Yu-Gi-Oh! archetype catalog.
  name: YGOPRODeck Archetypes API
  slug: yu-gi-oh-archetypes-api
- baseURL: https://db.ygoprodeck.com/api/v7
  baseurl_source: declared
  conformant_ops: 2
  description: Yu-Gi-Oh! card set catalog and per-print details.
  name: YGOPRODeck Card Sets API
  slug: yu-gi-oh-card-sets-api
- baseURL: https://db.ygoprodeck.com/api/v7
  baseurl_source: declared
  conformant_ops: 0
  description: Card search, filtering, and metadata retrieval.
  name: YGOPRODeck Cards API
  slug: yu-gi-oh-cards-api
- baseURL: https://db.ygoprodeck.com/api/v7
  baseurl_source: declared
  conformant_ops: 1
  description: Database version and freshness information.
  name: YGOPRODeck Database API
  slug: yu-gi-oh-database-api
- baseURL: https://db.ygoprodeck.com/api/v7
  baseurl_source: declared
  conformant_ops: 1
  description: Valid value enumerations used by the search engine.
  name: YGOPRODeck Reference Data API
  slug: yu-gi-oh-reference-data-api
artifact_total: 61
collections:
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Database Archetypes API
  slug: open-yu-gi-oh-archetypes-api
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Database Archetypes Card Sets API
  slug: open-yu-gi-oh-card-sets-api
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Database Archetypes Cards API
  slug: open-yu-gi-oh-cards-api
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Archetypes Database API
  slug: open-yu-gi-oh-database-api
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Database Archetypes Reference Data API
  slug: open-yu-gi-oh-reference-data-api
- collection_type: open
  name: YGOPRODeck Yu-Gi-Oh! Card Database API
  slug: open-yu-gi-oh-ygoprodeck
common:
- group: company
  title: ''
  type: Blog
  url: https://ygoprodeck.com/category/format-article/news
- group: agent
  href: https://artifacts.apis.io/yu-gi-oh/agentic-access/yu-gi-oh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yu-gi-oh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/yu-gi-oh/security/yu-gi-oh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yu-gi-oh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ygoprodeck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ygoprodeck.com/api-guide/
- group: docs
  title: Supplemental API Guide
  type: Documentation
  url: https://ygoprodeck.com/api-guide-supplemental/
- group: commercial
  title: YGOPRODeck Premium (supports the free API)
  type: Pricing
  url: https://ygoprodeck.com/premium/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: docs
  title: magicDGS-gaming/ygoprodeck-openapi
  type: ThirdPartyOpenAPI
  url: https://github.com/magicDGS-gaming/ygoprodeck-openapi
- group: operate
  title: 20 Requests per Second per IP (1 hour ban on violation)
  type: RateLimits
  url: https://ygoprodeck.com/api-guide/
- group: build
  title: Draw Yu-Gi-Oh! Card GitHub Action
  type: Tools
  url: https://github.com/Doarakko/draw-action
- group: build
  title: YGO Bubble Tea CLI
  type: Tools
  url: https://github.com/Morphclue/ygo-bubble-tea
- group: build
  title: YGOPRODeckArchive (.NET archiver)
  type: Tools
  url: https://github.com/BillyCool/YGOPRODeckArchive
- group: build
  title: MCP Server (alisyedn/yugioh-mcp-server)
  type: Tools
  url: https://github.com/alisyedn/yugioh-mcp-server
- group: build
  title: MCP Server (ludoplex/yugioh-mcp-server - PSCT + ruling engine)
  type: Tools
  url: https://github.com/ludoplex/yugioh-mcp-server
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/vocabulary/yu-gi-oh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yu-gi-oh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/json-ld/yu-gi-oh-ygoprodeck-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yu-gi-oh-ygoprodeck-context.jsonld
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/rules/yu-gi-oh-rules.yml
  title: ''
  type: SpectralRules
  url: rules/yu-gi-oh-rules.yml
created: '2026-05-28'
description: YGOPRODeck is a community-run Yu-Gi-Oh! TCG database and deck-sharing platform that exposes a free, public REST API (v7) for querying every Yu-Gi-Oh! card, archetype, card set, banlist status, format legality, market price, and card image. The API is the canonical open data source used by community deck builders, mobile apps, Discord bots, simulators, and analytics tools across the Yu-Gi-Oh! ecosystem.
examples:
- key_count: 1
  name: Ygoprodeck Api Archetype Example
  slug: ygoprodeck-api-archetype-example
- key_count: 2
  name: Ygoprodeck Api Card Class Values Example
  slug: ygoprodeck-api-card-class-values-example
- key_count: 21
  name: Ygoprodeck Api Card Example
  slug: ygoprodeck-api-card-example
- key_count: 4
  name: Ygoprodeck Api Card Image Example
  slug: ygoprodeck-api-card-image-example
- key_count: 16
  name: Ygoprodeck Api Card Misc Info Example
  slug: ygoprodeck-api-card-misc-info-example
- key_count: 5
  name: Ygoprodeck Api Card Price Example
  slug: ygoprodeck-api-card-price-example
- key_count: 5
  name: Ygoprodeck Api Card Printing Entry Example
  slug: ygoprodeck-api-card-printing-entry-example
- key_count: 2
  name: Ygoprodeck Api Card Search Response Example
  slug: ygoprodeck-api-card-search-response-example
- key_count: 5
  name: Ygoprodeck Api Card Set Example
  slug: ygoprodeck-api-card-set-example
- key_count: 6
  name: Ygoprodeck Api Card Set Print Example
  slug: ygoprodeck-api-card-set-print-example
- key_count: 4
  name: Ygoprodeck Api Card Type Entry Example
  slug: ygoprodeck-api-card-type-entry-example
- key_count: 5
  name: Ygoprodeck Api Card Values Example
  slug: ygoprodeck-api-card-values-example
- key_count: 2
  name: Ygoprodeck Api Database Version Example
  slug: ygoprodeck-api-database-version-example
- key_count: 5
  name: Ygoprodeck Api Monster Values Example
  slug: ygoprodeck-api-monster-values-example
- key_count: 7
  name: Ygoprodeck Api Search Meta Example
  slug: ygoprodeck-api-search-meta-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yu-gi-oh.png
json_schemas:
- name: Archetype
  property_count: 1
  slug: ygoprodeck-api-archetype
- name: CardClassValues
  property_count: 2
  slug: ygoprodeck-api-card-class-values
- name: CardImage
  property_count: 4
  slug: ygoprodeck-api-card-image
- name: CardMiscInfo
  property_count: 16
  slug: ygoprodeck-api-card-misc-info
- name: CardPrice
  property_count: 5
  slug: ygoprodeck-api-card-price
- name: CardPrintingEntry
  property_count: 5
  slug: ygoprodeck-api-card-printing-entry
- name: Card
  property_count: 21
  slug: ygoprodeck-api-card
- name: CardSearchResponse
  property_count: 2
  slug: ygoprodeck-api-card-search-response
- name: CardSetPrint
  property_count: 6
  slug: ygoprodeck-api-card-set-print
- name: CardSet
  property_count: 5
  slug: ygoprodeck-api-card-set
- name: CardTypeEntry
  property_count: 4
  slug: ygoprodeck-api-card-type-entry
- name: CardValues
  property_count: 5
  slug: ygoprodeck-api-card-values
- name: DatabaseVersion
  property_count: 2
  slug: ygoprodeck-api-database-version
- name: MonsterValues
  property_count: 5
  slug: ygoprodeck-api-monster-values
- name: SearchMeta
  property_count: 7
  slug: ygoprodeck-api-search-meta
json_structures:
- name: Ygoprodeck Api Archetype Structure
  property_count: 1
  slug: ygoprodeck-api-archetype-structure
- name: Ygoprodeck Api Card Class Values Structure
  property_count: 2
  slug: ygoprodeck-api-card-class-values-structure
- name: Ygoprodeck Api Card Image Structure
  property_count: 4
  slug: ygoprodeck-api-card-image-structure
- name: Ygoprodeck Api Card Misc Info Structure
  property_count: 16
  slug: ygoprodeck-api-card-misc-info-structure
- name: Ygoprodeck Api Card Price Structure
  property_count: 5
  slug: ygoprodeck-api-card-price-structure
- name: Ygoprodeck Api Card Printing Entry Structure
  property_count: 5
  slug: ygoprodeck-api-card-printing-entry-structure
- name: Ygoprodeck Api Card Search Response Structure
  property_count: 2
  slug: ygoprodeck-api-card-search-response-structure
- name: Ygoprodeck Api Card Set Print Structure
  property_count: 6
  slug: ygoprodeck-api-card-set-print-structure
- name: Ygoprodeck Api Card Set Structure
  property_count: 5
  slug: ygoprodeck-api-card-set-structure
- name: Ygoprodeck Api Card Structure
  property_count: 21
  slug: ygoprodeck-api-card-structure
- name: Ygoprodeck Api Card Type Entry Structure
  property_count: 4
  slug: ygoprodeck-api-card-type-entry-structure
- name: Ygoprodeck Api Card Values Structure
  property_count: 5
  slug: ygoprodeck-api-card-values-structure
- name: Ygoprodeck Api Database Version Structure
  property_count: 2
  slug: ygoprodeck-api-database-version-structure
- name: Ygoprodeck Api Monster Values Structure
  property_count: 5
  slug: ygoprodeck-api-monster-values-structure
- name: Ygoprodeck Api Search Meta Structure
  property_count: 7
  slug: ygoprodeck-api-search-meta-structure
jsonld:
- class_count: 15
  name: Yu Gi Oh Ygoprodeck Context
  property_count: 73
  slug: yu-gi-oh-ygoprodeck-context
layout: provider
modified: '2026-10-06'
name: YGOPRODeck
nav: Providers
network: true
overview: 'YGOPRODeck is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Archetypes API, Card Sets API, Cards API, and 2 more. Tagged areas include Games, Trading Card Games, Yu Gi Oh, Card Database, and Open Data.


  The YGOPRODeck catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  YGOPRODeck''s developer surface includes engineering blog, documentation, pricing, tooling, and 14 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: YGOPRODeck — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: yu-gi-oh-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: YGOPRODeck API Rules
  rule_count: 43
  severity_counts:
    error: 20
    hint: 0
    info: 7
    warn: 16
  slug: yu-gi-oh-rules
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.3
      score: 4.9
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 19.1
    contract_governance: 27.3
    contract_quality: 24.7
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 25.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/yu-gi-oh/yu-gi-oh-2026-06-20T201751.png
security:
- kind: domain-security
  name: YGOPRODeck Domain Security
  slug: yu-gi-oh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yu-gi-oh
tags:
- Games
- Trading Card Games
- Yu Gi Oh
- Card Database
- Open Data
- Community API
- Public APIs
website: https://ygoprodeck.com/
---
