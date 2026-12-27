---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zestful Agentic Access
  operation_count: 1
  slug: zestful-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://sandbox.zestfuldata.com
  baseurl_source: declared
  description: Ingredient parsing operations
  name: Zestful Parse API
  slug: zestful-parse-api
artifact_total: 16
collections:
- collection_type: open
  name: Zestful Parse API
  slug: open-zestful-parse-api
- collection_type: open
  name: Zestful
  slug: open-zestful
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zestful/overview
- group: commercial
  href: https://artifacts.apis.io/zestful/plans/zestful-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zestful-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zestful/rate-limits/zestful-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zestful-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zestful/finops/zestful-finops.yml
  title: ''
  type: FinOps
  url: finops/zestful-finops.yml
- group: agent
  href: https://artifacts.apis.io/zestful/agentic-access/zestful-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zestful-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zestful/security/zestful-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zestful-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zestful/authentication/zestful-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zestful-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zestful
- group: company
  title: Zestful Website
  type: Website
  url: https://zestfuldata.com/
- group: docs
  title: API Reference
  type: Documentation
  url: https://zestfuldata.com/docs/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://zestfuldata.com/pricing/
- group: build
  title: Zestful on RapidAPI
  type: Integrations
  url: https://rapidapi.com/zestfuldata/api/recipe-and-ingredient-analysis
- group: build
  title: Zestful Client
  type: SDKs
  url: https://github.com/mtlynch/zestful-client
- group: design
  href: https://artifacts.apis.io/zestful/vocabulary/zestful-vocabulary.yml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/zestful-vocabulary.yml
created: '2024-11-14'
description: Zestful provides a machine-learning-powered ingredient parser API that turns plain recipe ingredient strings into structured JSON data. The API extracts quantity, unit, product name, preparation notes, and USDA FoodData Central database matches from free-form recipe text. Designed for recipe app developers building searchable recipes, shopping lists, and ingredient databases.
examples:
- key_count: 2
  name: Zestful Parse Ingredients Example
  slug: zestful-parse-ingredients-example
finops:
- has_sources: false
  method: generated
  name: Zestful Finops
  primary_unit: request
  service_category: API
  slug: zestful-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zestful.png
json_schemas:
- name: Zestful Parsed Ingredient
  property_count: 4
  slug: zestful-ingredient
- name: Zestful Parse Ingredients Response
  property_count: 3
  slug: zestful-parse-response
json_structures:
- name: Zestful Ingredient Structure
  property_count: 0
  slug: zestful-ingredient-structure
jsonld:
- class_count: 0
  name: Zestful Context
  property_count: 15
  slug: zestful-context
layout: provider
modified: '2026-05-19'
name: Zestful
nav: Providers
network: true
overview: 'Zestful publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Parse API. Tagged areas include Food, Ingredients, Parser, Recipes, and USDA.


  The Zestful catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Zestful''s developer surface includes authentication, documentation, pricing, and 11 more developer resources.'
plans:
- name: Zestful Plans Pricing
  plan_count: 3
  slug: zestful-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Zestful Rate Limits
  slug: zestful-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Zestful — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: zestful-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Zestful API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: zestful-rules
score:
  band: thin
  composite: 36.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 70.6
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 36.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zestful/zestful-2026-06-20T201840.png
security:
- kind: authentication
  name: Zestful Authentication
  slug: zestful-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zestful Domain Security
  slug: zestful-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zestful
tags:
- Food
- Ingredients
- Parser
- Recipes
- USDA
website: https://zestfuldata.com/
---
