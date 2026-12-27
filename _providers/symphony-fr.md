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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Symphony Agentic Access
  operation_count: 9
  slug: symphony-fr-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: /api/v2
  baseurl_source: spec
  description: The Baskets API from Symphony — 2 operation(s) for baskets.
  name: Symphony Baskets API
  slug: symphony-fr-baskets-api
- baseURL: /api/v2
  baseurl_source: spec
  description: The Ingredients API from Symphony — 1 operation(s) for ingredients.
  name: Symphony Ingredients API
  slug: symphony-fr-ingredients-api
- baseURL: /api/v2
  baseurl_source: spec
  description: The Recipes API from Symphony — 3 operation(s) for recipes.
  name: Symphony Recipes API
  slug: symphony-fr-recipes-api
- baseURL: /api/v2
  baseurl_source: spec
  description: The Users API from Symphony — 1 operation(s) for users.
  name: Symphony Users API
  slug: symphony-fr-users-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/symphony-fr/capabilities/symphony-fr-capability-edges.yml
  title: Symphony Business Capability Map
  type: CapabilityMap
  url: capabilities/symphony-fr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/symphony-fr/agentic-access/symphony-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/symphony-fr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/symphony-fr/rules/symphony-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/symphony-fr-rules.yml
- group: design
  href: https://artifacts.apis.io/symphony-fr/json-ld/symphony-fr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/symphony-fr-context.jsonld
- group: design
  href: https://artifacts.apis.io/symphony-fr/vocabulary/symphony-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/symphony-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/symphony-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/symphony-fr/data-model/symphony-fr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/symphony-fr-data-model.yml
- group: design
  href: https://artifacts.apis.io/symphony-fr/errors/symphony-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/symphony-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/symphony-fr/conformance/symphony-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/symphony-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/symphony-fr/well-known/symphony-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/symphony-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/symphony-fr/hosts/symphony-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/symphony-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/symphony-fr/vendors/symphony-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/symphony-fr-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://symphony.fr/login
- group: auth
  href: https://artifacts.apis.io/symphony-fr/authentication/symphony-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/symphony-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/symphony-fr/security/symphony-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symphony-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://symphony.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://symphony.fr/en
- group: start
  title: ''
  type: GettingStarted
  url: https://symphony.fr/en/how-it-works
- group: commercial
  title: ''
  type: TermsOfService
  url: https://symphony.fr/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://symphony.fr/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://symphony.fr/en/contact
created: '2026-11-26'
description: Symphony provides personalized, chef‑crafted meals delivered to customers in France. Founded in 2019 by two engineers, the service uses nutrition algorithms and AI to tailor menus to individual dietary preferences, goals, and constraints. Meals cost between €4 and €11, include delivery, and are sourced primarily from French producers. The company emphasizes quality, additive‑free ingredients, and a subscription‑free model, catering to entrepreneurs, athletes, and office teams.
image: https://symphony.fr/images/landing/og-image.jpg
json_schemas:
- name: AddedMealWithWarnings
  property_count: 15
  slug: symphony-fr-added-meal-with-warnings
- name: Basket
  property_count: 5
  slug: symphony-fr-basket
- name: Ingredient
  property_count: 9
  slug: symphony-fr-ingredient
- name: Meal
  property_count: 14
  slug: symphony-fr-meal
- name: NewRecipe
  property_count: 4
  slug: symphony-fr-new-recipe
- name: Recipe
  property_count: 9
  slug: symphony-fr-recipe
jsonld:
- class_count: 13
  name: Symphony Fr Context
  property_count: 81
  slug: symphony-fr-context
layout: provider
modified: '2026-11-26'
name: Symphony
nav: Providers
network: true
overview: 'Symphony publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Baskets API, Ingredients API, Recipes API, and 1 more. Tagged areas include Food, Meal Delivery, Nutrition, Artificial Intelligence, and France.


  The Symphony catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Symphony''s developer surface includes authentication, documentation, getting-started guide, support, and 17 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Symphony API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: symphony-fr-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 39.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.07
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 39.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 41.1
  provenance:
    agentic_access: derived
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Symphony Authentication
  slug: symphony-fr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Symphony Domain Security
  slug: symphony-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: symphony-fr-manage-recipes
  slug: symphony-fr-manage-recipes
  url: https://artifacts.apis.io/symphony-fr/skills/symphony-fr-manage-recipes.md
- name: symphony-fr-manage-upcoming-basket
  slug: symphony-fr-manage-upcoming-basket
  url: https://artifacts.apis.io/symphony-fr/skills/symphony-fr-manage-upcoming-basket.md
slug: symphony-fr
tags:
- Food
- Meal Delivery
- Nutrition
- Artificial Intelligence
- France
website: https://symphony.fr/
---
