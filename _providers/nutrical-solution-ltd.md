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
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Nutrical Solution Agentic Access
  operation_count: 21
  slug: nutrical-solution-ltd-agentic-access
  summary_line: 21 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  description: Provision entities that own recipes and receive a client access token.
  name: Nutrical Solution Ltd Entity API
  slug: nutrical-solution-ltd-entity-api
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  description: Search the NutriCal ingredient database (USDA + NutriCal sources).
  name: Nutrical Solution Ltd Ingredients API
  slug: nutrical-solution-ltd-ingredients-api
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  description: Manage meal plans and meal-plan customers.
  name: Nutrical Solution Ltd Meal Plans API
  slug: nutrical-solution-ltd-meal-plans-api
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  conformant_ops: 2
  description: Public nutrient and allergen reference data.
  name: Nutrical Solution Ltd Metadata API
  slug: nutrical-solution-ltd-metadata-api
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  description: Manage recipe categories and sub-categories.
  name: Nutrical Solution Ltd Recipe Categories API
  slug: nutrical-solution-ltd-recipe-categories-api
- baseURL: https://api.nutrical.co
  baseurl_source: declared
  description: Create, read, update, and delete recipes with nutrition analysis.
  name: Nutrical Solution Ltd Recipes API
  slug: nutrical-solution-ltd-recipes-api
artifact_total: 18
collections:
- collection_type: open
  name: NutriCal Food & Nutrition Entity API
  slug: open-nutrical-solution-ltd-entity-api
- collection_type: open
  name: NutriCal Food & Nutrition Entity Ingredients API
  slug: open-nutrical-solution-ltd-ingredients-api
- collection_type: open
  name: NutriCal Food & Nutrition Entity Meal Plans API
  slug: open-nutrical-solution-ltd-meal-plans-api
- collection_type: open
  name: NutriCal Food & Nutrition Entity Metadata API
  slug: open-nutrical-solution-ltd-metadata-api
- collection_type: open
  name: NutriCal Food & Nutrition Entity Recipe Categories API
  slug: open-nutrical-solution-ltd-recipe-categories-api
- collection_type: open
  name: NutriCal Food & Nutrition Entity Recipes API
  slug: open-nutrical-solution-ltd-recipes-api
common:
- group: auth
  href: https://artifacts.apis.io/nutrical-solution-ltd/security/nutrical-solution-ltd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nutrical-solution-ltd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nutrical-solution-ltd/authentication/nutrical-solution-ltd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nutrical-solution-ltd-authentication.yml
- group: agent
  href: https://artifacts.apis.io/nutrical-solution-ltd/agentic-access/nutrical-solution-ltd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nutrical-solution-ltd-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/nutrical-solution-ltd/openapi/_original/nutrical-solution-ltd-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/nutrical-solution-ltd-openapi.yml
- group: agent
  href: https://artifacts.apis.io/nutrical-solution-ltd/llms/nutrical-solution-ltd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nutrical-solution-ltd-llms.txt
- group: agent
  href: https://artifacts.apis.io/nutrical-solution-ltd/well-known/nutrical-solution-ltd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nutrical-solution-ltd-well-known.yml
- group: design
  href: https://artifacts.apis.io/nutrical-solution-ltd/conventions/nutrical-solution-ltd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nutrical-solution-ltd-conventions.yml
- group: design
  href: https://artifacts.apis.io/nutrical-solution-ltd/errors/nutrical-solution-ltd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nutrical-solution-ltd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nutrical-solution-ltd/lifecycle/nutrical-solution-ltd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nutrical-solution-ltd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nutrical-solution-ltd/conformance/nutrical-solution-ltd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nutrical-solution-ltd-conformance.yml
- group: design
  href: https://artifacts.apis.io/nutrical-solution-ltd/data-model/nutrical-solution-ltd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nutrical-solution-ltd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nutrical-solution-ltd/mcp/nutrical-solution-ltd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nutrical-solution-ltd-mcp.yml
