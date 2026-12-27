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
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ReceptAPI Agentic Access
  operation_count: 5
  slug: receptapi-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://receptapi.se/api/v1
  baseurl_source: declared
  description: Ingredienser
  name: ReceptAPI Ingredients API
  slug: receptapi-ingredients-api
- baseURL: https://receptapi.se/api/v1
  baseurl_source: declared
  description: Recept
  name: ReceptAPI Recipes API
  slug: receptapi-recipes-api
- baseURL: https://receptapi.se/api/v1
  baseurl_source: declared
  description: Sök
  name: ReceptAPI Search API
  slug: receptapi-search-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/receptapi/capabilities/receptapi-capability-edges.yml
  title: ReceptAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/receptapi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/receptapi/agentic-access/receptapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/receptapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/receptapi/rules/receptapi-rules.yml
  title: ''
  type: Spectral
  url: rules/receptapi-rules.yml
- group: design
  href: https://artifacts.apis.io/receptapi/json-ld/receptapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/receptapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/receptapi/vocabulary/receptapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/receptapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/receptapi/data-model/receptapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/receptapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/receptapi/errors/receptapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/receptapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/receptapi/conformance/receptapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/receptapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/receptapi/llms/receptapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/receptapi-llms.txt
- group: other
  href: https://artifacts.apis.io/receptapi/hosts/receptapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/receptapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/receptapi/vendors/receptapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/receptapi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/receptapi/authentication/receptapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/receptapi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/receptapi/security/receptapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/receptapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://receptapi.se
- group: docs
  title: ''
  type: Documentation
  url: https://receptapi.se/docs
- group: docs
  title: ''
  type: APIReference
  url: https://receptapi.se/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://receptapi.se/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://receptapi.se/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://receptapi.se/priser
- group: operate
  title: ''
  type: Support
  url: https://receptapi.se/konto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://receptapi.se/docs#villkor
created: '2026-11-08'
description: ReceptAPI provides Swedish recipes as structured JSON data, including normalized ingredients, EU‑14 allergens, step‑by‑step instructions with timers, and scalable servings. The API is free to try without a key (50 calls/day) and offers higher limits with a free key. It serves over 11 000 recipes for developers building food apps, grocery services, and AI agents.
image: https://receptapi.se/opengraph-image?50d31d9439d6cac5
json_schemas:
- name: Ingredient
  property_count: 10
  slug: receptapi-ingredient
- name: Meta
  property_count: 6
  slug: receptapi-meta
- name: RecipeListItem
  property_count: 13
  slug: receptapi-recipe-list-item
- name: Recipe
  property_count: 21
  slug: receptapi-recipe
jsonld:
- class_count: 5
  name: Receptapi Context
  property_count: 28
  slug: receptapi-context
layout: provider
modified: '2026-11-08'
name: ReceptAPI
nav: Providers
network: true
overview: 'ReceptAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Ingredients API, Recipes API, and Search API. Tagged areas include Recipes, Swedish, Food, and Data.


  The ReceptAPI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReceptAPI''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: ReceptAPI API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: receptapi-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: ReceptAPI Authentication
  slug: receptapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ReceptAPI Domain Security
  slug: receptapi-domain-security
  summary_line: TLSv1.3 · DMARC
slug: receptapi
tags:
- Recipes
- Swedish
- Food
- Data
website: https://receptapi.se
---
