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
    pagination_ratio: false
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
  score: 16.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CalorieNinjas Agentic Access
  operation_count: 3
  slug: calorie-ninjas-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.calorieninjas.com/v1
  baseurl_source: declared
  description: The Imagetextnutrition API from CalorieNinjas — 1 operation(s) for imagetextnutrition.
  name: CalorieNinjas Imagetextnutrition API
  slug: calorie-ninjas-imagetextnutrition-api
- baseURL: https://api.calorieninjas.com/v1
  baseurl_source: declared
  description: The Nutrition API from CalorieNinjas — 1 operation(s) for nutrition.
  name: CalorieNinjas Nutrition API
  slug: calorie-ninjas-nutrition-api
- baseURL: https://api.calorieninjas.com/v1
  baseurl_source: declared
  description: The Recipe API from CalorieNinjas — 1 operation(s) for recipe.
  name: CalorieNinjas Recipe API
  slug: calorie-ninjas-recipe-api
artifact_total: 14
collections:
- collection_type: open
  name: CalorieNinjas Imagetextnutrition API
  slug: open-calorie-ninjas-imagetextnutrition-api
- collection_type: open
  name: CalorieNinjas Imagetextnutrition Nutrition API
  slug: open-calorie-ninjas-nutrition-api
- collection_type: open
  name: CalorieNinjas Imagetextnutrition Recipe API
  slug: open-calorie-ninjas-recipe-api
- collection_type: open
  name: CalorieNinjas
  slug: open-calorieninjas
common:
- group: commercial
  href: https://artifacts.apis.io/calorie-ninjas/plans/calorie-ninjas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calorie-ninjas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/calorie-ninjas/rate-limits/calorie-ninjas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/calorie-ninjas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/calorie-ninjas/finops/calorie-ninjas-finops.yml
  title: ''
  type: FinOps
  url: finops/calorie-ninjas-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.calorieninjas.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.calorieninjas.com/
- group: agent
  href: https://artifacts.apis.io/calorie-ninjas/agentic-access/calorie-ninjas-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calorie-ninjas-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/calorie-ninjas/security/calorie-ninjas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calorie-ninjas-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/calorie-ninjas/authentication/calorie-ninjas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calorie-ninjas-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://calorieninjas.com/
- group: docs
  title: ''
  type: Documentation
  url: https://calorieninjas.com/api
- group: start
  title: ''
  type: Login
  url: https://calorieninjas.com/signin
- group: start
  title: ''
  type: Signup
  url: https://calorieninjas.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calorieninjas.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calorieninjas.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://calorieninjas.com/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://calorieninjas.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/calorie-ninjas/terms/calorie-ninjas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calorie-ninjas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calorie-ninjas/privacy/calorie-ninjas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calorie-ninjas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/calorie-ninjas/eligibility/calorie-ninjas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/calorie-ninjas-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/calorie-ninjas/ai-preferences/calorie-ninjas-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/calorie-ninjas-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/calorie-ninjas/data-license/calorie-ninjas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/calorie-ninjas-data-license.yml
created: '2024-03-30'
description: CalorieNinjas provides an easy, free Nutrition Facts and Recipe API. Developers can retrieve nutrition information for over 100,000 foods and beverages using natural language queries, extract nutrition information from images of food-related text (menus, recipes, food journals), and search recipes matching search queries. All endpoints use a simple API key authentication model via the X-Api-Key header.
finops:
- has_sources: false
  method: generated
  name: CalorieNinjas Finops
  primary_unit: request
  service_category: API
  slug: calorie-ninjas-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/calorie-ninjas.png
layout: provider
modified: '2026-10-06'
name: CalorieNinjas
nav: Providers
network: true
overview: 'CalorieNinjas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Imagetextnutrition API, Nutrition API, and Recipe API. Tagged areas include Beverages, Food, Image Recognition, Nutrition, and Recipes.


  The CalorieNinjas catalog on APIs.io includes 1 Spectral governance ruleset.


  CalorieNinjas'' developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, pricing, and 15 more developer resources.'
plans:
- name: CalorieNinjas Plans Pricing
  plan_count: 3
  slug: calorie-ninjas-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: CalorieNinjas Rate Limits
  slug: calorie-ninjas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: CalorieNinjas API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: calorie-ninjas-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.68
  coverage:
    artifact_dirs: 21
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/calorie-ninjas/calorie-ninjas-2026-06-20T173849.png
security:
- kind: authentication
  name: CalorieNinjas Authentication
  slug: calorie-ninjas-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CalorieNinjas Domain Security
  slug: calorie-ninjas-domain-security
  summary_line: TLSv1.3
slug: calorie-ninjas
tags:
- Beverages
- Food
- Image Recognition
- Nutrition
- Recipes
website: https://www.calorieninjas.com/
---
