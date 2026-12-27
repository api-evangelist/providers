---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://qlty.sh
  baseurl_source: spec
  description: The free Qlty CLI is a polyglot, Rust-based command-line tool for universal linting, auto-formatting, security scanning, code smells, duplication, and maintainability metrics. It runs 70+ static analy
  name: Qlty CLI
  slug: qlty-cli
- baseURL: https://qlty.sh
  baseurl_source: spec
  description: Coverage publishing is performed by the Qlty CLI command qlty coverage publish, which uploads test coverage reports to Qlty Cloud from a CI pipeline. It authenticates with a per-project QLTY_COVERAGE_
  name: Qlty Coverage Upload
  slug: qlty-coverage-upload
- baseURL: https://qlty.sh
  baseurl_source: spec
  description: Qlty Cloud is the hosted platform that analyzes pull requests, posts automated code review comments on newly introduced issues, enforces quality gates, aggregates coverage, and renders trends and dash
  name: Qlty Cloud API
  slug: qlty-cloud
artifact_total: 9
collections:
- collection_type: open
  name: Qlty
  slug: open-qlty
common:
- group: auth
  href: https://artifacts.apis.io/qlty/security/qlty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qlty/authentication/qlty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qlty-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qltysh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qltysh
- group: company
  title: ''
  type: Website
  url: https://qlty.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qlty.sh
- group: commercial
  href: https://artifacts.apis.io/qlty/plans/qlty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qlty/rate-limits/qlty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qlty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qlty/finops/qlty-finops.yml
  title: ''
  type: FinOps
  url: finops/qlty-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://qlty.sh/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/qltysh/qlty-skills
created: '2026-06-21'
description: Qlty is a code quality and coverage platform from the team behind Code Climate. It pairs the free Qlty CLI - a polyglot Rust tool for universal linting, auto-formatting, security scanning, and maintainability analysis - with Qlty Cloud, a hosted service for automated pull request review, code coverage upload, quality gates, and dashboards.
finops:
- has_sources: true
  method: generated
  name: Qlty Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: qlty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qlty.png
layout: provider
modified: '2026-06-21'
name: Qlty
nav: Providers
network: true
overview: 'Qlty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: CLI, Coverage Upload, and Cloud API. Tagged areas include Code Quality, Code Coverage, Static Analysis, Linting, and Developer Tools.


  Qlty''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Qlty Plans Pricing
  plan_count: 4
  slug: qlty-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Qlty Rate Limits
  slug: qlty-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 39.3
    developer_ergonomics: 29.5
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/qlty/qlty-2026-09-02T152514.png
security:
- kind: authentication
  name: Qlty Authentication
  slug: qlty-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qlty Domain Security
  slug: qlty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qlty
tags:
- Code Quality
- Code Coverage
- Static Analysis
- Linting
- Developer Tools
website: https://qlty.sh/
---
