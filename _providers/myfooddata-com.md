---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MyFoodData Nutrition API Agentic Access
  operation_count: 9
  slug: myfooddata-com-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Foods API from MyFoodData Nutrition API, for foods.
  name: MyFoodData Nutrition API Foods API
  slug: myfooddata-com-foods-api
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Health API from MyFoodData Nutrition API, for health.
  name: MyFoodData Nutrition API Health API
  slug: myfooddata-com-health-api
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Mcp API from MyFoodData Nutrition API, for mcp.
  name: MyFoodData Nutrition API MCP API
  slug: myfooddata-com-mcp-api
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Plans API from MyFoodData Nutrition API, for plans.
  name: MyFoodData Nutrition API Plans API
  slug: myfooddata-com-plans-api
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Recipes API from MyFoodData Nutrition API, for recipes.
  name: MyFoodData Nutrition API Recipes API
  slug: myfooddata-com-recipes-api
- baseURL: https://api.myfooddata.com
  baseurl_source: declared
  description: The Search API from MyFoodData Nutrition API, for search.
  name: MyFoodData Nutrition API Search API
  slug: myfooddata-com-search-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/myfooddata-com/agentic-access/myfooddata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myfooddata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myfooddata-com/plans/myfooddata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myfooddata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myfooddata-com/rules/myfooddata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/myfooddata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/myfooddata-com/json-ld/myfooddata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myfooddata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/myfooddata-com/vocabulary/myfooddata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myfooddata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myfooddata-com/data-model/myfooddata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myfooddata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/myfooddata-com/errors/myfooddata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myfooddata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myfooddata-com/conformance/myfooddata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myfooddata-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/myfooddata-com/hosts/myfooddata-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/myfooddata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myfooddata-com/vendors/myfooddata-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/myfooddata-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myfooddata.com/terms.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myfooddata.com/privacy.php
- group: company
  title: ''
  type: Newsroom
  url: https://www.myfooddata.com/press
- group: start
  title: ''
  type: Login
  url: https://userpage.myfooddata.com/sign-in
- group: auth
  href: https://artifacts.apis.io/myfooddata-com/authentication/myfooddata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myfooddata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myfooddata-com/security/myfooddata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myfooddata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.myfooddata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.myfooddata.com/developers
created: '2026-12-22'
description: MyFoodData provides a free nutrition tracking platform with a comprehensive food database, recipe calculator, amino acid tools, and API access to over 3 million foods from USDA, national tables, branded items, and Open Food Facts. Developers can integrate nutrition data into apps via REST endpoints, supporting nutrient lookup, recipe analysis, and diet planning.
image: https://www.myfooddata.com/images/intro/myfooddata-index.jpg
json_schemas:
- name: FoodBatch
  property_count: 3
  slug: myfooddata-com-food-batch
- name: Food
  property_count: 9
  slug: myfooddata-com-food
- name: RecipeAnalysis
  property_count: 8
  slug: myfooddata-com-recipe-analysis
- name: RecipeRequest
  property_count: 5
  slug: myfooddata-com-recipe-request
- name: SearchResponse
  property_count: 6
  slug: myfooddata-com-search-response
jsonld:
- class_count: 8
  name: Myfooddata Com Context
  property_count: 31
  slug: myfooddata-com-context
layout: provider
modified: '2026-12-22'
name: MyFoodData Nutrition API
nav: Providers
network: true
overview: 'MyFoodData Nutrition API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Foods API, Health API, MCP API, and 3 more. Tagged areas include Company, Nutrition, Food Data, Free, and Database.


  The MyFoodData Nutrition API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyFoodData Nutrition API''s developer surface includes authentication, documentation, and 16 more developer resources.'
plans:
- name: MyFoodData Nutrition API Plans Pricing
  plan_count: 3
  slug: myfooddata-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: MyFoodData Nutrition API API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 1
  slug: myfooddata-com-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MyFoodData Nutrition API Authentication
  slug: myfooddata-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: MyFoodData Nutrition API Domain Security
  slug: myfooddata-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myfooddata-com
tags:
- Company
- Nutrition
- Food Data
- Free
- Database
website: https://www.myfooddata.com
---
