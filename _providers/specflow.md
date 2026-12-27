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
api_count: 2
apis:
- description: SpecFlow is a BDD framework for .NET that bridges the communication gap between domain experts and developers by enabling natural language specifications (Gherkin) to be executed as automated tests. I
  name: SpecFlow
  slug: specflow
- description: Reqnroll is the open-source community continuation and fork of SpecFlow, maintaining full backward compatibility while supporting .NET 8.0 and .NET 9.0. Created in 2024 after Tricentis announced SpecF
  name: Reqnroll
  slug: reqnroll
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/specflow/plans/specflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/specflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/specflow/rate-limits/specflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/specflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/specflow/finops/specflow-finops.yml
  title: ''
  type: FinOps
  url: finops/specflow-finops.yml
- group: other
  title: Tricentis
  type: ParentCompany
  url: https://apis.io/providers/tricentis/
- group: auth
  href: https://artifacts.apis.io/specflow/security/specflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/specflow-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/specflow
- group: build
  title: SpecFlow GitHub Repository
  type: GitHubRepo
  url: https://github.com/SpecFlowOSS/SpecFlow
- group: docs
  title: SpecFlow Documentation
  type: Documentation
  url: https://docs.specflow.org
- group: other
  title: SpecFlow on NuGet
  type: NuGet
  url: https://www.nuget.org/packages/SpecFlow/
- group: other
  title: Reqnroll - SpecFlow Successor
  type: Successor
  url: https://reqnroll.net/
- group: company
  title: SpecFlow End-of-Life Announcement
  type: Blog
  url: https://reqnroll.net/news/2025/01/specflow-end-of-life-has-been-announced/
created: '2024-01-01'
description: SpecFlow was an open-source BDD (Behavior-Driven Development) testing framework for .NET that allowed teams to write executable specifications in natural language using the Gherkin syntax. Originally developed by TechTalk, it was acquired by Tricentis in 2020 and reached end-of-life on December 31, 2024. The community continuation is Reqnroll, a fork maintaining full backward compatibility.
examples:
- key_count: 5
  name: SpecFlow Feature Example
  slug: specflow-feature-example
features:
- name: Gherkin Syntax
- name: BDD Scenarios
- name: .NET Integration
- name: NUnit Support
- name: xUnit Support
- name: MSTest Support
- name: Visual Studio Integration
- name: Step Definitions
- name: Scenario Outlines
- name: Data Tables
- name: Hooks
- name: Context Injection
- name: Parallel Execution
- name: Living Documentation
finops:
- has_sources: false
  method: generated
  name: SpecFlow Finops
  primary_unit: request
  service_category: API
  slug: specflow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/specflow.png
json_schemas:
- name: SpecFlow Feature
  property_count: 6
  slug: specflow-feature
- name: SpecFlow Scenario
  property_count: 7
  slug: specflow-scenario
json_structures:
- name: SpecFlow Feature Structure
  property_count: 0
  slug: specflow-feature-structure
jsonld:
- class_count: 4
  name: Specflow Context
  property_count: 14
  slug: specflow-context
layout: provider
modified: '2026-05-02'
name: SpecFlow
nav: Providers
network: true
overview: 'SpecFlow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, BDD, Cucumber, Gherkin, and Testing.


  The SpecFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SpecFlow''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: SpecFlow Plans Pricing
  plan_count: 3
  slug: specflow-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: SpecFlow Rate Limits
  slug: specflow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpecFlow — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: specflow-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 15.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.8
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.3
    catalog_earned_first_party: 0.0
    catalog_gap: 65.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/specflow/specflow-2026-06-20T194251.png
security:
- kind: domain-security
  name: SpecFlow Domain Security
  slug: specflow-domain-security
  summary_line: TLSv1.3
slug: specflow
tags:
- .NET
- BDD
- Cucumber
- Gherkin
- Testing
---
