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
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Superhero API (akabab) Agentic Access
  operation_count: 8
  slug: superheroes-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Per-character physical appearance slices.
  name: Superhero API (akabab) Appearance API
  slug: superheroes-appearance-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Per-character biographical slices.
  name: Superhero API (akabab) Biography API
  slug: superheroes-biography-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Full character records and the consolidated dataset.
  name: Superhero API (akabab) Characters API
  slug: superheroes-characters-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Per-character group affiliations and relatives.
  name: Superhero API (akabab) Connections API
  slug: superheroes-connections-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  description: Multi-resolution character image assets.
  name: Superhero API (akabab) Images API
  slug: superheroes-images-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Per-character powerstats slices (intelligence, strength, etc.).
  name: Superhero API (akabab) Powerstats API
  slug: superheroes-powerstats-api
- baseURL: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api
  baseurl_source: declared
  conformant_ops: 1
  description: Per-character occupation and base slices.
  name: Superhero API (akabab) Work API
  slug: superheroes-work-api
artifact_total: 32
collections:
- collection_type: open
  name: Superhero API (akabab) Appearance API
  slug: open-superheroes-appearance-api
- collection_type: open
  name: Superhero API (akabab) Appearance Biography API
  slug: open-superheroes-biography-api
- collection_type: open
  name: Superhero API (akabab) Appearance Characters API
  slug: open-superheroes-characters-api
- collection_type: open
  name: Superhero API (akabab) Appearance Connections API
  slug: open-superheroes-connections-api
- collection_type: open
  name: Superhero API (akabab) Appearance Images API
  slug: open-superheroes-images-api
- collection_type: open
  name: Superhero API (akabab) Appearance Powerstats API
  slug: open-superheroes-powerstats-api
- collection_type: open
  name: Superhero API (akabab) Appearance Work API
  slug: open-superheroes-work-api
- collection_type: open
  name: Superhero API (akabab)
  slug: open-superheroes
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/akabab/superhero-api/issues
- group: agent
  href: https://artifacts.apis.io/superheroes/agentic-access/superheroes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superheroes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/superheroes/security/superheroes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superheroes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://akabab.github.io/superhero-api/api/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/akabab/superhero-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akabab
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/akabab/superhero-api/blob/master/LICENSE
- group: other
  title: jsDelivr CDN Mirror
  type: CDN
  url: https://cdn.jsdelivr.net/gh/akabab/superhero-api@0.3.0/api/
- group: other
  title: superheroapi.com (Original Source)
  type: OriginalSource
  url: https://superheroapi.com
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/superheroes/rules/superheroes-rules.yml
  title: ''
  type: SpectralRules
  url: rules/superheroes-rules.yml
- group: design
  href: https://artifacts.apis.io/superheroes/vocabulary/superheroes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superheroes-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superheroes/json-ld/superheroes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superheroes-context.jsonld
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-character-schema.json
  title: Character
  type: JSONSchema
  url: json-schema/superheroes-character-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-powerstats-schema.json
  title: Powerstats
  type: JSONSchema
  url: json-schema/superheroes-powerstats-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-appearance-schema.json
  title: Appearance
  type: JSONSchema
  url: json-schema/superheroes-appearance-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-biography-schema.json
  title: Biography
  type: JSONSchema
  url: json-schema/superheroes-biography-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-work-schema.json
  title: Work
  type: JSONSchema
  url: json-schema/superheroes-work-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-connections-schema.json
  title: Connections
  type: JSONSchema
  url: json-schema/superheroes-connections-schema.json
- group: docs
  href: https://artifacts.apis.io/superheroes/json-schema/superheroes-images-schema.json
  title: Images
  type: JSONSchema
  url: json-schema/superheroes-images-schema.json
- group: design
  href: https://artifacts.apis.io/superheroes/json-structure/superheroes-character-structure.json
  title: Character
  type: JSONStructure
  url: json-structure/superheroes-character-structure.json
- group: build
  href: https://artifacts.apis.io/superheroes/examples/superheroes-character-example.json
  title: Character Example
  type: Examples
  url: examples/superheroes-character-example.json
- group: build
  href: https://artifacts.apis.io/superheroes/examples/superheroes-all-example.json
  title: All Characters Example
  type: Examples
  url: examples/superheroes-all-example.json
- group: build
  href: https://artifacts.apis.io/superheroes/examples/superheroes-powerstats-example.json
  title: Powerstats Example
  type: Examples
  url: examples/superheroes-powerstats-example.json
- group: operate
  href: https://artifacts.apis.io/superheroes/rate-limits/superheroes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superheroes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superheroes/plans/superheroes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superheroes-plans-pricing.yml
created: '2026-05-28'
description: Open-source REST API exposing 731 superheroes and villains drawn from multiple comic universes (Marvel, DC, Dark Horse, Image, and more) under a single, unauthenticated JSON surface. The dataset is rebuilt from the original superheroapi.com source, cleaned up, and republished as static JSON files served from GitHub Pages and the jsDelivr CDN. Each character includes powerstats, appearance, biography, work, connections, and a multi-resolution image set.
examples:
- key_count: 9
  name: Superhero API (akabab) Character Example
  slug: superheroes-character-example
- key_count: 6
  name: Superhero API (akabab) Powerstats Example
  slug: superheroes-powerstats-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superheroes.png
json_schemas:
- name: Appearance
  property_count: 6
  slug: superheroes-appearance
- name: Biography
  property_count: 7
  slug: superheroes-biography
- name: Character
  property_count: 9
  slug: superheroes-character
- name: Connections
  property_count: 2
  slug: superheroes-connections
- name: Images
  property_count: 4
  slug: superheroes-images
- name: Powerstats
  property_count: 6
  slug: superheroes-powerstats
- name: Work
  property_count: 2
  slug: superheroes-work
json_structures:
- name: Superhero API (akabab) Character Structure
  property_count: 9
  slug: superheroes-character-structure
jsonld:
- class_count: 36
  name: Superheroes Context
  property_count: 1
  slug: superheroes-context
layout: provider
modified: '2026-05-29'
name: Superhero API (akabab)
nav: Providers
network: true
overview: 'Superhero API (akabab) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appearance API, Biography API, Characters API, and 4 more. Tagged areas include Superheroes, Comic Books, Open Source, Static API, and GitHub Pages.


  The Superhero API (akabab) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Superhero API (akabab)''s developer surface includes code examples and 25 more developer resources.'
plans:
- name: Superhero API (akabab) Plans Pricing
  plan_count: 1
  slug: superheroes-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Superhero API (akabab) Rate Limits
  slug: superheroes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Superhero API (akabab) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: superheroes-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Superhero API (akabab) API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: superheroes-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 28.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 59.9
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/superheroes/superheroes-2026-06-20T194712.png
security:
- kind: domain-security
  name: Superhero API (akabab) Domain Security
  slug: superheroes-domain-security
  summary_line: TLSv1.3 · HSTS
slug: superheroes
tags:
- Superheroes
- Comic Books
- Open Source
- Static API
- GitHub Pages
- Public APIs
- Comics
website: https://akabab.github.io/superhero-api/api/
---
