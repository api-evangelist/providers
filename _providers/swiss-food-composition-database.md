---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.webapp.prod.blv.foodcase-services.com/BLV_WebApp_WS
  baseurl_source: declared
  description: The data API from Swiss Food Composition Database — 13 operation(s) for data.
  name: Swiss Food Composition Database Data API
  phrasing_intents:
  - id: getValues
    intent: Get nutrient values for a food
    question: What values does a given food contain?
  - id: getLangualCodes
    intent: Get Langual codes for a food
    question: Which Langual codes apply to a food?
  - id: getCategories
    intent: List top-level food categories
    question: What are the top-level food categories?
  - id: getAllCategories
    intent: List all food categories
    question: Which categories are used in the food database?
  - id: getSubCategories
    intent: List subcategories of a top-level category
    question: What subcategories belong to a top-level food category?
  - id: getFoods
    intent: Search old food entries by criteria
    question: Can I find old food entries by name or component value?
  - id: getFoodDbIdByFoodId
    intent: Get a food's DBID from its foodId
    question: How do I get the database ID of a food from its foodId?
  - id: getFoodsTurbo
    intent: Search foods by component value
    question: How do I find foods with more than a set amount of a nutrient?
  phrasing_ops: 13
  slug: swiss-food-composition-database-data-api
- baseURL: https://api.webapp.prod.blv.foodcase-services.com/BLV_WebApp_WS
  baseurl_source: declared
  description: The stats API from Swiss Food Composition Database — 1 operation(s) for stats.
  name: Swiss Food Composition Database Stats API
  phrasing_intents:
  - id: genericCount
    intent: Count generic foods in the database
    question: How many generic food items are in the Swiss food composition database?
  phrasing_ops: 1
  slug: swiss-food-composition-database-stats-api
- baseURL: https://api.webapp.prod.blv.foodcase-services.com/BLV_WebApp_WS
  baseurl_source: declared
  description: The system API from Swiss Food Composition Database — 5 operation(s) for system.
  name: Swiss Food Composition Database System API
  phrasing_intents:
  - id: getComponents
    intent: List components used in the food database
    question: Which components are used in the Swiss food composition database?
  - id: getComponentSets
    intent: List component sets
    question: What component sets exist in the food database?
  - id: getUnits
    intent: List units used in the food database
    question: Which units are used for food composition values?
  - id: getComponentGroups
    intent: List component groups
    question: What component groups are defined in the food database?
  - id: getVersiondb
    intent: Get the food database version
    question: Which version of the Swiss food composition database is deployed?
  phrasing_ops: 5
  slug: swiss-food-composition-database-system-api
- baseURL: https://api.webapp.prod.blv.foodcase-services.com/BLV_WebApp_WS
  baseurl_source: declared
  description: The system configuration API from Swiss Food Composition Database — 1 operation(s) for system configuration.
  name: Swiss Food Composition Database system configuration API
  phrasing_intents:
  - id: reloadCache
    intent: Reload the application cache
    question: How do I force the application to reload its local database cache?
  phrasing_ops: 1
  slug: swiss-food-composition-database-system-configuration-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/swiss-food-composition-database/capabilities/swiss-food-composition-database-capability-edges.yml
  title: Swiss Food Composition Database Business Capability Map
  type: CapabilityMap
  url: capabilities/swiss-food-composition-database-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/swiss-food-composition-database/security/swiss-food-composition-database-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/swiss-food-composition-database-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swiss-food-composition-database/security/swiss-food-composition-database-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiss-food-composition-database-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://naehrwertdaten.ch
- group: docs
  title: ''
  type: Documentation
  url: https://naehrwertdaten.ch/en/downloads/
- group: docs
  title: ''
  type: APIReference
  url: https://api.webapp.prod.blv.foodcase-services.com/BLV_WebApp_WS
- group: operate
  title: ''
  type: Support
  url: https://naehrwertdaten.ch/en/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://naehrwertdaten.ch/en/legal-information/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://naehrwertdaten.ch/en/legal-information/
- group: operate
  title: ''
  type: ChangeLog
  url: https://naehrwertdaten.ch/en/versions-and-updates/
- group: agent
  href: https://artifacts.apis.io/swiss-food-composition-database/well-known/swiss-food-composition-database-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiss-food-composition-database-well-known.yml
- group: auth
  href: https://artifacts.apis.io/swiss-food-composition-database/well-known/swiss-food-composition-database-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/swiss-food-composition-database-security.txt
- group: agent
  href: https://artifacts.apis.io/swiss-food-composition-database/llms/swiss-food-composition-database-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiss-food-composition-database-llms.txt
- group: build
  href: https://artifacts.apis.io/swiss-food-composition-database/packages/swiss-food-composition-database-packages.yml
  title: ''
  type: Packages
  url: packages/swiss-food-composition-database-packages.yml
- group: design
  href: https://artifacts.apis.io/swiss-food-composition-database/conventions/swiss-food-composition-database-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swiss-food-composition-database-conventions.yml
