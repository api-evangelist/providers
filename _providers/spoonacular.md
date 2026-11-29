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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Spoonacular Agentic Access
  operation_count: 99
  slug: spoonacular-agentic-access
  summary_line: 99 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Ingredients API from Spoonacular — 9 operation(s) for ingredients.
  name: Spoonacular Ingredients API
  slug: spoonacular-ingredients-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Meal Planning API from Spoonacular — 12 operation(s) for meal planning.
  name: Spoonacular Meal Planning API
  slug: spoonacular-meal-planning-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Menu Items API from Spoonacular — 8 operation(s) for menu items.
  name: Spoonacular Menu Items API
  slug: spoonacular-menu-items-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Misc API from Spoonacular — 11 operation(s) for misc.
  name: Spoonacular Misc API
  slug: spoonacular-misc-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Products API from Spoonacular — 11 operation(s) for products.
  name: Spoonacular Products API
  slug: spoonacular-products-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Recipes API from Spoonacular — 42 operation(s) for recipes.
  name: Spoonacular Recipes API
  slug: spoonacular-recipes-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Wine API from Spoonacular — 4 operation(s) for wine.
  name: Spoonacular Wine API
  slug: spoonacular-wine-api
artifact_total: 71
collections:
- collection_type: postman
  name: spoonacular Ingredients API
  slug: postman-spoonacular-ingredients-api
- collection_type: postman
  name: spoonacular Ingredients Meal Planning API
  slug: postman-spoonacular-meal-planning-api
- collection_type: postman
  name: spoonacular Ingredients Menu Items API
  slug: postman-spoonacular-menu-items-api
- collection_type: postman
  name: spoonacular Ingredients Misc API
  slug: postman-spoonacular-misc-api
- collection_type: postman
  name: spoonacular Ingredients Products API
  slug: postman-spoonacular-products-api
- collection_type: postman
  name: spoonacular Ingredients Recipes API
  slug: postman-spoonacular-recipes-api
- collection_type: postman
  name: spoonacular Ingredients Wine API
  slug: postman-spoonacular-wine-api
- collection_type: open
  name: spoonacular Ingredients API
  slug: open-spoonacular-ingredients-api
- collection_type: open
  name: spoonacular Ingredients Meal Planning API
  slug: open-spoonacular-meal-planning-api
- collection_type: open
  name: spoonacular Ingredients Menu Items API
  slug: open-spoonacular-menu-items-api
- collection_type: open
  name: spoonacular Ingredients Misc API
  slug: open-spoonacular-misc-api
- collection_type: open
  name: spoonacular Ingredients Products API
  slug: open-spoonacular-products-api
- collection_type: open
  name: spoonacular Ingredients Recipes API
  slug: open-spoonacular-recipes-api
- collection_type: open
  name: spoonacular Ingredients Wine API
  slug: open-spoonacular-wine-api
- collection_type: open
  name: spoonacular API
  slug: open-spoonacular
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ddsky/spoonacular-api-clients/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/ddsky/spoonacular-api-clients/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spoonacular/overview
- group: agent
  href: https://artifacts.apis.io/spoonacular/agentic-access/spoonacular-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spoonacular-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spoonacular/security/spoonacular-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spoonacular-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spoonacular/authentication/spoonacular-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spoonacular-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://spoonacular.com/food-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://spoonacular.com/food-api
- group: company
  title: ''
  type: Blog
  url: https://spoonacular.com/blog/feed/
- group: start
  title: ''
  type: Console
  url: https://spoonacular.com/food-api/console
- group: start
  title: ''
  type: Signup
  url: https://spoonacular.com/food-api/console#Dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://spoonacular.com/food-api/pricing
- group: build
  title: API Clients (22 languages)
  type: SDKs
  url: https://spoonacular.com/food-api/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ddsky
- group: build
  title: API Clients
  type: GitHubRepository
  url: https://github.com/ddsky/spoonacular-api-clients
- group: learn
  title: ''
  type: Tutorials
  url: https://github.com/ddsky/spoonacular-api-tutorials
- group: build
  title: Widgets
  type: CodeExamples
  url: https://github.com/ddsky/spoonacular-widgets
- group: build
  title: MCP Server
  type: Tools
  url: https://github.com/ddsky/spoonacular-mcp
- group: build
  title: MCP Server (npm)
  type: Tools
  url: https://www.npmjs.com/package/spoonacular-mcp
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/spoonacular/rules/spoonacular-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spoonacular-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spoonacular/vocabulary/spoonacular-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/spoonacular-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/spoonacular/json-ld/spoonacular-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spoonacular-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/spoonacular/plans/spoonacular-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spoonacular-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spoonacular/rate-limits/spoonacular-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spoonacular-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spoonacular/finops/spoonacular-finops.yml
  title: ''
  type: FinOps
  url: finops/spoonacular-finops.yml
created: '2026-05-28'
description: The Spoonacular Recipe and Food API provides programmatic access to thousands of recipes, thousands of ingredients, 800,000+ food products, and 100,000+ menu items, plus nutrition analysis, meal planning, wine pairing, and food classification. Authentication is via an API key sent in the x-api-key header.
examples:
- key_count: 4
  name: Spoonacular Comparable Product Example
  slug: spoonacular-comparable-product-example
- key_count: 3
  name: Spoonacular Ingredient Basics Example
  slug: spoonacular-ingredient-basics-example
- key_count: 17
  name: Spoonacular Ingredient Information Example
  slug: spoonacular-ingredient-information-example
- key_count: 12
  name: Spoonacular Menu Item Example
  slug: spoonacular-menu-item-example
- key_count: 24
  name: Spoonacular Product Information Example
  slug: spoonacular-product-information-example
