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
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 21.3
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: ingredientsByIDImage
    intent: Get a recipe's ingredient list as an image
    question: Can I get a visual ingredient list for a recipe as a PNG?
  - id: visualizeIngredients
    intent: Visualize a recipe's ingredients
    question: Can I turn a recipe's ingredient list into a grid or list view?
  - id: getIngredientInformation
    intent: Get information about an ingredient
    question: Where is a given ingredient usually sold in the supermarket?
  - id: computeIngredientAmount
    intent: Compute how much of an ingredient you need
    question: How much pineapple do I need to eat to get 10 grams of protein?
  - id: autocompleteIngredientSearch
    intent: Autocomplete an ingredient search
    question: What ingredients match the word 'chicken' as I type?
  - id: ingredientSearch
    intent: Search for whole foods
    question: Which fruits, vegetables and grains match my search?
  - id: getIngredientSubstitutes
    intent: Find substitutes for an ingredient
    question: What can I use instead of butter in a recipe?
  - id: getIngredientSubstitutesByID
    intent: Find substitutes for an ingredient by ID
    question: Can I get ingredient substitutes using an ingredient ID?
  phrasing_ops: 9
  slug: spoonacular-ingredients-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Meal Planning API from Spoonacular — 12 operation(s) for meal planning.
  name: Spoonacular Meal Planning API
  phrasing_intents:
  - id: generateMealPlan
    intent: Generate a meal plan for a week
    question: Can I generate a meal plan that fits a specific calorie target?
  - id: getMealPlanWeek
    intent: Get a user's meal plan for a week
    question: Can I retrieve a meal plan for a whole week?
  - id: clearMealPlanDay
    intent: Clear a meal plan day
    question: How do I clear all planned meals for one day?
  - id: addToMealPlan
    intent: Add a meal to a user's meal plan
    question: How do I add a recipe to a meal slot on a specific day?
  - id: deleteFromMealPlan
    intent: Remove a meal from a user's meal plan
    question: How do I remove a planned meal from a user's meal plan?
  - id: getMealPlanTemplates
    intent: List a user's meal plan templates
    question: What meal plan templates have I saved?
  - id: addMealPlanTemplate
    intent: Save a meal plan template
    question: How do I save a meal plan as a template?
  - id: getMealPlanTemplate
    intent: Get a meal plan template
    question: What meals are in one of my saved meal plan templates?
  phrasing_ops: 14
  slug: spoonacular-meal-planning-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Menu Items API from Spoonacular — 8 operation(s) for menu items.
  name: Spoonacular Menu Items API
  phrasing_intents:
  - id: autocompleteMenuItemSearch
    intent: Suggest menu items from a partial name
    question: What menu items match a partial name like 'Big Mac'?
  - id: searchMenuItems
    intent: Search menu items by name and nutrition
    question: Can I find a menu item by name and filter it by calories or protein?
  - id: getMenuItemInformation
    intent: Get full information about a menu item
    question: What are the full details of a menu item by its ID?
  - id: visualizeMenuItemNutritionByID
    intent: Render a menu item's nutrition as HTML
    question: Can I get a styled HTML page showing a menu item's nutrition?
  - id: menuItemNutritionByIDImage
    intent: Get a menu item's nutrition as an image
    question: Can I download a nutrition facts image for a menu item?
  - id: menuItemNutritionLabelWidget
    intent: Render a menu item's nutrition label as HTML
    question: Can I get a printable HTML nutrition label for a menu item?
  - id: menuItemNutritionLabelImage
    intent: Get a menu item's nutrition label as an image
    question: Can I download a nutrition label image for a menu item?
  - id: searchRestaurants
    intent: Find restaurants by location and cuisine
    question: Which restaurants near me serve a particular cuisine?
  phrasing_ops: 8
  slug: spoonacular-menu-items-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Misc API from Spoonacular — 11 operation(s) for misc.
  name: Spoonacular Misc API
  phrasing_intents:
  - id: searchCustomFoods
    intent: Search a user's custom foods
    question: How do I find the custom foods I've saved in my account?
  - id: imageClassificationByURL
    intent: Classify a food image
    question: Can I tell what food is in a picture with Spoonacular?
  - id: imageAnalysisByURL
    intent: Analyze a food image
    question: Can I upload a photo of a meal and get its recipe and nutrition?
  - id: detectFoodInText
    intent: Find food mentions in text
    question: Can I pull out every food mention from a recipe or article?
  - id: searchSiteContent
    intent: Search the site's content
    question: How do I search spoonacular for recipes and articles with a partial query?
  - id: searchAllFood
    intent: Search recipes, products, menu items and videos
    question: Can I search recipes, grocery products and menu items in one call?
  - id: searchFoodVideos
    intent: Search food and recipe videos
    question: Can I find recipe videos in a specific cuisine or diet?
  - id: getARandomFoodJoke
    intent: Get a random adult food joke
    question: Can I get a funny food joke for a chatbot?
  phrasing_ops: 11
  slug: spoonacular-misc-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Products API from Spoonacular — 11 operation(s) for products.
  name: Spoonacular Products API
  phrasing_intents:
  - id: searchGroceryProducts
    intent: Search packaged grocery products
    question: Is there a frozen pizza with under 300 calories and less than 20g of fat?
  - id: searchGroceryProductsByUPC
    intent: Get a packaged product by UPC
    question: What does a product with this UPC actually contain?
  - id: getProductInformation
    intent: Get full information about a packaged product
    question: What are the ingredients and nutrition facts for a packaged product?
  - id: getComparableProducts
    intent: Find products similar to one
    question: What else is similar to a product I already have?
  - id: autocompleteProductSearch
    intent: Suggest grocery products as I type
    question: Can I get grocery product suggestions while typing a partial name?
  - id: visualizeProductNutritionByID
    intent: Render a product's nutrition as HTML
    question: Can I see a product's nutrition facts rendered as HTML with CSS?
  - id: productNutritionByIDImage
    intent: Render a product's nutrition as an image
    question: Can I get a product's nutrition facts as a PNG image?
  - id: productNutritionLabelWidget
    intent: Render a product's nutrition label as HTML
    question: Can I get a product's nutrition label as an HTML widget?
  phrasing_ops: 11
  slug: spoonacular-products-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Recipes API from Spoonacular — 42 operation(s) for recipes.
  name: Spoonacular Recipes API
  phrasing_intents:
  - id: searchRecipes
    intent: Search recipes with advanced filters
    question: How do I find recipes that fit a specific diet or cuisine?
  - id: searchRecipesByIngredients
    intent: Find recipes for ingredients on hand
    question: What can I cook with the ingredients in my pantry?
  - id: searchRecipesByNutrients
    intent: Find recipes within nutrient limits
    question: Can I find recipes that keep my protein under a certain amount?
  - id: getRecipeInformation
    intent: Get full information about one recipe
    question: Where can I see the ingredients, nutrition and allergens for a recipe?
  - id: getRecipeInformationBulk
    intent: Get information for many recipes at once
    question: Can I fetch nutrition and ingredients for a list of recipes in one call?
  - id: getSimilarRecipes
    intent: Find recipes similar to one
    question: What other recipes are similar to the one I like?
  - id: getRandomRecipes
    intent: Get random recipes
    question: Can I get a random recipe that fits a diet or cuisine?
  - id: autocompleteRecipeSearch
    intent: Autocomplete a recipe search
    question: How do I autocomplete a partial recipe name?
  phrasing_ops: 42
  slug: spoonacular-recipes-api
- baseURL: https://api.spoonacular.com
  baseurl_source: declared
  description: The Wine API from Spoonacular — 4 operation(s) for wine.
  name: Spoonacular Wine API
  phrasing_intents:
  - id: getDishPairingForWine
    intent: Suggest a dish to pair with a wine
    question: What dish goes well with a merlot?
  - id: getWinePairing
    intent: Suggest a wine for a food
    question: What wine pairs with salmon?
  - id: getWineDescription
    intent: Describe a wine
    question: What does malbec taste like?
  - id: getWineRecommendation
    intent: Recommend a specific wine product
    question: Which merlot is recommended under $50?
  phrasing_ops: 4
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
  title: MIT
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
random_paper: 31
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
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: -5.79
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.8
  coverage:
    artifact_dirs: 26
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
    developer_ergonomics: 75.6
    discoverability: 73.2
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 50.8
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
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
