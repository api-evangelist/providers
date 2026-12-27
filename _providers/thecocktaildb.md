---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TheCocktailDB Agentic Access
  operation_count: 5
  slug: thecocktaildb-agentic-access
  summary_line: 5 operations
api_count: 5
apis:
- description: Free cocktail and drinks recipe database with a REST API providing drink recipes, ingredients, glass types, categories, and cocktail images. Search cocktails by name, ingredient, category, glass type,
  name: TheCocktailDB API
  slug: thecocktaildb
- baseURL: https://www.thecocktaildb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 0
  description: Filter cocktails by attributes
  name: TheCocktailDB Filter API
  slug: thecocktaildb-filter-api
- baseURL: https://www.thecocktaildb.com/api/json/v1/1
  baseurl_source: declared
  description: List available categories, glasses, and ingredients
  name: TheCocktailDB List API
  slug: thecocktaildb-list-api
- baseURL: https://www.thecocktaildb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve details by ID
  name: TheCocktailDB Lookup API
  slug: thecocktaildb-lookup-api
- baseURL: https://www.thecocktaildb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 0
  description: Search for cocktails and ingredients
  name: TheCocktailDB Search API
  slug: thecocktaildb-search-api
artifact_total: 30
collections:
- collection_type: open
  name: TheCocktailDB Filter API
  slug: open-thecocktaildb-filter-api
- collection_type: open
  name: TheCocktailDB Filter List API
  slug: open-thecocktaildb-list-api
- collection_type: open
  name: TheCocktailDB Filter Lookup API
  slug: open-thecocktaildb-lookup-api
- collection_type: open
  name: TheCocktailDB Filter Search API
  slug: open-thecocktaildb-search-api
- collection_type: open
  name: TheCocktailDB API
  slug: open-thecocktaildb
common:
- group: agent
  href: https://artifacts.apis.io/thecocktaildb/agentic-access/thecocktaildb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thecocktaildb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thecocktaildb/security/thecocktaildb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thecocktaildb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thecocktaildb.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thecocktaildb.com/api.php
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/thecocktaildb
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thecocktaildb
- group: company
  title: ''
  type: Blog
  url: https://www.thecocktaildb.com/about.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patreon.com/thedatadb
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/thecocktaildb-status
- group: other
  title: ''
  type: X
  url: https://twitter.com/TheAudioDB
- group: commercial
  href: https://artifacts.apis.io/thecocktaildb/plans/thecocktaildb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thecocktaildb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thecocktaildb/rate-limits/thecocktaildb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thecocktaildb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thecocktaildb/finops/thecocktaildb-finops.yml
  title: ''
  type: FinOps
  url: finops/thecocktaildb-finops.yml
created: '2026-06-13'
description: An open, crowd-sourced database of cocktails and drinks from around the world with a free API providing drink recipes, ingredients, glass types, categories, and cocktail images.
examples:
- key_count: 1
  name: TheCocktailDB Cocktails Response Example
  slug: thecocktaildb-cocktails-response-example
- key_count: 29
  name: TheCocktailDB Drink Example
  slug: thecocktaildb-drink-example
- key_count: 1
  name: TheCocktailDB Filter Response Example
  slug: thecocktaildb-filter-response-example
- key_count: 1
  name: TheCocktailDB List Response Example
  slug: thecocktaildb-list-response-example
finops:
- has_sources: true
  method: generated
  name: TheCocktailDB Finops
  primary_unit: ''
  service_category: Recipes / Open Data
  slug: thecocktaildb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thecocktaildb.png
json_schemas:
- name: CocktailsResponse
  property_count: 1
  slug: thecocktaildb-cocktails-response
- name: Drink
  property_count: 25
  slug: thecocktaildb-drink
- name: FilterResponse
  property_count: 1
  slug: thecocktaildb-filter-response
- name: ListResponse
  property_count: 1
  slug: thecocktaildb-list-response
json_structures:
- name: TheCocktailDB Cocktails Response Structure
  property_count: 1
  slug: thecocktaildb-cocktails-response-structure
- name: TheCocktailDB Drink Structure
  property_count: 25
  slug: thecocktaildb-drink-structure
- name: TheCocktailDB Filter Response Structure
  property_count: 1
  slug: thecocktaildb-filter-response-structure
- name: TheCocktailDB List Response Structure
  property_count: 1
  slug: thecocktaildb-list-response-structure
jsonld:
- class_count: 4
  name: Thecocktaildb Context
  property_count: 26
  slug: thecocktaildb-context
layout: provider
modified: '2026-06-13'
name: TheCocktailDB
nav: Providers
network: true
overview: 'TheCocktailDB is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Filter API, List API, Lookup API, and 2 more. Tagged areas include Cocktails, Drinks, Recipes, Food and Beverage, and Open Data.


  The TheCocktailDB catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TheCocktailDB''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: TheCocktailDB Plans Pricing
  plan_count: 2
  slug: thecocktaildb-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 2
  name: TheCocktailDB Rate Limits
  slug: thecocktaildb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TheCocktailDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: thecocktaildb-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: TheCocktailDB API Rules
  rule_count: 24
  severity_counts:
    error: 8
    hint: 0
    info: 3
    warn: 13
  slug: thecocktaildb-spectral-rules
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 13.3
      score: 4.6
      weight: 0.15
    base: 21.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 21.7
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 23.8
  previous_composite: 20.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/thecocktaildb/thecocktaildb-2026-06-20T195244.png
security:
- kind: domain-security
  name: TheCocktailDB Domain Security
  slug: thecocktaildb-domain-security
  summary_line: TLSv1.3
slug: thecocktaildb
tags:
- Cocktails
- Drinks
- Recipes
- Food and Beverage
- Open Data
website: https://www.thecocktaildb.com/
---
