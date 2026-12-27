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
- description: 'The Sozu Command API provides programmatic control of the Sōzu HTTP reverse proxy at runtime. External tools communicate with the Sozu main process through a secure Unix socket using a protobuf-based '
  name: Sozu Command API
  slug: sozu-command-api
- description: The Sozu ACME integration automates TLS certificate requests from Let's Encrypt and other ACME-enabled certificate authorities. Originally a standalone tool in the sozu-acme repository, it has been in
  name: Sozu ACME Integration
  slug: sozu-acme-api
- description: The sozu-command-futures library provides a futures-based async Rust API for configuring the Sōzu HTTP reverse proxy programmatically. It wraps the low-level IPC protocol in an ergonomic async interfa
  name: Sozu Command Futures API
  slug: sozu-command-futures-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/sozu/plans/sozu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sozu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sozu/rate-limits/sozu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sozu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sozu/finops/sozu-finops.yml
  title: ''
  type: FinOps
  url: finops/sozu-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sozu.io/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sozu-proxy/sozu/issues
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/sozu-proxy/sozu/blob/main/CONTRIBUTING.md
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://github.com/sozu-proxy/sozu/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/sozu/security/sozu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sozu-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sozu-limited
- group: company
  title: ''
  type: Website
  url: https://www.sozu.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sozu.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sozu-proxy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/sozu-proxy/sozu
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/sozu-proxy/sozu/releases
- group: other
  title: ''
  type: Dashboard
  url: https://github.com/sozu-proxy/dashboard
- group: build
  title: ''
  type: Integration Tests
  url: https://github.com/sozu-proxy/sozu-integration-tests
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/sozu/refs/heads/main/json-ld/sozu-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/sozu/refs/heads/main/vocabulary/sozu-vocabulary.yml
created: '2026-03-27'
description: Sōzu is an open-source, fast and lightweight HTTP reverse proxy written in Rust, designed for high-performance traffic management in immutable infrastructure environments. It is configurable at runtime through a protobuf-based IPC protocol without requiring restarts, making it ideal for always-up deployments. Sōzu supports TLS termination, load balancing, and dynamic cluster configuration, and is developed by the sozu-proxy open-source organization on GitHub.
examples:
- key_count: 6
  name: Sozu Cluster Example
  slug: sozu-cluster-example
- key_count: 7
  name: Sozu Frontend Example
  slug: sozu-frontend-example
finops:
- has_sources: false
  method: generated
  name: Sozu Finops
  primary_unit: request
  service_category: API
  slug: sozu-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sozu.png
json_schemas:
- name: Sozu Cluster Configuration
  property_count: 6
  slug: sozu-cluster
- name: Sozu Frontend Configuration
  property_count: 8
  slug: sozu-frontend
json_structures:
- name: Sozu Configuration Structure
  property_count: 0
  slug: sozu-configuration-structure
jsonld:
- class_count: 8
  name: Sozu Context
  property_count: 16
  slug: sozu-context
layout: provider
modified: '2026-10-06'
name: Sozu
nav: Providers
network: true
overview: 'Sozu is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Proxy, Reverse Proxy, Load Balancing, Rust, and Open Source.


  The Sozu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sozu''s developer surface includes engineering blog, documentation, release notes, and 15 more developer resources.'
plans:
- name: Sozu Plans Pricing
  plan_count: 3
  slug: sozu-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Sozu Rate Limits
  slug: sozu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sozu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sozu-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 2.74
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 22.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 64.3
    catalog_earned_first_party: 0.0
    catalog_gap: 50.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 31.7
    developer_ergonomics: 12.8
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sozu/sozu-2026-06-20T194231.png
security:
- kind: domain-security
  name: Sozu Domain Security
  slug: sozu-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: sozu
tags:
- Proxy
- Reverse Proxy
- Load Balancing
- Rust
- Open Source
website: https://www.sozu.io/
---
