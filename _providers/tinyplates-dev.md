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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: tinyplates-dev Agentic Access
  operation_count: 12
  slug: tinyplates-dev-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The health API from tinyplates-dev — 1 operation(s) for health.
  name: tinyplates-dev Health API
  phrasing_intents:
  - id: health.check
    intent: Check the API is running
    question: Is the Tiny Plates API up right now?
  phrasing_ops: 1
  slug: tinyplates-dev-health-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The ingredients API from tinyplates-dev — 2 operation(s) for ingredients.
  name: tinyplates-dev Ingredients API
  phrasing_intents:
  - id: ingredients.list
    intent: List ingredients in the recipe database
    question: What ingredients are in the recipe database, most used first?
  - id: ingredients.vocabularies
    intent: List ingredient vocabularies
    question: What cuisines, courses and diets can recipes be classified with?
  phrasing_ops: 2
  slug: tinyplates-dev-ingredients-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The pantry API from tinyplates-dev — 1 operation(s) for pantry.
  name: tinyplates-dev Pantry API
  phrasing_intents:
  - id: pantry.list
    intent: Rank recipes by how much of my pantry they use
    question: Which recipes can I make from what's in my pantry?
  phrasing_ops: 1
  slug: tinyplates-dev-pantry-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The popular API from tinyplates-dev — 1 operation(s) for popular.
  name: tinyplates-dev Popular API
  phrasing_intents:
  - id: popular.list
    intent: List the most popular recipes
    question: Which recipes are trending right now?
  phrasing_ops: 1
  slug: tinyplates-dev-popular-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The recipes API from tinyplates-dev — 2 operation(s) for recipes.
  name: tinyplates-dev Recipes API
  phrasing_intents:
  - id: recipes.list
    intent: Find recipes by cuisine, course or diet
    question: How do I find recipes from a particular cuisine?
  - id: recipes.byId
    intent: Get a recipe by id
    question: How do I look up one recipe by its id?
  phrasing_ops: 2
  slug: tinyplates-dev-recipes-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The root API from tinyplates-dev — 1 operation(s) for root.
  name: tinyplates-dev Root API
  phrasing_intents:
  - id: root.index
    intent: Read the API root index
    question: What does this API do and where is its documentation?
  phrasing_ops: 1
  slug: tinyplates-dev-root-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The search API from tinyplates-dev — 1 operation(s) for search.
  name: tinyplates-dev Search API
  phrasing_intents:
  - id: search.search
    intent: Search recipes by name, ingredients or description
    question: Can I search recipes by ingredient instead of name?
  phrasing_ops: 1
  slug: tinyplates-dev-search-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The shoppingList API from tinyplates-dev — 1 operation(s) for shoppinglist.
  name: tinyplates-dev Shopping List API
  phrasing_intents:
  - id: shoppingList.build
    intent: Build a consolidated shopping list from recipes
    question: Can I combine several recipes into one shopping list grouped by aisle?
  phrasing_ops: 1
  slug: tinyplates-dev-shoppinglist-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The status API from tinyplates-dev — 1 operation(s) for status.
  name: tinyplates-dev Status API
  phrasing_intents:
  - id: status.read
    intent: Check the recipe data status
    question: How many recipes and sites does the API cover?
  phrasing_ops: 1
  slug: tinyplates-dev-status-api
