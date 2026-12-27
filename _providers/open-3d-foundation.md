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
- description: Programmatic access to O3DE engine APIs, 3D rendering tools, and game development resources.
  name: Open 3D Foundation API
  slug: open-3d-foundation-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/open-3d-foundation/plans/open-3d-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-3d-foundation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/open-3d-foundation/rate-limits/open-3d-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/open-3d-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/open-3d-foundation/finops/open-3d-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/open-3d-foundation-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.o3de.org/
- group: auth
  href: https://artifacts.apis.io/open-3d-foundation/security/open-3d-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-3d-foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-3d-foundation/security/open-3d-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-3d-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/o3de
- group: docs
  title: Open 3D Foundation Documentation
  type: Documentation
  url: https://www.o3de.org/docs/
- group: build
  title: Open 3D Foundation GitHub
  type: GitHubOrg
  url: https://github.com/o3de
- group: company
  title: ''
  type: Blog
  url: https://o3de.org/news-blogs/feed/
created: '2026-03-16'
description: The Open 3D Foundation is a Linux Foundation project supporting the Open 3D Engine (O3DE), an open source, real-time 3D engine for building games, simulations, and other 3D applications. With Microsoft as a premier member, it provides a modular, cross-platform engine with advanced rendering capabilities.
finops:
- has_sources: false
  method: generated
  name: Open 3D Foundation Finops
  primary_unit: request
  service_category: API
  slug: open-3d-foundation-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/open-3d-foundation.png
layout: provider
modified: '2026-04-28'
name: Open 3D Foundation
nav: Providers
network: true
overview: 'Open 3D Foundation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include 3D Engine, Gaming, Linux Foundation, and Simulation.


  Open 3D Foundation''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Open 3D Foundation Plans Pricing
  plan_count: 3
  slug: open-3d-foundation-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Open 3D Foundation Rate Limits
  slug: open-3d-foundation-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 21.4
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-3d-foundation/open-3d-foundation-2026-06-20T190730.png
security:
- kind: domain-security
  name: Open 3D Foundation Domain Security
  slug: open-3d-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open 3D Foundation Vulnerability Disclosure
  slug: open-3d-foundation-vulnerability-disclosure
  summary_line: no policy recorded
slug: open-3d-foundation
tags:
- 3D Engine
- Gaming
- Linux Foundation
- Simulation
website: https://www.o3de.org/
---
