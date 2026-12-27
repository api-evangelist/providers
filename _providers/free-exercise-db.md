---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only, unauthenticated dataset surface. The provider's own README documents consumption as an HTTPS GET of the combined exercises.json array (873 records) or of a single exercise document, with im
  name: Free Exercise DB Dataset
  slug: free-exercise-db-dataset
artifact_total: 6
common:
- group: commercial
  title: Unlicense
  type: License
  url: https://github.com/yuhonas/free-exercise-db/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://yuhonas.github.io/free-exercise-db/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/yuhonas/free-exercise-db#readme
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/yuhonas/free-exercise-db/blob/main/schema.json
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/yuhonas/free-exercise-db#how-do-i-use-them
- group: operate
  title: ''
  type: Support
  url: https://github.com/yuhonas/free-exercise-db/issues
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yuhonas
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/yuhonas/free-exercise-db
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/yuhonas/free-exercise-db/blob/main/LICENSE.md
- group: design
  href: https://artifacts.apis.io/free-exercise-db/vocabulary/free-exercise-db-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/free-exercise-db-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/free-exercise-db/authentication/free-exercise-db-authentication.yml
  title: ''
  type: Authentication
  url: authentication/free-exercise-db-authentication.yml
- group: design
  href: https://artifacts.apis.io/free-exercise-db/conventions/free-exercise-db-conventions.yml
  title: ''
  type: Conventions
  url: conventions/free-exercise-db-conventions.yml
- group: design
  href: https://artifacts.apis.io/free-exercise-db/conformance/free-exercise-db-conformance.yml
  title: ''
  type: Conformance
  url: conformance/free-exercise-db-conformance.yml
- group: design
  href: https://artifacts.apis.io/free-exercise-db/lifecycle/free-exercise-db-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/free-exercise-db-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/free-exercise-db/plans/free-exercise-db-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/free-exercise-db-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/free-exercise-db/rate-limits/free-exercise-db-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/free-exercise-db-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/free-exercise-db/packages/free-exercise-db-packages.yml
  title: ''
  type: Packages
  url: packages/free-exercise-db-packages.yml
- group: agent
  href: https://artifacts.apis.io/free-exercise-db/llms/free-exercise-db-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/free-exercise-db-llms.txt
- group: commercial
  href: https://artifacts.apis.io/free-exercise-db/terms/free-exercise-db-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/free-exercise-db-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/free-exercise-db/data-license/free-exercise-db-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/free-exercise-db-data-license.yml
created: '2026-08-27'
description: 'Free Exercise DB is an open, public-domain exercise dataset published by yuhonas on GitHub: 873 individual JSON documents describing strength, stretching, plyometric, powerlifting, olympic-weightlifting, strongman and cardio exercises, each with a stable id, name, difficulty level, force and mechanic classification, required equipment, primary and secondary muscle groups, step-by-step instructions and demonstration images. Every record validates against a published JSON Schema (draft-04) that also acts as the project''s controlled vocabulary for muscles, equipment and categories. There is no REST API and no OpenAPI: consumption is by unauthenticated HTTPS GET of the combined dist/exercises.json array (or of a single exercise document) from raw.githubusercontent.com, with images served from the same host. A Vue.js browsable/searchable frontend is published to GitHub Pages. The whole dataset is released under the Unlicense.'
examples:
- key_count: 11
  name: Free Exercise DB Alternate Incline Dumbbell Curl
  slug: free-exercise-db-alternate-incline-dumbbell-curl
image: https://raw.githubusercontent.com/yuhonas/free-exercise-db/main/site/public/screenshot.png
json_schemas:
- name: Free Exercise Db Exercise
  property_count: 11
  slug: free-exercise-db-exercise
layout: provider
modified: '2026-08-27'
name: Free Exercise DB
nav: Providers
network: true
overview: 'Free Exercise DB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Data, Fitness, Exercise, and Health.


  Free Exercise DB''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 15 more developer resources.'
plans:
- name: Free Exercise DB Plans Pricing
  plan_count: 0
  slug: free-exercise-db-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Free Exercise DB Rate Limits
  slug: free-exercise-db-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 24.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.7
    catalog_earned_first_party: 0.0
    catalog_gap: 71.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 8.3
    contract_quality: 16.3
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 24.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/free-exercise-db/free-exercise-db-2026-09-02T145540.png
security:
- kind: authentication
  name: Free Exercise DB Authentication
  slug: free-exercise-db-authentication
  summary_line: 0 schemes
slug: free-exercise-db
tags:
- Company
- Open Data
- Fitness
- Exercise
- Health
- Public Domain
- Datasets
- JSON Schema
- Workouts
website: https://yuhonas.github.io/free-exercise-db/
---
