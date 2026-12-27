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
- description: Karate is an open source API test automation framework combining API testing, mocks, and performance testing in a single tool using BDD syntax.
  name: Karate
  slug: karate
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/karate/plans/karate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/karate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/karate/rate-limits/karate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/karate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/karate/finops/karate-finops.yml
  title: ''
  type: FinOps
  url: finops/karate-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/karatelabs/karate/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/karatelabs/karate/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/karatelabs/karate/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/karatelabs/karate/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/karatelabs/karate/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/karatelabs/karate/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://karatelabs.github.io/karate/
- group: docs
  title: ''
  type: Documentation
  url: https://karatelabs.github.io/karate/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/karatelabs/karate
- group: commercial
  href: https://artifacts.apis.io/karate/terms/karate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/karate-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/karate/data-license/karate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/karate-data-license.yml
created: '2026-03-25'
description: Karate is an open source API test automation framework combining API testing, mocks, and performance testing in a single tool using BDD syntax.
finops:
- has_sources: false
  method: generated
  name: Karate Finops
  primary_unit: request
  service_category: API
  slug: karate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/karate.png
layout: provider
modified: '2026-03-25'
name: Karate
nav: Providers
network: true
overview: 'Karate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Functional Testing and Testing.


  Karate''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Karate Plans Pricing
  plan_count: 3
  slug: karate-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Karate Rate Limits
  slug: karate-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: base
      contribution: 8.89
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 28.0
    catalog_earned_first_party: 0.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karate/karate-2026-06-20T183919.png
slug: karate
tags:
- Functional Testing
- Testing
website: https://karatelabs.github.io/karate/
---
