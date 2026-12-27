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
- description: 'Polly is a .NET resilience and transient-fault-handling library that allows developers to express resilience strategies such as Retry, Circuit Breaker, Hedging, Timeout, Rate Limiter, and Fallback in '
  name: Polly
  slug: polly
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/polly/plans/polly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/polly/rate-limits/polly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polly/finops/polly-finops.yml
  title: ''
  type: FinOps
  url: finops/polly-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://thepollyproject.org/feed
- group: auth
  href: https://artifacts.apis.io/polly/security/polly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pollyex
- group: company
  title: ''
  type: Website
  url: https://www.thepollyproject.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.pollydocs.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/App-vNext/Polly
- group: other
  title: ''
  type: NuGet
  url: https://www.nuget.org/packages/Polly
- group: operate
  title: ''
  type: Issues
  url: https://github.com/App-vNext/Polly/issues
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/App-vNext/Polly/releases
created: '2026-03-26'
description: Polly is a .NET resilience and transient-fault-handling library that allows developers to express resilience strategies such as Retry, Circuit Breaker, Hedging, Timeout, Rate Limiter, and Fallback in a fluent and thread-safe manner. A .NET Foundation member project.
finops:
- has_sources: false
  method: generated
  name: Polly Finops
  primary_unit: request
  service_category: API
  slug: polly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polly.png
json_schemas:
- name: Polly Resilience Pipeline Configuration
  property_count: 1
  slug: resilience-pipeline-configuration
layout: provider
modified: '2026-10-06'
name: Polly
nav: Providers
network: true
overview: 'Polly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include .NET, C#, Circuit Breaker, Fault Tolerance, and Microservices.


  The Polly catalog on APIs.io includes 1 Spectral governance ruleset.


  Polly''s developer surface includes documentation, GitHub presence, release notes, and 9 more developer resources.'
plans:
- name: Polly Plans Pricing
  plan_count: 3
  slug: polly-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Polly Rate Limits
  slug: polly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Polly — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: polly-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 13.3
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
screenshot: https://apis.io/screenshots/polly/polly-2026-06-20T191856.png
security:
- kind: domain-security
  name: Polly Domain Security
  slug: polly-domain-security
  summary_line: TLSv1.3
slug: polly
tags:
- .NET
- C#
- Circuit Breaker
- Fault Tolerance
- Microservices
- Rate Limiter
- Resilience
- Retry
- Timeout
website: https://www.thepollyproject.org
---
