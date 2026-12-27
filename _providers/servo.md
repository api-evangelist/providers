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
- description: Programmatic access to Servo web rendering engine APIs, embedding interfaces, and browser component tools.
  name: Servo API
  slug: servo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/servo/plans/servo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/servo/rate-limits/servo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/servo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/servo/finops/servo-finops.yml
  title: ''
  type: FinOps
  url: finops/servo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.servo.org/
- group: auth
  href: https://artifacts.apis.io/servo/security/servo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servo-domain-security.yml
- group: docs
  title: Servo Documentation
  type: Documentation
  url: https://servo.org/documentation/
- group: build
  title: Servo GitHub
  type: GitHubOrg
  url: https://github.com/servo
- group: company
  title: ''
  type: Blog
  url: https://servo.org/blog/feed.xml
created: '2026-03-16'
description: Servo is a Linux Foundation Europe project providing an open source, high-performance web rendering engine written in Rust. It aims to be a lightweight, embeddable alternative for web technologies in applications, leveraging Rust's safety guarantees for secure and concurrent web content rendering.
finops:
- has_sources: false
  method: generated
  name: Servo Finops
  primary_unit: request
  service_category: API
  slug: servo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/servo.png
layout: provider
modified: '2026-03-16'
name: Servo
nav: Providers
network: true
overview: 'Servo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Browser, Linux Foundation, Rust, and Web Engine.


  Servo''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Servo Plans Pricing
  plan_count: 3
  slug: servo-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: Servo Rate Limits
  slug: servo-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.34
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/servo/servo-2026-06-20T193732.png
security:
- kind: domain-security
  name: Servo Domain Security
  slug: servo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: servo
tags:
- Browser
- Linux Foundation
- Rust
- Web Engine
website: https://www.servo.org/
---