- group: start
  href: https://artifacts.apis.io/nutrical-solution-ltd/sandbox/nutrical-solution-ltd-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/nutrical-solution-ltd-sandbox.yml
- group: other
  href: https://artifacts.apis.io/nutrical-solution-ltd/overlays/nutrical-solution-ltd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nutrical-solution-ltd-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nutrical-solution-ltd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nutrical.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nutrical.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nutrical.co
- group: company
  title: ''
  type: Blog
  url: https://www.nutrical.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nutrical.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.nutrical.co
- group: start
  title: ''
  type: Login
  url: https://app.nutrical.co
- group: operate
  title: ''
  type: Support
  url: https://www.nutrical.co/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nutrical.co/terms-of-sales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nutrical.co/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nutrical-co/
- group: company
  title: ''
  type: Website
  url: https://www.nutrical.co
- group: commercial
  href: https://artifacts.apis.io/nutrical-solution-ltd/terms/nutrical-solution-ltd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nutrical-solution-ltd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nutrical-solution-ltd/privacy/nutrical-solution-ltd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nutrical-solution-ltd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nutrical-solution-ltd/eligibility/nutrical-solution-ltd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nutrical-solution-ltd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nutrical-solution-ltd/data-license/nutrical-solution-ltd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nutrical-solution-ltd-data-license.yml
created: '2026-07-17'
description: NutriCal (Nutrical Solution Ltd) is the GCC's food nutrition and intelligence platform, offering the region's first Saudi FDA / GCC-compliant food-label and calorie-analysis software. Its SaaS lets restaurants, cafes, hotels, food manufacturers, bakeries, catering companies, nutrition centres, and meal-plan businesses register products, generate bilingual (English/Arabic) nutrition and ingredient labels, manage and cost recipes, run nutrition analysis, and build customer meal plans against an ingredient database of 40,000+ foods sourced from USDA data and NutriCal's proprietary local database. NutriCal also exposes a Food & Nutrition API so apps, programs, and websites can search ingredients, create and analyze recipes, manage recipe categories, build meal plans, and read nutrient and allergen metadata. Backed by 500 Global.
image: https://www.nutrical.co/common/OpenGraph.png
layout: provider
modified: '2026-07-20'
name: Nutrical Solution
nav: Providers
network: true
overview: 'Nutrical Solution publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ltd Entity API, Ltd Ingredients API, Ltd Meal Plans API, and 3 more. Tagged areas include Company, Food, Nutrition, Health, and Recipes.


  The Nutrical Solution catalog on APIs.io includes 1 Spectral governance ruleset.


  Nutrical Solution''s developer surface includes authentication, sandbox, documentation, API reference, engineering blog, pricing, signup flow, and 24 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nutrical Solution API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 4
  slug: nutrical-solution-ltd-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.11
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 18.5
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nutrical-solution-ltd/nutrical-solution-ltd-2026-08-07T185800.png
security:
- kind: authentication
  name: Nutrical Solution Authentication
  slug: nutrical-solution-ltd-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Nutrical Solution Domain Security
  slug: nutrical-solution-ltd-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Analyze a recipe's nutrition with NutriCal
  slug: nutrical-solution-ltd-analyze-recipe
  url: https://artifacts.apis.io/nutrical-solution-ltd/skills/nutrical-solution-ltd-analyze-recipe.md
- name: Build a customer meal plan with NutriCal
  slug: nutrical-solution-ltd-build-meal-plan
  url: https://artifacts.apis.io/nutrical-solution-ltd/skills/nutrical-solution-ltd-build-meal-plan.md
slug: nutrical-solution-ltd
tags:
- Company
- Food
- Nutrition
- Health
- Recipes
- Meal Plans
- Food Labeling
- Compliance
- Restaurant
- GCC
website: https://www.nutrical.co
---
