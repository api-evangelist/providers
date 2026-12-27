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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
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
artifact_total: 69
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
- group: agent
  href: https://artifacts.apis.io/yu-gi-oh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/yu-gi-oh/packages/yu-gi-oh-packages.yml
  title: ''
  type: Packages
  url: packages/yu-gi-oh-packages.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/rules/yu-gi-oh-rules.yml
  title: ''
  type: Spectral
  url: rules/yu-gi-oh-rules.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/rules/yu-gi-oh-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/yu-gi-oh-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/json-ld/yu-gi-oh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yu-gi-oh-context.jsonld
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/data-model/yu-gi-oh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yu-gi-oh-data-model.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/errors/yu-gi-oh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yu-gi-oh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yu-gi-oh/conformance/yu-gi-oh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yu-gi-oh-conformance.yml
- group: other
  href: https://artifacts.apis.io/yu-gi-oh/hosts/yu-gi-oh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yu-gi-oh-hosts.yml
- group: build
  href: https://artifacts.apis.io/yu-gi-oh/integrations/yu-gi-oh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/yu-gi-oh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/yu-gi-oh/vendors/yu-gi-oh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yu-gi-oh-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://ygoprodeck.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ygoprodeck.com/status/ygoprodeck
- group: company
  title: ''
  type: Newsroom
  url: https://ygoprodeck.com/category/format-article/news
- group: start
  title: ''
  type: Login
  url: https://ygoprodeck.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ygoprodeck.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ygoprodeck.com/changelog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/YGOPRODeck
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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ygoprodeck.com/privacy-policy/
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
- name: Archetype
  property_count: 1
  slug: yu-gi-oh-archetype
- name: Card
  property_count: 21
  slug: yu-gi-oh-card
- name: CardSearchResponse
  property_count: 2
  slug: yu-gi-oh-card-search-response
- name: CardSetPrint
  property_count: 6
  slug: yu-gi-oh-card-set-print
- name: CardSet
  property_count: 5
  slug: yu-gi-oh-card-set
- name: CardValues
  property_count: 5
  slug: yu-gi-oh-card-values
- name: DatabaseVersion
  property_count: 2
  slug: yu-gi-oh-database-version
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
- class_count: 16
  name: Yu Gi Oh Context
  property_count: 74
  slug: yu-gi-oh-context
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


  The YGOPRODeck catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  YGOPRODeck''s developer surface includes support, changelog, engineering blog, documentation, pricing, tooling, and 31 more developer resources.'
random_paper: 31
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
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.33
      facet: regulatory
      mean: 13.3
      score: 11.1
      weight: 0.15
    base: 39.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.91
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 30.7
    developer_ergonomics: 48.1
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
