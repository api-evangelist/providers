---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    pagination_ratio: paginated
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
  name: SWAPI - Star Wars API Agentic Access
  operation_count: 12
  slug: swapi-agentic-access
  summary_line: 12 operations
api_count: 7
apis:
- description: 'The Node/MongoDB community rebuild of SWAPI, maintained by @semperry at swapi.tech. Wraps the canonical SWAPI payloads inside `result.properties` envelopes and adds Discord/Reddit community surfaces. '
  name: SWAPI REST API (swapi.tech)
  slug: swapi-rest-api-swapitech
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Star Wars films (theatrical episodes I-VII supported by the canonical dataset).
  name: SWAPI - Star Wars API Films API
  slug: swapi-films-api
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: Characters from the Star Wars universe (Luke Skywalker, Darth Vader, etc.).
  name: SWAPI - Star Wars API People API
  slug: swapi-people-api
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: Planets featured across the Star Wars films.
  name: SWAPI - Star Wars API Planets API
  slug: swapi-planets-api
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: Sentient and non-sentient species of the Star Wars universe.
  name: SWAPI - Star Wars API Species API
  slug: swapi-species-api
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: Hyperdrive-capable starships (X-wings, Star Destroyers, Death Stars).
  name: SWAPI - Star Wars API Starships API
  slug: swapi-starships-api
- baseURL: https://swapi.dev/api
  baseurl_source: declared
  conformant_ops: 1
  description: Non-hyperdrive vehicles (AT-ATs, snowspeeders, sand crawlers).
  name: SWAPI - Star Wars API Vehicles API
  slug: swapi-vehicles-api
artifact_total: 41
collections:
- collection_type: open
  name: SWAPI - Star Wars Films API
  slug: open-swapi-films-api
- collection_type: open
  name: SWAPI - Star Wars Films People API
  slug: open-swapi-people-api
- collection_type: open
  name: SWAPI - Star Wars Films Planets API
  slug: open-swapi-planets-api
- collection_type: open
  name: SWAPI - Star Wars Films Species API
  slug: open-swapi-species-api
- collection_type: open
  name: SWAPI - Star Wars Films Starships API
  slug: open-swapi-starships-api
- collection_type: open
  name: SWAPI - Star Wars Films Vehicles API
  slug: open-swapi-vehicles-api
- collection_type: open
  name: SWAPI - Star Wars API
  slug: open-swapi
common:
- group: commercial
  href: https://artifacts.apis.io/swapi/plans/swapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swapi/rate-limits/swapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swapi-rate-limits.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/semperry/swapi/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/semperry/swapi/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/swapi/agentic-access/swapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swapi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/swapi/security/swapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swapi.dev/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Juriy/swapi
- group: commercial
  title: ''
  type: License
  url: https://github.com/Juriy/swapi/blob/master/LICENSE
- group: build
  title: MCP Server (johnpapa)
  type: Tools
  url: https://github.com/johnpapa/mcp-starwars
- group: build
  title: MCP Server (olaekdahl)
  type: Tools
  url: https://github.com/olaekdahl/swapi-mcp-server
- group: build
  title: MCP Server (glaucia86)
  type: Tools
  url: https://github.com/glaucia86/swapi-mcp-server-app
- group: build
  title: MCP Server (Qwizi)
  type: Tools
  url: https://github.com/Qwizi/swapi-mcp
- group: build
  title: Android SDK (Oleur)
  type: SDKs
  url: https://github.com/Oleur/SWAPI-Android-SDK
- group: build
  title: Swift SDK (bratwursted)
  type: SDKs
  url: https://github.com/bratwursted/swapi-swift
- group: build
  title: R Client (LionyxML)
  type: SDKs
  url: https://github.com/LionyxML/r-swapi-client
- group: build
  title: Java + Spring Sample
  type: CodeExamples
  url: https://github.com/vininjr/starwars
- group: build
  title: Flutter + GraphQL Sample
  type: CodeExamples
  url: https://github.com/kranfix/flutter_graphql_swapi
- group: docs
  title: Community OpenAPI (kamilkodzi)
  type: OpenAPI
  url: https://github.com/kamilkodzi/oas-swapi
- group: design
  href: https://artifacts.apis.io/swapi/json-ld/swapi-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/swapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/swapi/rules/swapi-spectral-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/swapi-spectral-rules.yml
