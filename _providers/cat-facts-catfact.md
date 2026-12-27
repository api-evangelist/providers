---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cat Facts (catfact.ninja) Agentic Access
  operation_count: 3
  slug: cat-facts-catfact-agentic-access
  summary_line: 3 operations
api_count: 2
apis:
- baseURL: https://catfact.ninja
  baseurl_source: spec
  conformant_ops: 1
  description: Catalog of cat breeds with country, origin, coat, and pattern.
  name: Cat Facts (catfact.ninja) Breeds API
  slug: cat-facts-catfact-breeds-api
- baseURL: https://catfact.ninja
  baseurl_source: spec
  conformant_ops: 2
  description: Random cat trivia, individually or in paginated lists.
  name: Cat Facts (catfact.ninja) Facts API
  slug: cat-facts-catfact-facts-api
artifact_total: 25
collections:
- collection_type: open
  name: Cat Facts Breeds API
  slug: open-cat-facts-catfact-breeds-api
- collection_type: open
  name: Cat Breeds Facts API
  slug: open-cat-facts-catfact-facts-api
- collection_type: open
  name: Cat Facts API
  slug: open-cat-facts-catfact
common:
- group: agent
  href: https://artifacts.apis.io/cat-facts-catfact/agentic-access/cat-facts-catfact-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cat-facts-catfact-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cat-facts-catfact/security/cat-facts-catfact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cat-facts-catfact-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catfact.ninja/
- group: docs
  title: ''
  type: SwaggerUI
  url: https://catfact.ninja/
- group: docs
  title: ''
  type: OpenAPI
  url: https://catfact.ninja/docs?api-docs.json
- group: operate
  title: ''
  type: ContactEmail
  url: mailto:contact@catfact.ninja
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: auth
  title: No Authentication Required
  type: Authentication
  url: https://catfact.ninja/
- group: build
  title: MCP Server (Community — cursethevulgar)
  type: Tools
  url: https://github.com/cursethevulgar/catfact-mcp-server
- group: build
  title: MCP Server (Community — mtrmarko)
  type: Tools
  url: https://github.com/mtrmarko/cat-facts-mcp
- group: build
  title: MCP Server (Community — Volspan)
  type: Tools
  url: https://github.com/volspan-deployments/cat-facts-mcp
- group: design
  href: https://artifacts.apis.io/cat-facts-catfact/rules/cat-facts-catfact-rules.yml
  title: ''
  type: SpectralRules
  url: rules/cat-facts-catfact-rules.yml
- group: design
  href: https://artifacts.apis.io/cat-facts-catfact/vocabulary/cat-facts-catfact-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cat-facts-catfact-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cat-facts-catfact/json-ld/cat-facts-catfact-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/cat-facts-catfact-context.jsonld
created: '2026-05-28'
description: Cat Facts is a free, no-authentication community REST API at catfact.ninja that serves random cat trivia and a catalog of cat breeds. It exposes three documented endpoints — a single random fact, a paginated list of facts, and a paginated list of breeds — and ships a Swagger UI based OpenAPI 3.0 document at /docs. The service is widely used in API onboarding tutorials, demos, and sample apps because it requires no API key and returns small, predictable JSON payloads.
examples:
- key_count: 5
  name: Cat Facts (catfact.ninja) Breed Example
  slug: cat-facts-catfact-breed-example
- key_count: 13
  name: Cat Facts (catfact.ninja) Breed List Example
  slug: cat-facts-catfact-breed-list-example
- key_count: 2
  name: Cat Facts (catfact.ninja) Cat Fact Example
  slug: cat-facts-catfact-cat-fact-example
- key_count: 13
  name: Cat Facts (catfact.ninja) Cat Fact List Example
  slug: cat-facts-catfact-cat-fact-list-example
- key_count: 3
  name: Cat Facts (catfact.ninja) Pagination Link Example
  slug: cat-facts-catfact-pagination-link-example
image: https://catfact.ninja/docs/asset/favicon-32x32.png
json_schemas:
- name: BreedList
  property_count: 13
  slug: cat-facts-catfact-breed-list
- name: Breed
  property_count: 5
  slug: cat-facts-catfact-breed
- name: CatFactList
  property_count: 13
  slug: cat-facts-catfact-cat-fact-list
- name: CatFact
  property_count: 2
  slug: cat-facts-catfact-cat-fact
- name: PaginationLink
  property_count: 3
  slug: cat-facts-catfact-pagination-link
json_structures:
- name: Cat Facts (catfact.ninja) Breed List Structure
  property_count: 13
  slug: cat-facts-catfact-breed-list-structure
- name: Cat Facts (catfact.ninja) Breed Structure
  property_count: 5
  slug: cat-facts-catfact-breed-structure
- name: Cat Facts (catfact.ninja) Cat Fact List Structure
  property_count: 13
  slug: cat-facts-catfact-cat-fact-list-structure
- name: Cat Facts (catfact.ninja) Cat Fact Structure
  property_count: 2
  slug: cat-facts-catfact-cat-fact-structure
- name: Cat Facts (catfact.ninja) Pagination Link Structure
  property_count: 3
  slug: cat-facts-catfact-pagination-link-structure
jsonld:
- class_count: 9
  name: Cat Facts Catfact Context
  property_count: 22
  slug: cat-facts-catfact-context
layout: provider
modified: '2026-05-30'
name: Cat Facts (catfact.ninja)
nav: Providers
network: true
overview: 'Cat Facts (catfact.ninja) is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Breeds API and Facts API. Tagged areas include Animals, Cats, Trivia, Public APIs, and Community.


  The Cat Facts (catfact.ninja) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Cat Facts (catfact.ninja)''s developer surface includes authentication, tooling, and 12 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cat Facts (catfact.ninja) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: cat-facts-catfact-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Cat Facts (catfact.ninja) API Rules
  rule_count: 37
  severity_counts:
    error: 8
    hint: 0
    info: 4
    warn: 25
  slug: cat-facts-catfact-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 19.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 27.3
    contract_quality: 24.3
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 18.7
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cat-facts-catfact/cat-facts-catfact-2026-06-20T174040.png
security:
- kind: domain-security
  name: Cat Facts (catfact.ninja) Domain Security
  slug: cat-facts-catfact-domain-security
  summary_line: TLSv1.3
slug: cat-facts-catfact
tags:
- Animals
- Cats
- Trivia
- Public APIs
- Community
- No Authentication
- REST
website: https://catfact.ninja/
---
