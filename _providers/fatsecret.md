---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: fatsecret Agentic Access
  operation_count: 25
  slug: fatsecret-agentic-access
  summary_line: 25 operations · 8 acting
api_count: 1
apis:
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Daily exercise tracking
  name: fatsecret Exercise Diary API
  phrasing_intents:
  - id: getExerciseEntries
    intent: List exercise diary entries
    question: What exercises have I logged in my diary?
  - id: commitExerciseEntries
    intent: Log exercises in the diary
    question: How do I record a workout in my exercise diary?
  phrasing_ops: 2
  slug: fatsecret-exercise-diary-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Daily food entries and summaries
  name: fatsecret Food Diary API
  phrasing_intents:
  - id: getFoodEntries
    intent: Get a day's food diary entries
    question: What did I eat today according to my food diary?
  - id: createFoodEntry
    intent: Add a food entry to the diary
    question: How do I log a meal in my food diary?
  - id: getFoodEntriesMonth
    intent: Summarize the food diary for a month
    question: What is my monthly food diary summary?
  phrasing_ops: 3
  slug: fatsecret-food-diary-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Search and retrieve food nutrition data
  name: fatsecret Foods API
  phrasing_intents:
  - id: searchFoods
    intent: Search the food database
    question: What is the fat content of a banana in the food database?
  - id: autocompleteFoods
    intent: Autocomplete a food search
    question: Can I get food name suggestions as I type a food search?
  - id: findFoodByBarcode
    intent: Find a food by barcode
    question: How do I look up a packaged food's nutrition facts by its barcode?
  - id: getFood
    intent: Get a food's nutrition facts
    question: What are the calories and protein of a specific food?
  phrasing_ops: 4
  slug: fatsecret-foods-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Identify foods and their nutrition from a photograph
  name: fatsecret Image Recognition API
  phrasing_intents:
  - id: recognizeFoodsInImage
    intent: Recognize foods in a photo
    question: How many calories did I eat based on a photo of my meal?
  phrasing_ops: 1
  slug: fatsecret-image-recognition-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Turn a free-text meal description into matched foods and nutrition
  name: fatsecret Natural Language Processing API
  phrasing_intents:
  - id: processNaturalLanguageMeal
    intent: Parse a free-text meal description
    question: How do I estimate serving sizes and calories from a sentence like 'I had toast and eggs for breakfast'?
  phrasing_ops: 1
  slug: fatsecret-natural-language-processing-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: User-managed custom foods and favorites
  name: fatsecret Profile Foods API
  phrasing_intents:
  - id: getFavoriteFoods
    intent: List favorite foods
    question: Which foods have I marked as favorites?
  - id: addFavoriteFood
    intent: Add a food to favorites
    question: How do I mark a food as a favorite?
  - id: deleteFavoriteFood
    intent: Remove a food from favorites
    question: Can I remove a food from my favorites?
  phrasing_ops: 3
  slug: fatsecret-profile-foods-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Saved meals and meal items
  name: fatsecret Profile Meals API
  phrasing_intents:
  - id: listSavedMeals
    intent: List my saved meals
    question: What meals have I saved to my food diary?
  - id: createSavedMeal
    intent: Save a meal to my diary
    question: How do I save a meal I ate to my food diary?
  phrasing_ops: 2
  slug: fatsecret-profile-meals-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Search and retrieve recipes
  name: fatsecret Recipes API
  phrasing_intents:
  - id: searchRecipes
    intent: Search recipes
    question: Can I find recipes that match a search expression?
  - id: getRecipe
    intent: Get a recipe
    question: Can I look up one recipe by its ID?
  - id: listRecipeTypes
    intent: List recipe types
    question: What recipe types are available to search by?
  phrasing_ops: 3
  slug: fatsecret-recipes-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: Reference data for brands, categories, and exercises
  name: fatsecret Reference API
  phrasing_intents:
  - id: listFoodBrands
    intent: List food brands
    question: Which food brands are available to search by?
  - id: listFoodCategories
    intent: List food categories
    question: What food categories can I search by?
  - id: listFoodSubCategories
    intent: List food sub-categories
    question: What sub-categories exist under each food category?
  - id: listExercises
    intent: List exercises
    question: What exercises are available to log?
  phrasing_ops: 4
  slug: fatsecret-reference-api