- baseURL: https://api.tinyplates.dev
  baseurl_source: declared
  description: The substitutions API from tinyplates-dev — 1 operation(s) for substitutions.
  name: tinyplates-dev Substitutions API
  phrasing_intents:
  - id: substitutions.list
    intent: Find ingredient substitutes
    question: What can I use instead of an ingredient in a recipe?
  phrasing_ops: 1
  slug: tinyplates-dev-substitutions-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/tinyplates-dev/capabilities/tinyplates-dev-capability-edges.yml
  title: tinyplates-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/tinyplates-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tinyplates-dev/agentic-access/tinyplates-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tinyplates-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tinyplates-dev/rate-limits/tinyplates-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tinyplates-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tinyplates-dev/plans/tinyplates-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tinyplates-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/rules/tinyplates-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/tinyplates-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/json-ld/tinyplates-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tinyplates-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/vocabulary/tinyplates-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinyplates-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tinyplates-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/data-model/tinyplates-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinyplates-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tinyplates-dev/changelog/tinyplates-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tinyplates-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tinyplates-dev/authentication/tinyplates-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinyplates-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/lifecycle/tinyplates-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tinyplates-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/errors/tinyplates-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tinyplates-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tinyplates-dev/conformance/tinyplates-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinyplates-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tinyplates-dev/llms/tinyplates-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinyplates-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/tinyplates-dev/well-known/tinyplates-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tinyplates-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/tinyplates-dev/hosts/tinyplates-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tinyplates-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/tinyplates-dev/vendors/tinyplates-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tinyplates-dev-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tinyplates.dev${path}?${new
- group: auth
  href: https://artifacts.apis.io/tinyplates-dev/security/tinyplates-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinyplates-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tinyplates.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://www.tinyplates.dev/docs/api/search-recipes
- group: company
  title: ''
  type: Blog
  url: https://www.tinyplates.dev/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tinyplates.dev/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://www.tinyplates.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tinyplates.dev/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Artmann
- group: start
  title: ''
  type: Login
  url: https://www.tinyplates.dev/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tinyplates.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tinyplates.dev/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.tinyplates.dev/sign-up
- group: operate
  title: ''
  type: StatusPage
  url: https://www.tinyplates.dev/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tinyplates.dev/terms
- group: commercial
  href: https://artifacts.apis.io/tinyplates-dev/terms/tinyplates-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tinyplates-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tinyplates-dev/privacy/tinyplates-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tinyplates-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tinyplates-dev/eligibility/tinyplates-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tinyplates-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tinyplates-dev/ai-preferences/tinyplates-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tinyplates-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tinyplates-dev/data-license/tinyplates-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tinyplates-dev-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.tinyplates.dev/openapi.json
  - status: 401
    url: https://api.tinyplates.dev/mcp
  - status: 200
    url: https://tinyplates.dev/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Tiny Plates provides a free recipe API that transforms recipes from across the web into structured, consistent data. Developers can use semantic search, ingredient parsing, and step-by-step cooking instructions to build apps and agents. The service offers tiered pricing, comprehensive documentation, and open-source SDKs.
finops:
- has_sources: true
  method: derived
  name: tinyplates-dev Finops
  primary_unit: ''
  service_category: ''
  slug: tinyplates-dev-finops
  template: true
image: https://www.tinyplates.dev/og.png
json_schemas:
- name: Date
  property_count: 0
  slug: tinyplates-dev-date
- name: Ingredient
  property_count: 4
  slug: tinyplates-dev-ingredient
- name: NutritionTotals
  property_count: 4
  slug: tinyplates-dev-nutrition-totals
- name: PageStatusCounts
  property_count: 6
  slug: tinyplates-dev-page-status-counts
- name: PantryRecipe
  property_count: 30
  slug: tinyplates-dev-pantry-recipe
- name: PopularRecipe
  property_count: 27
  slug: tinyplates-dev-popular-recipe
- name: Recipe
  property_count: 26
  slug: tinyplates-dev-recipe
- name: RegulatedAllergenFeature
  property_count: 0
  slug: tinyplates-dev-regulated-allergen-feature
- name: SearchResult
  property_count: 27
  slug: tinyplates-dev-search-result
- name: ShoppingItem
  property_count: 7
  slug: tinyplates-dev-shopping-item
- name: Substitution
  property_count: 4
  slug: tinyplates-dev-substitution
jsonld:
- class_count: 45
  name: Tinyplates Dev Context
  property_count: 132
  slug: tinyplates-dev-context
layout: provider
modified: '2026-10-31'
name: tinyplates-dev
nav: Providers
network: true
overview: 'tinyplates-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Health API, Ingredients API, Pantry API, and 7 more. Tagged areas include Food, Recipes, Search, and Developers.


  The tinyplates-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tinyplates-dev''s developer surface includes changelog, authentication, API reference, engineering blog, documentation, getting-started guide, pricing, and 31 more developer resources.'
plans:
- name: tinyplates-dev Plans Pricing
  plan_count: 3
  slug: tinyplates-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: tinyplates-dev Rate Limits
  slug: tinyplates-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: tinyplates-dev API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 2
  slug: tinyplates-dev-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 60.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.13
  coverage:
    artifact_dirs: 41
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tinyplates-dev/tinyplates-dev-2026-11-03T144816.png
security:
- kind: authentication
  name: tinyplates-dev Authentication
  slug: tinyplates-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tinyplates-dev Domain Security
  slug: tinyplates-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: tinyplates-dev-all
  slug: tinyplates-dev-all
  url: https://artifacts.apis.io/tinyplates-dev/skills/tinyplates-dev-all.md
slug: tinyplates-dev
tags:
- Food
- Recipes
- Search
- Developers
website: https://tinyplates.dev/
---
