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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Your Move Agentic Access
  operation_count: 27
  slug: ymove-app-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Usage and account management
  name: Your Move Account API
  slug: ymove-app-account-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Browse and search exercise videos. Video URLs are pre-signed and expire after 48 hours.
  name: Your Move Exercises API
  slug: ymove-app-exercises-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: AI-powered exercise form analysis from video
  name: Your Move Form Analysis API
  slug: ymove-app-form-analysis-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Generate personalized meal plans
  name: Your Move Meal Plans API
  slug: ymove-app-meal-plans-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Search foods, get nutrition data, barcode lookup, and AI food logging
  name: Your Move Nutrition API
  slug: ymove-app-nutrition-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Generate multi-week training programs
  name: Your Move Programs API
  slug: ymove-app-programs-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Search recipes by diet, cuisine, and macros
  name: Your Move Recipes API
  slug: ymove-app-recipes-api
- baseURL: https://exercise-api.ymove.app/api/v2
  baseurl_source: declared
  description: Generate structured workouts
  name: Your Move Workouts API
  slug: ymove-app-workouts-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/ymove-app/capabilities/ymove-app-capability-edges.yml
  title: Your Move Business Capability Map
  type: CapabilityMap
  url: capabilities/ymove-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ymove-app/agentic-access/ymove-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ymove-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ymove-app/plans/ymove-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ymove-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ymove-app/rules/ymove-app-rules.yml
  title: ''
  type: Spectral
  url: rules/ymove-app-rules.yml
- group: design
  href: https://artifacts.apis.io/ymove-app/json-ld/ymove-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ymove-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/ymove-app/vocabulary/ymove-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ymove-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ymove-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ymove-app/data-model/ymove-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ymove-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/ymove-app/errors/ymove-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ymove-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ymove-app/conformance/ymove-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ymove-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ymove-app/llms/ymove-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ymove-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/ymove-app/well-known/ymove-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ymove-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/ymove-app/hosts/ymove-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ymove-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/ymove-app/vendors/ymove-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ymove-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ymove.app/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://ymove.app/exercise-api/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ymove.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ymove.app/exercise-api/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ymove.app/
- group: auth
  href: https://artifacts.apis.io/ymove-app/authentication/ymove-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ymove-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ymove-app/security/ymove-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ymove-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ymove.app/
created: '2026-11-28'
description: Your Move (ymove) provides a fitness video, app and API platform offering Exercise, Nutrition, Workout, Recipe and Food Barcode APIs. Developers can integrate over 2,200 exercise videos, a 3M+ food database, and thousands of recipes into apps, white‑label fitness solutions, or personal trainer tools. Plans start at $19/month with trial access, and the platform includes documentation, SDKs, and a developer portal for easy onboarding.
image: https://ymove.app/og/exercise-api.jpg
json_schemas:
- name: Exercise
  property_count: 22
  slug: ymove-app-exercise
- name: Food
  property_count: 22
  slug: ymove-app-food
- name: GlycemicAnalysisResult
  property_count: 2
  slug: ymove-app-glycemic-analysis-result
- name: MealPlan
  property_count: 9
  slug: ymove-app-meal-plan
- name: Usage
  property_count: 14
  slug: ymove-app-usage
- name: Workout
  property_count: 11
  slug: ymove-app-workout
jsonld:
- class_count: 26
  name: Ymove App Context
  property_count: 128
  slug: ymove-app-context
layout: provider
modified: '2026-11-28'
name: Your Move
nav: Providers
network: true
overview: 'Your Move publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Exercises API, Form Analysis API, and 5 more. Tagged areas include Fitness, Video, Nutrition, and White Label.


  The Your Move catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Your Move''s developer surface includes signup flow, pricing, documentation, authentication, and 18 more developer resources.'
plans:
- name: Your Move Plans Pricing
  plan_count: 5
  slug: ymove-app-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Your Move API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: ymove-app-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 22.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Your Move Authentication
  slug: ymove-app-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Your Move Domain Security
  slug: ymove-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: ymove-app-check-usage-and-upgrade
  slug: ymove-app-check-usage-and-upgrade
  url: https://artifacts.apis.io/ymove-app/skills/ymove-app-check-usage-and-upgrade.md
- name: ymove-app-log-food-from-text
  slug: ymove-app-log-food-from-text
  url: https://artifacts.apis.io/ymove-app/skills/ymove-app-log-food-from-text.md
slug: ymove-app
tags:
- Fitness
- Video
- Nutrition
- White Label
website: https://ymove.app/
---
