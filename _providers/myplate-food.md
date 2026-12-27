---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MyPlate Agentic Access
  operation_count: 24
  slug: myplate-food-agentic-access
  summary_line: 24 operations
api_count: 1
apis:
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: BMI, body fat, and ratio-based body-composition calculators.
  name: MyPlate Body metrics API
  slug: myplate-food-body-metrics-api
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: BMR, TDEE, calorie deficits, macronutrient splits, protein and ideal weight.
  name: MyPlate Energy & macros API
  slug: myplate-food-energy-macros-api
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: Water intake, one-rep max, GLP-1 protein, DGE/ÖGE energy, and the full DRI table.
  name: MyPlate Guideline tools API
  slug: myplate-food-guideline-tools-api
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: API index and this OpenAPI description.
  name: MyPlate Meta API
  slug: myplate-food-meta-api
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: The USDA MyPlate food-group plan at your estimated calorie level.
  name: MyPlate MyPlate plan API
  slug: myplate-food-myplate-plan-api
- baseURL: https://myplate.food/api/v1
  baseurl_source: declared
  description: Search and fetch the public-domain USDA MyPlate Kitchen recipe collection.
  name: MyPlate Recipes API
  slug: myplate-food-recipes-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/myplate-food/capabilities/myplate-food-capability-edges.yml
  title: MyPlate Business Capability Map
  type: CapabilityMap
  url: capabilities/myplate-food-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myplate-food/agentic-access/myplate-food-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myplate-food-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/myplate-food/rules/myplate-food-rules.yml
  title: ''
  type: Spectral
  url: rules/myplate-food-rules.yml
- group: design
  href: https://artifacts.apis.io/myplate-food/json-ld/myplate-food-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myplate-food-context.jsonld
- group: design
  href: https://artifacts.apis.io/myplate-food/vocabulary/myplate-food-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myplate-food-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myplate-food/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myplate-food/data-model/myplate-food-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myplate-food-data-model.yml
- group: design
  href: https://artifacts.apis.io/myplate-food/errors/myplate-food-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myplate-food-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myplate-food/conformance/myplate-food-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myplate-food-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myplate-food/llms/myplate-food-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myplate-food-llms.txt
- group: other
  href: https://artifacts.apis.io/myplate-food/hosts/myplate-food-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myplate-food-hosts.yml
- group: other
  href: https://artifacts.apis.io/myplate-food/vendors/myplate-food-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myplate-food-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myplate.food/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myplate.food/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://myplate.food/press
- group: start
  title: ''
  type: Login
  url: https://myplate.food/auth/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://myplate.food/whats-new
- group: auth
  href: https://artifacts.apis.io/myplate-food/security/myplate-food-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myplate-food-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myplate.food/
- group: docs
  title: ''
  type: APIReference
  url: https://myplate.food/api
- group: start
  title: ''
  type: GettingStarted
  url: https://myplate.food/calculator
- group: operate
  title: ''
  type: Support
  url: https://myplate.food/supporters
created: '2026-11-18'
description: MyPlate is an independent service preserving the USDA MyPlate dietary guidance after the official MyPlate.gov site was retired in January 2026. It offers a free MyPlate Plan calculator based on the USDA Dietary Guidelines for Americans (2020‑2025) and provides access to over 1,072 preserved MyPlate Kitchen recipes. The platform includes tools such as calorie, macro, and BMI calculators, as well as extensive nutrition education resources.
image: https://myplate.food/images/myplate-search-thumbnail.jpg
json_schemas:
- name: CitedResult
  property_count: 5
  slug: myplate-food-cited-result
jsonld:
- class_count: 2
  name: Myplate Food Context
  property_count: 7
  slug: myplate-food-context
layout: provider
modified: '2026-11-18'
name: MyPlate
nav: Providers
network: true
overview: 'MyPlate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Body metrics API, Energy & macros API, Guideline tools API, and 3 more. Tagged areas include Food, Nutrition, USDA, Calculator, and Recipes.


  The MyPlate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MyPlate''s developer surface includes changelog, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: MyPlate API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 9
  slug: myplate-food-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 40.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.08
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 46.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 62.1
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: MyPlate Domain Security
  slug: myplate-food-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: nutrition
  slug: myplate-food-nutrition
  url: https://artifacts.apis.io/myplate-food/skills/myplate-food-nutrition.md
slug: myplate-food
tags:
- Food
- Nutrition
- USDA
- Calculator
- Recipes
website: https://myplate.food/
---
