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
- description: Kitex is a high-performance, extensible RPC framework for building microservices in Go, developed by ByteDance. It supports Thrift and Protocol Buffers serialization, provides built-in service governa
  name: Kitex
  slug: kitex
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/kitex/plans/kitex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kitex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kitex/rate-limits/kitex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kitex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kitex/finops/kitex-finops.yml
  title: ''
  type: FinOps
  url: finops/kitex-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cloudwego/kitex/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/cloudwego/kitex/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cloudwego/kitex/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cloudwego/kitex/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cloudwego/kitex/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/kitex/security/kitex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudwego.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cloudwego.io/docs/kitex/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cloudwego.io/docs/kitex/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudwego
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cloudwego/kitex
- group: company
  title: ''
  type: Blog
  url: https://www.cloudwego.io/blog/
created: '2026-03-26'
description: Kitex is a high-performance, extensible RPC framework for building microservices in Go, developed by ByteDance. It supports Thrift and Protocol Buffers serialization, provides built-in service governance features including service discovery, load balancing, circuit breaking, and retry policies, and is optimized for high throughput and low latency.
finops:
- has_sources: false
  method: generated
  name: Kitex Finops
  primary_unit: request
  service_category: API
  slug: kitex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kitex.png
json_schemas:
- name: Kitex Service Configuration
  property_count: 3
  slug: kitex-configuration
layout: provider
modified: '2026-04-28'
name: Kitex
nav: Providers
network: true
overview: 'Kitex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Framework, Go, High Performance, Microservices, and Protocol Buffers.


  The Kitex catalog on APIs.io includes 1 Spectral governance ruleset.


  Kitex''s developer surface includes documentation, getting-started guide, engineering blog, and 12 more developer resources.'
plans:
- name: Kitex Plans Pricing
  plan_count: 3
  slug: kitex-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Kitex Rate Limits
  slug: kitex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kitex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: kitex-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    - against: base
      contribution: 4.66
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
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
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 65.0
  previous_composite: 21.1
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
screenshot: https://apis.io/screenshots/kitex/kitex-2026-06-20T184050.png
security:
- kind: domain-security
  name: Kitex Domain Security
  slug: kitex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kitex
tags:
- Framework
- Go
- High Performance
- Microservices
- Protocol Buffers
- RPC
- Thrift
website: https://www.cloudwego.io/
---
