---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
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
api_count: 3
apis:
- description: Core testing framework API for writing and running tests, including globals, expect assertions, mock functions, and configuration options.
  name: Jest Core API
  slug: jest-core-api
- description: Command-line interface for running Jest tests with various options.
  name: Jest CLI
  slug: jest-cli
- description: Programmatic configuration options for customizing Jest behavior.
  name: Jest Configuration API
  slug: jest-configuration
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/jest/plans/jest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jest-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jest/rate-limits/jest-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jest-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jest/finops/jest-finops.yml
  title: ''
  type: FinOps
  url: finops/jest-finops.yml
- group: auth
  href: https://artifacts.apis.io/jest/security/jest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jestjs.io
- group: docs
  title: ''
  type: Documentation
  url: https://jestjs.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://jestjs.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jestjs
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/j6FKKQQrW9
created: '2024-01-01'
description: Jest is a delightful JavaScript testing framework with a focus on simplicity. It works with projects using Babel, TypeScript, Node, React, Angular, Vue and more. Jest provides snapshot testing, parallel execution, built-in mocking, and code coverage out of the box.
finops:
- has_sources: false
  method: generated
  name: Jest Finops
  primary_unit: request
  service_category: API
  slug: jest-finops
  template: true
image: https://jestjs.io/img/jest.png
layout: provider
modified: '2026-03-16'
name: Jest
nav: Providers
network: true
overview: 'Jest is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include JavaScript, Mocking, Snapshot Testing, Testing, and Unit Testing.


  Jest''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Jest Plans Pricing
  plan_count: 3
  slug: jest-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Jest Rate Limits
  slug: jest-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 13.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jest/jest-2026-06-20T183722.png
security:
- kind: domain-security
  name: Jest Domain Security
  slug: jest-domain-security
  summary_line: TLSv1.3 · HSTS
slug: jest
tags:
- JavaScript
- Mocking
- Snapshot Testing
- Testing
- Unit Testing
website: https://jestjs.io
---
