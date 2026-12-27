---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Under Armour Agentic Access
  operation_count: 19
  slug: under-armour-agentic-access
  summary_line: 19 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: Fitness device registration and management
  name: Under Armour Devices API
  phrasing_intents:
  - id: listDevices
    intent: List a user's fitness devices
    question: Which fitness devices are registered to my account?
  phrasing_ops: 1
  slug: under-armour-devices-api
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: Heart rate zone configuration and calculations
  name: Under Armour Heart Rate Zones API
  phrasing_intents:
  - id: listHeartRateZones
    intent: Get a user's heart rate zone settings
    question: What heart rate zones are configured for a user?
  phrasing_ops: 1
  slug: under-armour-heart-rate-zones-api
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: Manage running, cycling, and other fitness routes
  name: Under Armour Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List a user's routes
    question: Can I find routes near a location?
  - id: createRoute
    intent: Create a route
    question: How do I save a new running route?
  - id: getRoute
    intent: Get a route
    question: How do I view a route's GPS points?
  - id: updateRoute
    intent: Update a route
    question: Can I change a route's name and distance?
  - id: deleteRoute
    intent: Delete a route
    question: How do I delete a route?
  phrasing_ops: 5
  slug: under-armour-routes-api
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: User profile management and social connections
  name: Under Armour Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get my own user profile
    question: What are my own profile details on MapMyFitness?
  - id: getUser
    intent: Get another user's profile
    question: How do I look up a friend's profile by their user ID?
  - id: updateUser
    intent: Update the authenticated user's profile
    question: Can I change my email address on MapMyFitness?
  - id: listUsers
    intent: Search or find users
    question: How do I find a friend by name or email?
  phrasing_ops: 4
  slug: under-armour-users-api
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: Event-driven webhook subscriptions
  name: Under Armour Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook subscriptions
    question: Which webhook subscriptions does my app have?
  - id: createWebhook
    intent: Subscribe to a fitness event by webhook
    question: How do I get notified when a user creates a workout?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I unsubscribe a webhook I no longer need?
  phrasing_ops: 3
  slug: under-armour-webhooks-api
- baseURL: https://api.ua.com
  baseurl_source: declared
  description: Create, retrieve, update, and delete fitness workouts
  name: Under Armour Workouts API
  phrasing_intents:
  - id: listWorkouts
    intent: List a user's workouts
    question: What runs did I do last month?
  - id: createWorkout
    intent: Create a workout
    question: How do I log a new workout for today?
  - id: getWorkout
    intent: Get a workout
    question: Can I see the GPS and heart rate time series for a workout?
  - id: updateWorkout
    intent: Update a workout
    question: Can I correct the start time of a workout I already logged?
  - id: deleteWorkout
    intent: Delete a workout
    question: How do I delete a workout I no longer want?
  phrasing_ops: 5
  slug: under-armour-workouts-api
artifact_total: 26
collections:
- collection_type: open
  name: MapMyFitness API
  slug: open-mapmyfitness
- collection_type: open
  name: MapMyFitness Devices API
  slug: open-under-armour-devices-api
- collection_type: open
  name: MapMyFitness Devices Heart Rate Zones API
  slug: open-under-armour-heart-rate-zones-api
- collection_type: open
  name: MapMyFitness Devices Routes API
  slug: open-under-armour-routes-api
- collection_type: open
  name: MapMyFitness Devices Users API
  slug: open-under-armour-users-api
- collection_type: open
  name: MapMyFitness Devices Webhooks API
  slug: open-under-armour-webhooks-api
- collection_type: open
  name: MapMyFitness Devices Workouts API
  slug: open-under-armour-workouts-api
common:
- group: commercial
  href: https://artifacts.apis.io/under-armour/plans/under-armour-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/under-armour-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/under-armour/rate-limits/under-armour-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/under-armour-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/under-armour/finops/under-armour-finops.yml
  title: ''
  type: FinOps
  url: finops/under-armour-finops.yml
- group: other
  href: https://artifacts.apis.io/under-armour/capabilities/under-armour-capability-edges.yml
  title: Under Armour Business Capability Map
  type: CapabilityMap
  url: capabilities/under-armour-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/under-armour/agentic-access/under-armour-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/under-armour-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/under-armour/security/under-armour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/under-armour-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/under-armour/authentication/under-armour-authentication.yml
  title: ''
  type: Authentication
  url: authentication/under-armour-authentication.yml
