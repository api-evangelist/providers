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
- description: Go Micro is a distributed systems framework for building microservices in Go, providing service discovery, load balancing, message encoding, RPC, and async messaging out of the box.
  name: Go Micro
  slug: go-micro
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/go-micro/plans/go-micro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/go-micro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/go-micro/rate-limits/go-micro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/go-micro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/go-micro/finops/go-micro-finops.yml
  title: ''
  type: FinOps
  url: finops/go-micro-finops.yml
- group: auth
  href: https://artifacts.apis.io/go-micro/security/go-micro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go-micro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://go-micro.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://go-micro.dev/docs/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://go-micro.dev/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/go-micro
- group: company
  title: ''
  type: Blog
  url: https://go-micro.dev/blog/
created: '2026-03-26'
description: Go Micro is a distributed systems framework for building microservices in Go, providing service discovery, load balancing, message encoding, RPC, and async messaging out of the box.
finops:
- has_sources: false
  method: generated
  name: Go Micro Finops
  primary_unit: request
  service_category: API
  slug: go-micro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/go-micro.png
json_schemas:
- name: Go Micro Service Options
  property_count: 7
  slug: go-micro-options
- name: Go Micro Service Definition
  property_count: 5
  slug: go-micro-service
layout: provider
modified: '2026-04-28'
name: Go Micro
nav: Providers
network: true
overview: 'Go Micro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Distributed Systems, Framework, Go, Microservices, and RPC.


  The Go Micro catalog on APIs.io includes 1 Spectral governance ruleset.


  Go Micro''s developer surface includes documentation, getting-started guide, engineering blog, and 6 more developer resources.'
plans:
- name: Go Micro Plans Pricing
  plan_count: 3
  slug: go-micro-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Go Micro Rate Limits
  slug: go-micro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Go Micro — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: go-micro-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.48
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 14.3
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 11.5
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
screenshot: https://apis.io/screenshots/go-micro/go-micro-2026-06-20T181938.png
security:
- kind: domain-security
  name: Go Micro Domain Security
  slug: go-micro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: go-micro
tags:
- Distributed Systems
- Framework
- Go
- Microservices
- RPC
- Service Discovery
website: https://go-micro.dev/
---