- baseURL: https://platform.fatsecret.com/rest
  baseurl_source: declared
  description: User weight history
  name: fatsecret Weight Tracking API
  phrasing_intents:
  - id: getWeights
    intent: Get weight history
    question: What has my weight history looked like over time?
  - id: updateWeight
    intent: Record a weight entry
    question: How do I record today's weight?
  phrasing_ops: 2
  slug: fatsecret-weight-tracking-api
artifact_total: 36
collections:
- collection_type: open
  name: fatsecret Exercise Diary API
  slug: open-fatsecret-exercise-diary-api
- collection_type: open
  name: fatsecret Food Diary API
  slug: open-fatsecret-food-diary-api
- collection_type: open
  name: fatsecret Foods API
  slug: open-fatsecret-foods-api
- collection_type: open
  name: fatsecret Image Recognition API
  slug: open-fatsecret-image-recognition-api
- collection_type: open
  name: fatsecret Natural Language Processing API
  slug: open-fatsecret-natural-language-processing-api
- collection_type: open
  name: fatsecret Platform API
  slug: open-fatsecret-platform
- collection_type: open
  name: fatsecret Profile Foods API
  slug: open-fatsecret-profile-foods-api
- collection_type: open
  name: fatsecret Profile Meals API
  slug: open-fatsecret-profile-meals-api
- collection_type: open
  name: fatsecret Recipes API
  slug: open-fatsecret-recipes-api
- collection_type: open
  name: fatsecret Reference API
  slug: open-fatsecret-reference-api
- collection_type: open
  name: fatsecret Weight Tracking API
  slug: open-fatsecret-weight-tracking-api
common:
- group: other
  href: https://artifacts.apis.io/fatsecret/capabilities/fatsecret-capability-edges.yml
  title: fatsecret Business Capability Map
  type: CapabilityMap
  url: capabilities/fatsecret-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fatsecret/agentic-access/fatsecret-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fatsecret-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fatsecret/security/fatsecret-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fatsecret-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fatsecret/authentication/fatsecret-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fatsecret-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fatsecret/scopes/fatsecret-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fatsecret-scopes.yml
- group: build
  href: https://artifacts.apis.io/fatsecret/packages/fatsecret-packages.yml
  title: ''
  type: Packages
  url: packages/fatsecret-packages.yml
- group: agent
  href: https://artifacts.apis.io/fatsecret/well-known/fatsecret-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fatsecret-well-known.yml
- group: build
  href: https://artifacts.apis.io/fatsecret/mcp/fatsecret-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fatsecret-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fatsecret/llms/fatsecret-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fatsecret-llms.txt
- group: design
  href: https://artifacts.apis.io/fatsecret/conformance/fatsecret-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fatsecret-conformance.yml
- group: design
  href: https://artifacts.apis.io/fatsecret/errors/fatsecret-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/fatsecret-error-codes.yml
- group: design
  href: https://artifacts.apis.io/fatsecret/lifecycle/fatsecret-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fatsecret-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fatsecret/conventions/fatsecret-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fatsecret-conventions.yml
- group: design
  href: https://artifacts.apis.io/fatsecret/data-model/fatsecret-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fatsecret-data-model.yml
- group: start
  href: https://artifacts.apis.io/fatsecret/sandbox/fatsecret-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fatsecret-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/fatsecret/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fatsecret/plans/fatsecret-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fatsecret-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fatsecret/rate-limits/fatsecret-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fatsecret-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fatsecret/finops/fatsecret-finops.yml
  title: ''
  type: FinOps
  url: finops/fatsecret-finops.yml
- group: docs
  href: https://artifacts.apis.io/fatsecret/rules/fatsecret-jsonschema-spectral-rules.yml
  title: Spectral Rules
  type: Documentation
  url: rules/fatsecret-jsonschema-spectral-rules.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fatsecret-group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fatsecret
- group: company
  title: ''
  type: Website
  url: https://platform.fatsecret.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.fatsecret.com/platform-api
- group: docs
  title: ''
  type: Documentation
  url: https://platform.fatsecret.com/platform-api
- group: docs
  title: ''
  type: APIReference
  url: https://platform.fatsecret.com/docs/guides
- group: start
  title: ''
  type: SignUp
  url: https://platform.fatsecret.com/register
- group: start
  title: ''
  type: Login
  url: https://platform.fatsecret.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://platform.fatsecret.com/api-editions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platform.fatsecret.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foods.fatsecret.com/Default.aspx?pa=priv&l=en