- group: commercial
  href: https://artifacts.apis.io/swapi/plans/swapi-plans-pricing.yml
  title: ''
  type: APICommonsPlans
  url: plans/swapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swapi/rate-limits/swapi-rate-limits.yml
  title: ''
  type: APICommonsRateLimits
  url: rate-limits/swapi-rate-limits.yml
created: '2026-05-28'
description: SWAPI (Star Wars API) is a free, open Star Wars REST API exposing canonical Star Wars data — films, people, planets, species, starships, and vehicles. Originally built by Paul Hallett (@phalt) at swapi.co, it is now maintained as community mirrors at swapi.dev (Python/Django, @juriy) and www.swapi.tech (Node/MongoDB, @semperry). SWAPI is one of the most widely cited "teaching APIs" in the developer ecosystem.
examples:
- key_count: 5
  name: SWAPI - Star Wars API Getfilm Example
  slug: swapi-getfilm-example
- key_count: 5
  name: SWAPI - Star Wars API Getperson Example
  slug: swapi-getperson-example
- key_count: 5
  name: SWAPI - Star Wars API Getplanet Example
  slug: swapi-getplanet-example
- key_count: 5
  name: SWAPI - Star Wars API Getspecies Example
  slug: swapi-getspecies-example
- key_count: 5
  name: SWAPI - Star Wars API Getstarship Example
  slug: swapi-getstarship-example
- key_count: 5
  name: SWAPI - Star Wars API Getvehicle Example
  slug: swapi-getvehicle-example
- key_count: 5
  name: SWAPI - Star Wars API Listfilms Example
  slug: swapi-listfilms-example
- key_count: 5
  name: SWAPI - Star Wars API Listpeople Example
  slug: swapi-listpeople-example
image: https://avatars.githubusercontent.com/u/2014472?s=200
json_schemas:
- name: SWAPI Film
  property_count: 14
  slug: swapi-film
- name: SWAPI Person
  property_count: 16
  slug: swapi-person
- name: SWAPI Planet
  property_count: 14
  slug: swapi-planet
- name: SWAPI Species
  property_count: 15
  slug: swapi-species
- name: SWAPI Starship
  property_count: 18
  slug: swapi-starship
- name: SWAPI Vehicle
  property_count: 16
  slug: swapi-vehicle
json_structures:
- name: SWAPI - Star Wars API Film Structure
  property_count: 0
  slug: swapi-film-structure
- name: SWAPI - Star Wars API Person Structure
  property_count: 0
  slug: swapi-person-structure
- name: SWAPI - Star Wars API Planet Structure
  property_count: 0
  slug: swapi-planet-structure
- name: SWAPI - Star Wars API Species Structure
  property_count: 0
  slug: swapi-species-structure
- name: SWAPI - Star Wars API Starship Structure
  property_count: 0
  slug: swapi-starship-structure
- name: SWAPI - Star Wars API Vehicle Structure
  property_count: 0
  slug: swapi-vehicle-structure
jsonld:
- class_count: 6
  name: Swapi Context
  property_count: 61
  slug: swapi-context
layout: provider
modified: '2026-05-29'
name: SWAPI - Star Wars API
nav: Providers
network: true
overview: 'SWAPI - Star Wars API is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Films API, People API, Planets API, and 4 more. Tagged areas include Star Wars, Open Source, Teaching API, Public APIs, and REST.


  The SWAPI - Star Wars API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SWAPI - Star Wars API''s developer surface includes tooling, code examples, and 22 more developer resources.'
plans:
- name: SWAPI - Star Wars API Plans Pricing
  plan_count: 1
  slug: swapi-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: SWAPI - Star Wars API Rate Limits
  slug: swapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SWAPI - Star Wars API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: swapi-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SWAPI - Star Wars API API Rules
  rule_count: 39
  severity_counts:
    error: 10
    hint: 0
    info: 5
    warn: 24
  slug: swapi-spectral-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    - against: base
      contribution: 0.21
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 22.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.5
    catalog_earned_first_party: 0.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 27.6
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 9.5
  open_source:
    applies: true
    score: 25.0
  previous_composite: 21.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/swapi/swapi-2026-06-20T194754.png
security:
- kind: domain-security
  name: SWAPI - Star Wars API Domain Security
  slug: swapi-domain-security
  summary_line: TLSv1.3 · HSTS
slug: swapi
tags:
- Star Wars
- Open Source
- Teaching API
- Public APIs
- REST
- GraphQL
- Entertainment
- Datasets
website: https://swapi.dev/
---
