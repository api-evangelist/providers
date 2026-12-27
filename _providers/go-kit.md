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
- description: Go Kit is a programming toolkit for building microservices in Go, emphasizing domain-driven design, transport-agnostic service definitions, and best practices for distributed systems.
  name: Go Kit
  slug: go-kit
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/go-kit/plans/go-kit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/go-kit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/go-kit/rate-limits/go-kit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/go-kit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/go-kit/finops/go-kit-finops.yml
  title: ''
  type: FinOps
  url: finops/go-kit-finops.yml
- group: auth
  href: https://artifacts.apis.io/go-kit/security/go-kit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/go-kit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gokit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gokit.io/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://gokit.io/examples/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/go-kit
created: '2026-03-26'
description: Go Kit is a programming toolkit for building microservices in Go, emphasizing domain-driven design, transport-agnostic service definitions, and best practices for distributed systems.
finops:
- has_sources: false
  method: generated
  name: Go Kit Finops
  primary_unit: request
  service_category: API
  slug: go-kit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/go-kit.png
json_schemas:
- name: Go Kit Service Transport Configuration
  property_count: 10
  slug: go-kit-transport-config
layout: provider
modified: '2026-04-28'
name: Go Kit
nav: Providers
network: true
overview: 'Go Kit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Distributed Systems, Domain-Driven Design, Framework, Go, and Microservices.


  The Go Kit catalog on APIs.io includes 1 Spectral governance ruleset.


  Go Kit''s developer surface includes documentation, getting-started guide, and 6 more developer resources.'
plans:
- name: Go Kit Plans Pricing
  plan_count: 3
  slug: go-kit-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Go Kit Rate Limits
  slug: go-kit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Go Kit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: go-kit-jsonschema-spectral-rules
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 15.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 41.7
    catalog_earned_first_party: 0.0
    catalog_gap: 73.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 20.9
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 12.9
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
screenshot: https://apis.io/screenshots/go-kit/go-kit-2026-06-20T181936.png
security:
- kind: domain-security
  name: Go Kit Domain Security
  slug: go-kit-domain-security
  summary_line: TLSv1.3
slug: go-kit
tags:
- Distributed Systems
- Domain-Driven Design
- Framework
- Go
- Microservices
website: https://gokit.io/
---
