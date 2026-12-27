---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Portman is an open source CLI tool that auto-generates Postman collections with contract and variation tests from OpenAPI specifications. It converts static OpenAPI specs into dynamic, testable Postma
  name: Portman
  slug: portman
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/portman/plans/portman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/portman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/portman/rate-limits/portman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/portman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/portman/finops/portman-finops.yml
  title: ''
  type: FinOps
  url: finops/portman-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apideck-libraries/portman/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apideck-libraries/portman/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apideck-libraries/portman/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://github.com/apideck-libraries/portman
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/apideck-libraries/portman#readme
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/apideck-libraries
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apideck-libraries/portman
- group: build
  title: ''
  type: NodePackage
  url: https://www.npmjs.com/package/@apideck/portman
created: '2026-03-25'
description: Portman is an open source CLI tool that auto-generates Postman collections with contract and variation tests from OpenAPI specifications, supporting OpenAPI 3.0 and 3.1, fuzzing, request customization, pre-request scripts, and direct upload to Postman or execution via Newman in CI/CD pipelines.
finops:
- has_sources: false
  method: generated
  name: Portman Finops
  primary_unit: request
  service_category: API
  slug: portman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portman.png
layout: provider
modified: '2026-04-28'
name: Portman
nav: Providers
network: true
overview: 'Portman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Contract Testing, OpenAPI, Postman, and Testing.


  Portman''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Portman Plans Pricing
  plan_count: 3
  slug: portman-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: Portman Rate Limits
  slug: portman-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 1.29
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 12.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/portman/portman-2026-06-20T191942.png
slug: portman
tags:
- Contract Testing
- OpenAPI
- Postman
- Testing
---