- group: operate
  title: ''
  type: Support
  url: https://groups.google.com/g/fatsecret-platform-api
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/fatsecret/workspace/fatsecret-public-apis/collection/25958240-f307c228-34ed-42bb-8866-79dae97523a6
- group: start
  title: ''
  type: Console
  url: https://platform.fatsecret.com/api-demo
- group: docs
  title: ''
  type: Guides
  url: https://platform.fatsecret.com/docs/guides
- group: company
  title: ''
  type: Blog
  url: https://blog.fatsecret.com/rss
- group: commercial
  href: https://artifacts.apis.io/fatsecret/terms/fatsecret-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fatsecret-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fatsecret/privacy/fatsecret-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fatsecret-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fatsecret/eligibility/fatsecret-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fatsecret-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fatsecret/ai-preferences/fatsecret-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fatsecret-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fatsecret/data-license/fatsecret-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fatsecret-data-license.yml
created: '2025-03-01'
description: fatsecret is a global nutrition and wellness platform whose Platform API exposes a verified database of more than 2.3 million foods across 58 countries and 26 languages, plus recipes, exercises, image recognition, natural language processing, and user-scoped food diary, exercise diary, and weight tracking. The API is used by more than 50,000 developers and serves over 700 million calls per month. Bootstrapped and profitable since 2006, fatsecret has never raised venture funding.
finops:
- has_sources: true
  method: derived
  name: fatsecret Finops
  primary_unit: ''
  service_category: ''
  slug: fatsecret-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fatsecret.png
json_schemas:
- name: fatsecret Food Diary Entry
  property_count: 11
  slug: fatsecret-food-entry
- name: fatsecret Food
  property_count: 6
  slug: fatsecret-food
- name: fatsecret Recipe
  property_count: 13
  slug: fatsecret-recipe
layout: provider
modified: '2026-08-12'
name: fatsecret
nav: Providers
network: true
overview: 'fatsecret publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Exercise Diary API, Food Diary API, Foods API, and 7 more. Tagged areas include Artificial Intelligence, Barcode Scanning, Calories, Diets, and Image Recognition.


  The fatsecret catalog on APIs.io includes 1 Spectral governance ruleset.


  fatsecret''s developer surface includes authentication, sandbox, documentation, API reference, signup flow, pricing, support, and 34 more developer resources.'
plans:
- name: fatsecret Plans Pricing
  plan_count: 3
  slug: fatsecret-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: fatsecret Rate Limits
  slug: fatsecret-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: fatsecret — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fatsecret-jsonschema-spectral-rules
scopes:
- name: fatsecret Scopes
  scope_count: 7
  slug: fatsecret-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 12.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.38
  coverage:
    artifact_dirs: 40
    catalog_earned: 73.3
    catalog_earned_first_party: 24.0
    catalog_gap: 41.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 14.4
    contract_quality: 49.7
    developer_ergonomics: 55.2
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 20.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fatsecret/fatsecret-2026-06-20T181056.png
security:
- kind: authentication
  name: fatsecret Authentication
  slug: fatsecret-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: fatsecret Domain Security
  slug: fatsecret-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Log a meal to a member's food diary
  slug: fatsecret-log-a-meal
  url: https://artifacts.apis.io/fatsecret/skills/fatsecret-log-a-meal.md
- name: Look up verified nutrition for a food
  slug: fatsecret-look-up-nutrition
  url: https://artifacts.apis.io/fatsecret/skills/fatsecret-look-up-nutrition.md
- name: Find recipes and build saved meals
  slug: fatsecret-recipes-and-saved-meals
  url: https://artifacts.apis.io/fatsecret/skills/fatsecret-recipes-and-saved-meals.md
- name: Track a member's weight and exercise
  slug: fatsecret-track-weight-and-exercise
  url: https://artifacts.apis.io/fatsecret/skills/fatsecret-track-weight-and-exercise.md
slug: fatsecret
tags:
- Artificial Intelligence
- Barcode Scanning
- Calories
- Diets
- Image Recognition
- Natural Language Processing
- Exercise
- Fitness
- Food Diary
- Health
- Macronutrients
- Nutrition
- Recipes
- Weight Tracking
- Food and Beverage
website: https://platform.fatsecret.com/
---
