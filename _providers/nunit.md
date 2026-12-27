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
api_count: 4
apis:
- description: The core NUnit testing framework programming API for writing and executing unit tests in .NET applications. Provides assertions, attributes, and lifecycle hooks consumed via the NUnit NuGet package.
  name: NUnit Framework API
  slug: nunit-framework-api
- description: Console runner for executing NUnit tests from the command line, enabling automation in build pipelines and CI/CD systems.
  name: NUnit Console Runner
  slug: nunit-console-runner
- description: Test adapter for running NUnit tests in Visual Studio, dotnet test, and other VSTest-compatible test runners.
  name: NUnit3 Test Adapter
  slug: nunit3-test-adapter
- description: Roslyn-based analyzers for NUnit that detect common test authoring mistakes and suggest fixes at compile time.
  name: NUnit Analyzers
  slug: nunit-analyzers
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/nunit/plans/nunit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nunit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nunit/rate-limits/nunit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nunit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nunit/finops/nunit-finops.yml
  title: ''
  type: FinOps
  url: finops/nunit-finops.yml
- group: auth
  href: https://artifacts.apis.io/nunit/security/nunit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nunit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nunit.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nunit.org
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nunit
- group: company
  title: ''
  type: Blog
  url: https://nunit.org/news/
- group: operate
  title: ''
  type: Community
  url: https://nunit.org/community/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.nunit.org/articles/nunit/release-notes/
- group: commercial
  title: ''
  type: License
  url: https://docs.nunit.org/articles/nunit/license.html
- group: commercial
  href: https://artifacts.apis.io/nunit/terms/nunit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nunit-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/nunit/data-license/nunit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nunit-data-license.yml
created: '2024-01-01'
description: NUnit is a unit-testing framework for all .NET languages. Initially ported from JUnit, the current production release has been completely rewritten with many new features and support for a wide range of .NET platforms. NUnit is a software testing framework, not a remote HTTP API service.
finops:
- has_sources: false
  method: generated
  name: NUnit Finops
  primary_unit: request
  service_category: API
  slug: nunit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nunit.png
layout: provider
modified: '2026-04-28'
name: NUnit
nav: Providers
network: true
overview: 'NUnit is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, C#, Framework, Open Source, and TDD.


  NUnit''s developer surface includes documentation, engineering blog, changelog, and 10 more developer resources.'
plans:
- name: NUnit Plans Pricing
  plan_count: 3
  slug: nunit-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: NUnit Rate Limits
  slug: nunit-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 15.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nunit/nunit-2026-06-20T190523.png
security:
- kind: domain-security
  name: NUnit Domain Security
  slug: nunit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nunit
tags:
- .NET
- C#
- Framework
- Open Source
- TDD
- Testing
- Unit Testing
website: https://nunit.org
---
