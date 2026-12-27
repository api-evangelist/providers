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
    auth_clarity: bearer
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
    pagination_ratio: na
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Disney API Agentic Access
  operation_count: 4
  slug: disney-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- description: 'GraphQL Disney character API hosted at /graphql. Single root field `characters(page, pageSize, filter)` returns a `CharacterPage` with `items` and `paginationInfo`. The `CharacterFilterInput` accepts '
  name: Disney API (GraphQL)
  slug: disney-api-graphql
- baseURL: https://api.disneyapi.dev
  baseurl_source: declared
  conformant_ops: 3
  description: Endpoints that list, retrieve, and filter Disney characters.
  name: Disney API Characters API
  slug: disney-characters-api
- baseURL: https://api.disneyapi.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Service discovery endpoint that enumerates available REST routes.
  name: Disney API Index API
  slug: disney-index-api
artifact_total: 24
collections:
- collection_type: open
  name: Disney Characters API
  slug: open-disney-characters-api
- collection_type: open
  name: Disney Characters Index API
  slug: open-disney-index-api
- collection_type: open
  name: Disney API
  slug: open-disney
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ManuCastrillonM/disney-api/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ManuCastrillonM/disney-api/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/ManuCastrillonM/disney-api/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/disney/agentic-access/disney-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/disney-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/disney/security/disney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/disney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://disneyapi.dev
- group: docs
  title: ''
  type: Documentation
  url: https://disneyapi.dev/docs/
- group: build
  title: Disney API (RESTful and GraphQL server)
  type: SourceCode
  url: https://github.com/ManuCastrillonM/disney-api
- group: build
  title: disneyapi.dev documentation site (Gatsby)
  type: SourceCode
  url: https://github.com/ManuCastrillonM/disneyapi.dev
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/ManuCastrillonM/disney-api/blob/main/LICENSE
- group: operate
  title: ''
  type: StatusPage
  url: https://status.disneyapi.dev/
- group: start
  title: Support Us (donations to underwrite hosting)
  type: Signup
  url: https://disneyapi.dev/support-us/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ManuCastrillonM/disney-api
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ManuCastrillonM/disneyapi.dev
- group: design
  href: https://artifacts.apis.io/disney/rules/disney-rules.yml
  title: ''
  type: SpectralRules
  url: rules/disney-rules.yml
- group: design
  href: https://artifacts.apis.io/disney/vocabulary/disney-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/disney-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/disney/json-ld/disney-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/disney-context.jsonld
- group: docs
  href: https://artifacts.apis.io/disney/json-schema/disney-character-schema.json
  title: Character
  type: JSONSchema
  url: json-schema/disney-character-schema.json
- group: docs
  href: https://artifacts.apis.io/disney/json-schema/disney-character-page-schema.json
  title: CharacterPage
  type: JSONSchema
  url: json-schema/disney-character-page-schema.json
- group: docs
  href: https://artifacts.apis.io/disney/json-schema/disney-page-info-schema.json
  title: PageInfo
  type: JSONSchema
  url: json-schema/disney-page-info-schema.json
- group: docs
  href: https://artifacts.apis.io/disney/json-schema/disney-service-index-schema.json
  title: ServiceIndex
  type: JSONSchema
  url: json-schema/disney-service-index-schema.json
- group: design
  href: https://artifacts.apis.io/disney/json-structure/disney-character-structure.json
  title: Character
  type: JSONStructure
  url: json-structure/disney-character-structure.json
- group: design
  href: https://artifacts.apis.io/disney/json-structure/disney-character-page-structure.json
  title: CharacterPage
  type: JSONStructure
  url: json-structure/disney-character-page-structure.json
- group: design
  href: https://artifacts.apis.io/disney/json-structure/disney-page-info-structure.json
  title: PageInfo
  type: JSONStructure
  url: json-structure/disney-page-info-structure.json
- group: design
  href: https://artifacts.apis.io/disney/json-structure/disney-service-index-structure.json
  title: ServiceIndex
  type: JSONStructure
  url: json-structure/disney-service-index-structure.json
- group: build
  href: https://artifacts.apis.io/disney/examples/disney-character-example.json
  title: Character Example
  type: Examples
  url: examples/disney-character-example.json
- group: build
  href: https://artifacts.apis.io/disney/examples/disney-character-page-example.json
  title: CharacterPage Example
  type: Examples
  url: examples/disney-character-page-example.json
- group: build
  href: https://artifacts.apis.io/disney/examples/disney-service-index-example.json
  title: ServiceIndex Example
  type: Examples
  url: examples/disney-service-index-example.json
- group: operate
  href: https://artifacts.apis.io/disney/rate-limits/disney-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/disney-rate-limits.yml
created: '2026-05-29'
description: Community-maintained RESTful and GraphQL API exposing a database of 9,820+ Disney characters and the films, short films, TV shows, video games, and park attractions they appear in. The project (BSD-3-Clause) is developed in the open by Manu Castrillon at https://github.com/ManuCastrillonM/disney-api and documented at https://disneyapi.dev. The REST surface is unauthenticated and read-only. Disney and Disney characters are trademarks of The Walt Disney Company; this project is community fan-content and is not affiliated with or endorsed by Disney.
examples:
- key_count: 11
  name: Disney API Character Example
  slug: disney-character-example
- key_count: 2
  name: Disney API Character Page Example
  slug: disney-character-page-example
- key_count: 3
  name: Disney API Service Index Example
  slug: disney-service-index-example
graphqls:
- description: 'GraphQL Disney character API hosted at /graphql. Single root field `characters(page, pageSize, filter)` returns a `CharacterPage` with `items` and `paginationInfo`. The `CharacterFilterInput` accepts '
  name: Disney API GraphQL API
  slug: disney-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/disney.png
json_schemas:
- name: CharacterPage
  property_count: 2
  slug: disney-character-page
- name: Character
  property_count: 13
  slug: disney-character
- name: PageInfo
  property_count: 4
  slug: disney-page-info
- name: ServiceIndex
  property_count: 3
  slug: disney-service-index
json_structures:
- name: Disney API Character Page Structure
  property_count: 2
  slug: disney-character-page-structure
- name: Disney API Character Structure
  property_count: 13
  slug: disney-character-structure
- name: Disney API Page Info Structure
  property_count: 4
  slug: disney-page-info-structure
- name: Disney API Service Index Structure
  property_count: 3
  slug: disney-service-index-structure
jsonld:
- class_count: 9
  name: Disney Context
  property_count: 15
  slug: disney-context
layout: provider
modified: '2026-05-29'
name: Disney API
nav: Providers
network: true
overview: 'Disney API is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Characters API, Index API, and 1 more. Tagged areas include Entertainment, Characters, Disney, Open Source, and Fan API.


  The Disney API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Disney API''s developer surface includes documentation, signup flow, code examples, and 26 more developer resources.'
random_paper: 12
rate_limits:
- limit_count: 3
  name: Disney API Rate Limits
  slug: disney-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Disney API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: disney-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Disney API API Rules
  rule_count: 41
  severity_counts:
    error: 12
    hint: 0
    info: 9
    warn: 20
  slug: disney-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: base
      contribution: 1.26
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 27.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 63.0
    catalog_earned_first_party: 0.0
    catalog_gap: 52.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 27.3
    contract_quality: 27.1
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 40.0
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/disney/disney-2026-06-20T180046.png
security:
- kind: domain-security
  name: Disney API Domain Security
  slug: disney-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: disney
tags:
- Entertainment
- Characters
- Disney
- Open Source
- Fan API
- REST
- GraphQL
website: https://disneyapi.dev
---