- group: design
  href: https://artifacts.apis.io/swiss-food-composition-database/lifecycle/swiss-food-composition-database-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swiss-food-composition-database-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swiss-food-composition-database/conformance/swiss-food-composition-database-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swiss-food-composition-database-conformance.yml
- group: operate
  href: https://artifacts.apis.io/swiss-food-composition-database/changelog/swiss-food-composition-database-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swiss-food-composition-database-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/swiss-food-composition-database/plans/swiss-food-composition-database-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swiss-food-composition-database-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/swiss-food-composition-database/rate-limits/swiss-food-composition-database-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swiss-food-composition-database-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/swiss-food-composition-database/data-model/swiss-food-composition-database-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swiss-food-composition-database-data-model.yml
- group: agent
  href: https://artifacts.apis.io/swiss-food-composition-database/mcp/swiss-food-composition-database-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/swiss-food-composition-database-mcp.yml
- group: agent
  href: https://artifacts.apis.io/swiss-food-composition-database/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/swiss-food-composition-database/security/swiss-food-composition-database-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/swiss-food-composition-database-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/swiss-food-composition-database/authentication/swiss-food-composition-database-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swiss-food-composition-database-authentication.yml
- group: other
  href: https://artifacts.apis.io/swiss-food-composition-database/overlays/swiss-food-composition-database-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swiss-food-composition-database-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/swiss-food-composition-database/terms/swiss-food-composition-database-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/swiss-food-composition-database-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/swiss-food-composition-database/privacy/swiss-food-composition-database-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/swiss-food-composition-database-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/swiss-food-composition-database/data-license/swiss-food-composition-database-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/swiss-food-composition-database-data-license.yml
created: '2026-08-27'
description: The Swiss Food Composition Database is the official reference dataset on the nutrient composition of foods available in Switzerland, published by the Federal Food Safety and Veterinary Office (FSVO / BLV). Version 7.1 (1 July 2026) covers 1,246 mostly generic foods across 19 main categories and 106 subcategories, with macronutrients, water, alcohol and energy for nearly every food, plus vitamins, minerals, fatty acid groups and individual fatty acids for most. The data is published free of charge in German, French, Italian and English, for commercial as well as scientific use, subject to acknowledgement of the source. Alongside the Excel export and the public search application, the FSVO operates a documented, entirely unauthenticated JSON REST API on the FoodCASE platform, described by a served OpenAPI 3.0.1 document with 21 read-only operations covering food search, single-food retrieval, nutrient values and their sources, ingredients, LanguaL codes, the category tree, component/unit
  reference data and the current database version.
finops:
- has_sources: true
  method: derived
  name: Swiss Food Composition Database Finops
  primary_unit: ''
  service_category: ''
  slug: swiss-food-composition-database-finops
  template: true
image: https://naehrwertdaten.ch/wp-content/uploads/2018/04/favicon.png
layout: provider
modified: '2026-08-27'
name: Swiss Food Composition Database
nav: Providers
network: true
overview: 'Swiss Food Composition Database publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Data API, Stats API, System API, and 1 more. Tagged areas include Food, Nutrition, Food Composition, Health, and Open Data.


  The Swiss Food Composition Database catalog on APIs.io includes 1 Spectral governance ruleset.


  Swiss Food Composition Database''s developer surface includes documentation, API reference, support, changelog, authentication, and 24 more developer resources.'
plans:
- name: Swiss Food Composition Database Plans Pricing
  plan_count: 1
  slug: swiss-food-composition-database-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Swiss Food Composition Database Rate Limits
  slug: swiss-food-composition-database-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Swiss Food Composition Database API Rules
  rule_count: 34
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 6
  slug: swiss-food-composition-database-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.3
      score: 28.7
      weight: 0.15
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.07
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 40.3
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 40.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/swiss-food-composition-database/swiss-food-composition-database-2026-09-02T161420.png
security:
- kind: authentication
  name: Swiss Food Composition Database Authentication
  slug: swiss-food-composition-database-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Swiss Food Composition Database Domain Security
  slug: swiss-food-composition-database-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Swiss Food Composition Database Vulnerability Disclosure
  slug: swiss-food-composition-database-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: swiss-food-composition-find-foods-by-nutrient
  slug: swiss-food-composition-database-find-foods-by-nutrient
  url: https://artifacts.apis.io/swiss-food-composition-database/skills/swiss-food-composition-database-find-foods-by-nutrient.md
- name: swiss-food-composition-look-up-a-food
  slug: swiss-food-composition-database-look-up-a-food
  url: https://artifacts.apis.io/swiss-food-composition-database/skills/swiss-food-composition-database-look-up-a-food.md
- name: swiss-food-composition-trace-value-provenance
  slug: swiss-food-composition-database-trace-value-provenance
  url: https://artifacts.apis.io/swiss-food-composition-database/skills/swiss-food-composition-database-trace-value-provenance.md
slug: swiss-food-composition-database
tags:
- Food
- Nutrition
- Food Composition
- Health
- Open Data
- Government
- Switzerland
- Reference Data
- Public Sector
- Research
website: https://naehrwertdaten.ch
---
