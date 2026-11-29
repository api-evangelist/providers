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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TheMealDB Agentic Access
  operation_count: 17
  slug: mealdb-agentic-access
  summary_line: 17 operations
api_count: 6
apis:
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 1
  description: The Categories.php API from TheMealDB — 1 operation(s) for categories.php.
  name: TheMealDB Categories.php API
  slug: mealdb-categories-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 0
  description: The Filter.php API from TheMealDB — 1 operation(s) for filter.php.
  name: TheMealDB Filter.php API
  slug: mealdb-filter-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The List.php API from TheMealDB — 1 operation(s) for list.php.
  name: TheMealDB List.php API
  slug: mealdb-list-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Lookup.php API from TheMealDB — 1 operation(s) for lookup.php.
  name: TheMealDB Lookup.php API
  slug: mealdb-lookup-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 0
  description: Premium-only endpoints requiring a paid lifetime supporter API key
  name: TheMealDB Premium API
  slug: mealdb-premium-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 1
  description: The Random.php API from TheMealDB — 1 operation(s) for random.php.
  name: TheMealDB Random.php API
  slug: mealdb-random-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  conformant_ops: 0
  description: The Search.php API from TheMealDB — 1 operation(s) for search.php.
  name: TheMealDB Search.php API
  slug: mealdb-search-php-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Discovery API from TheMealDB — 4 operation(s) for discovery.
  name: TheMealDB Discovery API
  slug: mealdb-discovery-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Filter API from TheMealDB — 1 operation(s) for filter.
  name: TheMealDB Filter API
  slug: mealdb-filter-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Lists API from TheMealDB — 2 operation(s) for lists.
  name: TheMealDB Lists API
  slug: mealdb-lists-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Lookup API from TheMealDB — 1 operation(s) for lookup.
  name: TheMealDB Lookup API
  slug: mealdb-lookup-api
- baseURL: https://www.themealdb.com/api/json/v1/1
  baseurl_source: declared
  description: The Search API from TheMealDB — 1 operation(s) for search.
  name: TheMealDB Search API
  slug: mealdb-search-api
artifact_total: 35
collections:
- collection_type: open
  name: TheMealDB Categories.php API
  slug: open-mealdb-categories-php-api
- collection_type: open
  name: TheMealDB Categories.php Filter.php API
  slug: open-mealdb-filter-php-api
- collection_type: open
  name: TheMealDB Categories.php List.php API
  slug: open-mealdb-list-php-api
- collection_type: open
  name: TheMealDB Categories.php Lookup.php API
  slug: open-mealdb-lookup-php-api
- collection_type: open
  name: TheMealDB Categories.php Premium API
  slug: open-mealdb-premium-api
- collection_type: open
  name: TheMealDB Categories.php Random.php API
  slug: open-mealdb-random-php-api
- collection_type: open
  name: TheMealDB Categories.php Search.php API
  slug: open-mealdb-search-php-api
common:
- group: other
  href: https://artifacts.apis.io/mealdb/capabilities/mealdb-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mealdb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mealdb/agentic-access/mealdb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mealdb-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mealdb/security/mealdb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mealdb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.themealdb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.themealdb.com/api.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.themealdb.com/api.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.themealdb.com/terms_of_use.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.themealdb.com/privacy_policy.php
- group: commercial
  href: https://artifacts.apis.io/mealdb/plans/mealdb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mealdb-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mealdb/rate-limits/mealdb-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mealdb-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mealdb/finops/mealdb-finops.yml
  title: ''
  type: FinOps
  url: finops/mealdb-finops.yml
- group: other
  title: ''
  type: X
  url: https://twitter.com/TheAudioDB
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TheDataDB/
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/pFvgaXV
- group: commercial
  href: https://artifacts.apis.io/mealdb/terms/mealdb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mealdb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mealdb/privacy/mealdb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mealdb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mealdb/eligibility/mealdb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mealdb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mealdb/ai-preferences/mealdb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mealdb-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mealdb/data-license/mealdb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mealdb-data-license.yml
created: '2026-06-13'
description: TheMealDB is an open, crowd-sourced database of recipes from around the world offering a free REST API with 669 meals, 927 ingredients, 300+ recipes complete with ingredients, step-by-step cooking instructions, categories, area cuisines, and meal images. The API and site will always remain free at point of access; a lifetime supporter upgrade unlocks premium V2 endpoints including multi-ingredient filtering, random sets, latest meals, and the ability to add custom meals and images.
examples:
- key_count: 3
  name: Filter By Category
  slug: filter-by-category
- key_count: 3
  name: List Categories
  slug: list-categories
- key_count: 3
  name: Search Meal By Name
  slug: search-meal-by-name
finops:
- has_sources: true
  method: generated
  name: TheMealDB Finops
  primary_unit: ''
  service_category: Open Data
  slug: mealdb-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mealdb.png
json_schemas:
- name: Category
  property_count: 4
  slug: category
- name: MealSummary
  property_count: 3
  slug: meal-summary
- name: Meal
  property_count: 53
  slug: meal
- name: Meal
  property_count: 16
  slug: themealdb-meal
json_structures:
- name: Themealdb Meal Structure
  property_count: 16
  slug: themealdb-meal-structure
jsonld:
- class_count: 56
  name: Mealdb Context
  property_count: 2
  slug: mealdb-context
- class_count: 6
  name: Themealdb Context
  property_count: 21
  slug: themealdb-context
layout: provider
modified: '2026-06-13'
name: TheMealDB
nav: Providers
network: true
overview: 'TheMealDB publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Categories.php API, Filter.php API, List.php API, and 9 more. Tagged areas include Food, Recipes, Meals, Cooking, and Ingredients.


  The TheMealDB catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  TheMealDB''s developer surface includes documentation, pricing, and 17 more developer resources.'
plans:
- name: TheMealDB Plans Pricing
  plan_count: 2
  slug: mealdb-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: TheMealDB Rate Limits
  slug: mealdb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TheMealDB — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mealdb-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 13.3
      score: 12.7
      weight: 0.15
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.3
    catalog_earned_first_party: 0.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 9.8
    contract_quality: 64.1
    developer_ergonomics: 14.3
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 41.7
      total: 12
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/mealdb/mealdb-2026-06-20T185110.png
security:
- kind: domain-security
  name: TheMealDB Domain Security
  slug: mealdb-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mealdb
tags:
- Food
- Recipes
- Meals
- Cooking
- Ingredients
- Cuisine
- Open Data
website: https://www.themealdb.com
---
