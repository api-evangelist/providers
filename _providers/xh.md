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
- description: xh is a friendly and fast command-line HTTP client written in Rust. It reimplements HTTPie's design with improved performance, HTTP/2 and HTTP/3 support, and a single statically-linked binary. Support
  name: Xh CLI
  slug: xh-cli
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/xh/plans/xh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xh/rate-limits/xh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xh/finops/xh-finops.yml
  title: ''
  type: FinOps
  url: finops/xh-finops.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/ducaale/xh
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ducaale/xh
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/ducaale/xh#readme
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/ducaale/xh/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/ducaale/xh/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/ducaale/xh/blob/master/LICENSE
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ducaale/xh/blob/master/CHANGELOG.md
- group: build
  title: ''
  type: CargoPackage
  url: https://crates.io/crates/xh
- group: commercial
  href: https://artifacts.apis.io/xh/terms/xh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xh-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/xh/data-license/xh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xh-data-license.yml
created: '2026-03-25'
description: xh is a friendly and fast command-line HTTP client written in Rust, designed as a modern, high-performance alternative to HTTPie. It reimplements HTTPie's request-item syntax and design with improved startup speed, HTTP/2 and HTTP/3 support, and availability as a single statically-linked binary. xh supports JSON and form data serialization, session management, authentication (basic, bearer, digest), SSL/TLS customization, multipart uploads, proxy configuration, and built-in curl command translation. Installable via Homebrew, Cargo, apt, pacman, and other package managers.
finops:
- has_sources: false
  method: generated
  name: Xh Finops
  primary_unit: request
  service_category: API
  slug: xh-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xh.png
layout: provider
modified: '2026-05-03'
name: Xh
nav: Providers
network: true
overview: 'Xh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CLI Tool, Command Line, Developer Tools, HTTP Client, and Open Source.


  Xh''s developer surface includes documentation, release notes, changelog, and 10 more developer resources.'
plans:
- name: Xh Plans Pricing
  plan_count: 3
  slug: xh-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Xh Rate Limits
  slug: xh-rate-limits
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 1.07
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 13.1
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
screenshot: https://apis.io/screenshots/xh/xh-2026-06-20T201702.png
slug: xh
tags:
- CLI Tool
- Command Line
- Developer Tools
- HTTP Client
- Open Source
- Rust
---