- group: auth
  href: https://artifacts.apis.io/under-armour/scopes/under-armour-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/under-armour-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/under-armour
- group: company
  title: ''
  type: Website
  url: https://www.under-armour.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mapmyfitness.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mapmyfitness.com/docs/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.mapmyfitness.com/docs/v71_OAuth_2_Intro/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.mapmyfitness.com/Terms_Of_Service/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/underarmour
- group: docs
  href: https://artifacts.apis.io/under-armour/openapi/_original/mapmyfitness-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/mapmyfitness-openapi.yml
- group: design
  href: https://artifacts.apis.io/under-armour/json-ld/under-armour-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/under-armour-context.jsonld
- group: design
  href: https://artifacts.apis.io/under-armour/vocabulary/under-armour-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/under-armour-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/under-armour/rules/under-armour-rules.yml
  title: ''
  type: SpectralRules
  url: rules/under-armour-rules.yml
- group: docs
  href: https://artifacts.apis.io/under-armour/json-schema/under-armour-workout-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/under-armour-workout-schema.json
created: '2026-03-24'
description: Under Armour is an American company that manufactures footwear, sports, and casual apparel known for its performance products designed for athletes. Under Armour operates a Connected Fitness platform — powered by MapMyFitness — that provides developer APIs for integrating workout tracking, route data, user profiles, heart rate zones, and fitness devices into third-party applications.
examples:
- key_count: 3
  name: Mapmyfitness List Workouts Example
  slug: mapmyfitness-list-workouts-example
finops:
- has_sources: true
  method: generated
  name: Under Armour Finops
  primary_unit: ''
  service_category: Apparel / Commerce
  slug: under-armour-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/under-armour.png
json_schemas:
- name: Under Armour Workout
  property_count: 6
  slug: under-armour-workout
json_structures:
- name: Under Armour Workout Structure
  property_count: 0
  slug: under-armour-workout-structure
jsonld:
- class_count: 15
  name: Under Armour Context
  property_count: 18
  slug: under-armour-context
layout: provider
modified: '2026-05-19'
name: Under Armour
nav: Providers
network: true
overview: 'Under Armour publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Devices API, Heart Rate Zones API, Routes API, and 3 more. Tagged areas include Fitness, Health, Wearables, Connected Fitness, and Sports.


  The Under Armour catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Under Armour''s developer surface includes authentication, documentation, and 18 more developer resources.'
plans:
- name: Under Armour Plans Pricing
  plan_count: 1
  slug: under-armour-plans-pricing
press:
- date: ''
  title: Corporate Governance
  url: https://about.underarmour.com/en/investors/corporate-governance.html
- date: ''
  title: UNDER ARMOUR REPORTS FOURTH QUARTER AND ...
  url: https://www.prnewswire.com/news-releases/under-armour-reports-fourth-quarter-and-full-year-fiscal-2026-results-provides-initial-fiscal-2027-outlook-302768815.html
- date: ''
  title: Forever Is Made Now
  url: https://about.underarmour.com/en/stories/2024/03/forever-is-made-now.html
- date: ''
  title: Under Armour Creates the Ultimate Team Talk Using ...
  url: https://about.underarmour.com/en/stories/2023/08/under-armour-creates-the-ultimate-team-talk-using-the-power-of-a.html
- date: ''
  title: Under Armour's digital push continues through slumped ...
  url: https://www.ciodive.com/news/under-armours-digital-push-continues-through-slumped-financials/586002/
random_paper: 9
rate_limits:
- limit_count: 1
  name: Under Armour Rate Limits
  slug: under-armour-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Under Armour — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: under-armour-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Under Armour API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 6
  slug: under-armour-rules
scopes:
- name: Under Armour Scopes
  scope_count: 2
  slug: under-armour-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 12.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 24
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 63.2
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/under-armour/under-armour-2026-06-20T200017.png
security:
- kind: authentication
  name: Under Armour Authentication
  slug: under-armour-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Under Armour Domain Security
  slug: under-armour-domain-security
  summary_line: TLSv1.3 · DMARC
slug: under-armour
tags:
- Fitness
- Health
- Wearables
- Connected Fitness
- Sports
- Fortune 1000
website: https://www.under-armour.com
---
