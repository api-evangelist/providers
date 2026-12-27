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
api_count: 1
apis:
- description: The core Mockito mocking framework for creating mock objects, stubbing methods, verifying invocations, and writing expressive unit tests in Java. Mockito Core is consumed as a Java library (Maven / Gr
  name: Mockito Core
  slug: mockito-core
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mockito/plans/mockito-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mockito-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mockito/rate-limits/mockito-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mockito-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mockito/finops/mockito-finops.yml
  title: ''
  type: FinOps
  url: finops/mockito-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mockito/mockito/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/mockito/mockito/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/mockito/security/mockito-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mockito-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://site.mockito.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mockito
- group: start
  title: ''
  type: GettingStarted
  url: https://site.mockito.org/#how
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/mockito/mockito/releases
- group: docs
  title: ''
  type: Contributing Guide
  url: https://github.com/mockito/mockito/blob/main/.github/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/mockito/mockito/blob/main/LICENSE
- group: build
  title: ''
  type: Code of Conduct
  url: https://github.com/mockito/mockito/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  href: https://artifacts.apis.io/mockito/terms/mockito-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mockito-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/mockito/data-license/mockito-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mockito-data-license.yml
created: '2024'
description: Mockito is a popular open-source mocking framework for unit tests in Java. It lets developers write clean, readable tests by creating mock objects, stubbing their behavior, verifying interactions, and using simple, fluent APIs to keep test setup minimal and intent obvious.
finops:
- has_sources: false
  method: generated
  name: Mockito Finops
  primary_unit: request
  service_category: API
  slug: mockito-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mockito.png
layout: provider
modified: '2026-04-28'
name: Mockito
nav: Providers
network: true
overview: 'Mockito is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Java, Mocking, Testing, Unit Testing, and Open Source.


  Mockito''s developer surface includes getting-started guide, release notes, and 13 more developer resources.'
plans:
- name: Mockito Plans Pricing
  plan_count: 3
  slug: mockito-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Mockito Rate Limits
  slug: mockito-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: base
      contribution: 6.91
      facet: open_source
      score: 85.0
      weight: 0.1
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.1
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mockito/mockito-2026-06-20T185636.png
security:
- kind: domain-security
  name: Mockito Domain Security
  slug: mockito-domain-security
  summary_line: TLSv1.3
slug: mockito
tags:
- Java
- Mocking
- Testing
- Unit Testing
- Open Source
- Framework
website: https://site.mockito.org
---
