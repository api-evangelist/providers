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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Google Fit REST Agentic Access
  operation_count: 9
  slug: google-fitness-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://www.googleapis.com/fitness/v1
  baseurl_source: declared
  description: The Users API from Google Fit REST — 6 operation(s) for users.
  name: Google Fit REST Users API
  phrasing_intents:
  - id: fitness.users.sessions.update
    intent: Update or insert a session
    question: How do I rename a workout session I already created?
  - id: fitness.users.sessions.delete
    intent: Delete a session
    question: How do I delete a workout session I recorded by mistake?
  - id: fitness.users.sessions.list
    intent: List a user's workout sessions
    question: What workouts have I recorded in the last month?
  - id: fitness.users.dataSources.delete
    intent: Delete a data source
    question: How do I delete a data source that contains no workout data?
  - id: fitness.users.dataSources.update
    intent: Update a data source
    question: How do I rename a data source that tracks my workouts?
  - id: fitness.users.dataSources.get
    intent: Get a data source
    question: How do I look up the details of one of my data sources?
  - id: fitness.users.dataSources.list
    intent: List a user's data sources
    question: Which data sources are visible to my app?
  - id: fitness.users.dataSources.create
    intent: Create a data source
    question: How do I register a new data source for my own sensor data?
  phrasing_ops: 13
  slug: google-fitness-users-api
artifact_total: 17
collections:
- collection_type: open
  name: Google Fit REST API
  slug: open-fitness
- collection_type: open
  name: Google Fit REST Users API
  slug: open-google-fitness-users-api
common:
- group: other
  href: https://artifacts.apis.io/google-fitness/capabilities/google-fitness-capability-edges.yml
  title: Google Fit REST Business Capability Map
  type: CapabilityMap
  url: capabilities/google-fitness-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/rules/google-fitness-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-fitness-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/rules/google-fitness-rules.yml
  title: ''
  type: Spectral
  url: rules/google-fitness-rules.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/rules/google-fitness-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-fitness-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/json-ld/google-fitness-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-fitness-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-fitness/vocabulary/google-fitness-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-fitness-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/data-model/google-fitness-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-fitness-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-fitness/changelog/google-fitness-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-fitness-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/conventions/google-fitness-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-fitness-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/fit
- group: design
  href: https://artifacts.apis.io/google-fitness/lifecycle/google-fitness-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-fitness-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/errors/google-fitness-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-fitness-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-fitness/conformance/google-fitness-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-fitness-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-fitness/llms/google-fitness-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-fitness-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-fitness/well-known/google-fitness-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-fitness-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-fitness/hosts/google-fitness-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-fitness-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-fitness/packages/google-fitness-packages.yml
  title: ''
  type: SDKs
  url: packages/google-fitness-packages.yml
- group: build
  href: https://artifacts.apis.io/google-fitness/packages/google-fitness-packages.yml
  title: ''
  type: Packages
  url: packages/google-fitness-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-452358027:1794451935844001
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/fit/android/reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: commercial
  href: https://artifacts.apis.io/google-fitness/plans/google-fitness-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-fitness-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-fitness/rate-limits/google-fitness-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-fitness-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-fitness/finops/google-fitness-finops.yml
  title: ''
  type: FinOps
  url: finops/google-fitness-finops.yml
- group: company
  title: ''
  type: Website
  url: https://developers.google.com/fit
- group: agent
  href: https://artifacts.apis.io/google-fitness/agentic-access/google-fitness-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-fitness-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-fitness/security/google-fitness-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-fitness-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-fitness/security/google-fitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-fitness-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-fitness/authentication/google-fitness-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-fitness-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-fitness/scopes/google-fitness-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-fitness-scopes.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/fit/rest/v1/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/fit/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/fit/rest/v1/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/fit/terms
- group: design
  href: https://artifacts.apis.io/google-fitness/json-ld/fitness.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fitness.jsonld
created: '2026-03-13'
description: The Google Fit REST API enables you to store and access health and wellness data in the fitness store from apps on any platform. You can manage data sources, datasets, sessions, and aggregate fitness data for activities like steps, heart rate, sleep, and workouts.
finops:
- has_sources: false
  method: generated
  name: Google Fit REST Finops
  primary_unit: request
  service_category: API
  slug: google-fitness-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-fitness.png
json_schemas:
- name: Google Fit Session
  property_count: 9
  slug: fitness
jsonld:
- class_count: 12
  name: Fitness Context
  property_count: 2
  slug: fitness
- class_count: 23
  name: Google Fitness Context
  property_count: 62
  slug: google-fitness-context
layout: provider
modified: '2026-05-19'
name: Google Fit REST
nav: Providers
network: true
overview: 'Google Fit REST is listed with 1 API on the [APIs.io](https://apis.io/) network: Users API. Tagged areas include Activity Tracking, Fitness, Google, Health, and Sessions.


  The Google Fit REST catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Fit REST''s developer surface includes changelog, API reference, documentation, authentication, getting-started guide, pricing, and 32 more developer resources.'
plans:
- name: Google Fit REST Plans Pricing
  plan_count: 3
  slug: google-fitness-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Google Fit REST Rate Limits
  slug: google-fitness-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Fit REST — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-fitness-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Fit REST API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: google-fitness-rules
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Google Fit REST API Rules
  rule_count: 18
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 6
  slug: google-fitness-spectral-rules
scopes:
- name: Google Fit REST Scopes
  scope_count: 22
  slug: google-fitness-scopes
  summary_line: 22 scopes · authorizationCode
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 12.1
      score: 30.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.97
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 80.3
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-fitness/google-fitness-2026-06-20T182201.png
security:
- kind: authentication
  name: Google Fit REST Authentication
  slug: google-fitness-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Fit REST Domain Security
  slug: google-fitness-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Fit REST Vulnerability Disclosure
  slug: google-fitness-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-fitness
tags:
- Activity Tracking
- Fitness
- Google
- Health
- Sessions
- Wearables
- Wellness
website: https://developers.google.com/fit
---
