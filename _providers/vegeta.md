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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Vegeta is an open source HTTP load testing tool and library written in Go for generating constant request rates. Supports targets from files or stdin, rate limiting (req/s), duration control, configur
  name: Vegeta Load Testing Tool
  slug: vegeta
artifact_total: 24
common:
- group: commercial
  href: https://artifacts.apis.io/vegeta/plans/vegeta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vegeta-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vegeta/rate-limits/vegeta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vegeta-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vegeta/finops/vegeta-finops.yml
  title: ''
  type: FinOps
  url: finops/vegeta-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tsenart/vegeta/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tsenart/vegeta/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/tsenart/vegeta/blob/master/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/tsenart/vegeta/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://github.com/tsenart/vegeta
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/tsenart/vegeta#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tsenart
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/tsenart/vegeta
- group: design
  href: https://artifacts.apis.io/vegeta/vocabulary/vegeta-vocabulary.yml
  title: Vegeta Vocabulary
  type: Vocabulary
  url: vocabulary/vegeta-vocabulary.yml
created: '2026-03-25'
description: Vegeta is an open source HTTP load testing tool and library written in Go for generating constant request rates to measure API performance and reliability under sustained load. Supports CLI and library usage with attack plans, rate limiting, duration control, and detailed result metrics including latency histograms and success rates.
examples:
- key_count: 11
  name: Vegeta Attack Example
  slug: vegeta-attack-example
- key_count: 14
  name: Vegeta Metrics Example
  slug: vegeta-metrics-example
- key_count: 11
  name: Vegeta Result Example
  slug: vegeta-result-example
features:
- description: Generates HTTP requests at a constant rate (requests per second) for a specified duration, simulating sustained load on API endpoints.
  name: Constant Rate Attack
- description: Supports text, JSON, and binary result output formats with encoding/decoding support for pipeline-based workflows.
  name: Multiple Output Formats
- description: Produces detailed latency histograms with configurable buckets for analyzing p50, p95, p99, and max latency distributions.
  name: Latency Histograms
- description: Accepts HTTP targets from files or stdin with support for custom headers, request bodies, and per-target configuration.
  name: Target Formats
- description: Configurable TLS settings including certificate pinning, insecure mode, and redirect following for testing secured endpoints.
  name: TLS and Redirects
- description: Go library (vegeta/lib) for programmatic integration of load testing into test suites, CI/CD pipelines, and monitoring tools.
  name: Library API
finops:
- has_sources: false
  method: generated
  name: Vegeta Finops
  primary_unit: request
  service_category: API
  slug: vegeta-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vegeta.png
json_schemas:
- name: VegetaAttack
  property_count: 12
  slug: vegeta-attack
- name: VegetaMetrics
  property_count: 14
  slug: vegeta-metrics
- name: VegetaResult
  property_count: 12
  slug: vegeta-result
json_structures:
- name: Vegeta Attack Structure
  property_count: 12
  slug: vegeta-attack-structure
- name: Vegeta Metrics Structure
  property_count: 14
  slug: vegeta-metrics-structure
- name: Vegeta Result Structure
  property_count: 12
  slug: vegeta-result-structure
layout: provider
modified: '2026-05-03'
name: Vegeta
nav: Providers
network: true
overview: 'Vegeta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Go, HTTP, Load Testing, Performance, and Testing.


  The Vegeta catalog on APIs.io includes 1 Spectral governance ruleset.


  Vegeta''s developer surface includes documentation and 11 more developer resources.'
plans:
- name: Vegeta Plans Pricing
  plan_count: 3
  slug: vegeta-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Vegeta Rate Limits
  slug: vegeta-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vegeta — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: vegeta-jsonschema-spectral-rules
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 2.87
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 21.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 22.1
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 22.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vegeta/vegeta-2026-06-20T200856.png
slug: vegeta
tags:
- Go
- HTTP
- Load Testing
- Performance
- Testing
use_cases:
- description: Measure API throughput, latency percentiles, and success rates at various request rates to establish performance baselines and SLA compliance.
  name: API Performance Benchmarking
- description: Integrate vegeta as a library in Go test suites to run automated load tests as part of continuous integration pipelines.
  name: Load Testing in CI/CD
- description: Determine maximum sustainable request rates before latency degradation or error rates exceed acceptable thresholds for capacity planning.
  name: Capacity Planning
- description: Compare latency and throughput metrics across API versions to detect performance regressions before deployment to production.
  name: Regression Detection
---