- key_count: 35
  name: Spoonacular Recipe Information Example
  slug: spoonacular-recipe-information-example
- key_count: 8
  name: Spoonacular Search Result Example
  slug: spoonacular-search-result-example
- key_count: 7
  name: Spoonacular Taste Information Example
  slug: spoonacular-taste-information-example
features:
- description: Complex multi-filter search, search by ingredients or nutrients, full recipe information, similar/random recipes, autocomplete, and analyzed instructions.
  name: Recipe Search and Information
- description: Compute and visualize nutrition for recipes, ingredients, products, and menu items including macro- and micronutrient breakdowns.
  name: Nutrition Analysis
- description: Search ingredients, get information and substitutes, parse ingredient strings, compute conversions, and look up glycemic load.
  name: Ingredient Intelligence
- description: Search 800,000+ packaged food products by name or UPC, retrieve product information, compare products, and classify them.
  name: Grocery Products
- description: Search and retrieve 100,000+ restaurant menu items with nutrition and autocomplete.
  name: Menu Items
- description: Generate daily and weekly meal plans, build shopping lists, and manage meal plan templates.
  name: Meal Planning
- description: Recommend wine pairings for dishes and recipes and return wine descriptions and recommendations.
  name: Wine Pairing
- description: Classify food in images, search recipe videos, extract recipes from web pages, and return food jokes and trivia.
  name: Food Classification and Media
finops:
- has_sources: true
  method: derived
  name: Spoonacular Finops
  primary_unit: points/day
  service_category: ''
  slug: spoonacular-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spoonacular.png
integrations:
- description: Official spoonacular-mcp server exposes the API as MCP tools for AI assistants.
  name: Model Context Protocol
- description: Official multi-language client SDKs are generated from the OpenAPI 3 spec with OpenAPI Generator.
  name: OpenAPI Generator
- description: The Spoonacular API is also available through the RapidAPI marketplace.
  name: RapidAPI
json_schemas:
- name: ComparableProduct
  property_count: 4
  slug: spoonacular-comparable-product
- name: IngredientBasics
  property_count: 3
  slug: spoonacular-ingredient-basics
- name: IngredientInformation
  property_count: 17
  slug: spoonacular-ingredient-information
- name: MenuItem
  property_count: 12
  slug: spoonacular-menu-item
- name: ProductInformation
  property_count: 19
  slug: spoonacular-product-information
- name: RecipeInformation
  property_count: 38
  slug: spoonacular-recipe-information
- name: SearchResult
  property_count: 8
  slug: spoonacular-search-result
- name: TasteInformation
  property_count: 7
  slug: spoonacular-taste-information
json_structures:
- name: Spoonacular Comparable Product Structure
  property_count: 4
  slug: spoonacular-comparable-product-structure
- name: Spoonacular Ingredient Basics Structure
  property_count: 3
  slug: spoonacular-ingredient-basics-structure
- name: Spoonacular Ingredient Information Structure
  property_count: 17
  slug: spoonacular-ingredient-information-structure
- name: Spoonacular Menu Item Structure
  property_count: 12
  slug: spoonacular-menu-item-structure
- name: Spoonacular Product Information Structure
  property_count: 19
  slug: spoonacular-product-information-structure
- name: Spoonacular Recipe Information Structure
  property_count: 38
  slug: spoonacular-recipe-information-structure
- name: Spoonacular Search Result Structure
  property_count: 8
  slug: spoonacular-search-result-structure
- name: Spoonacular Taste Information Structure
  property_count: 7
  slug: spoonacular-taste-information-structure
jsonld:
- class_count: 8
  name: Spoonacular Context
  property_count: 102
  slug: spoonacular-context
layout: provider
modified: '2026-06-03'
name: Spoonacular
nav: Providers
network: true
overview: 'Spoonacular publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ingredients API, Meal Planning API, Menu Items API, and 4 more. Tagged areas include Restaurant, Food and Beverage, Recipes, Nutrition, and Meal Planning.


  The Spoonacular catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Spoonacular''s developer surface includes authentication, engineering blog, developer console, signup flow, pricing, code examples, tooling, and 19 more developer resources.'
plans:
- name: Spoonacular Plans Pricing
  plan_count: 6
  slug: spoonacular-plans-pricing
- name: Spoonacular Price Estimates
  plan_count: 0
  slug: spoonacular-price-estimates
random_paper: 21
rate_limits:
- limit_count: 6
  name: Spoonacular Rate Limits
  slug: spoonacular-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Spoonacular — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: spoonacular-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Spoonacular API Rules
  rule_count: 29
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 19
  slug: spoonacular-spectral-rules
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: base
      contribution: -5.82
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.05
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 81.5
    developer_ergonomics: 77.4
    discoverability: 73.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 51.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spoonacular/spoonacular-2026-06-20T194333.png
security:
- kind: authentication
  name: Spoonacular Authentication
  slug: spoonacular-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Spoonacular Domain Security
  slug: spoonacular-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: spoonacular
tags:
- Restaurant
- Food and Beverage
- Recipes
- Nutrition
- Meal Planning
- Public APIs
use_cases:
- description: Power consumer cooking apps with searchable recipes, step-by-step instructions, and ingredient-based discovery.
  name: Recipe and Cooking Apps
- description: Analyze meals and products for calories and nutrients to drive diet, fitness, and health applications.
  name: Diet and Nutrition Tracking
- description: Build shopping lists from meal plans and look up packaged products by name or UPC.
  name: Grocery and Shopping List Tools
- description: Expose recipe, nutrition, and meal-planning operations to LLM agents through the official MCP server.
  name: AI Cooking Assistants
website: https://spoonacular.com/food-api
---
