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
- description: Newton is a Python library and physics simulation engine. It is consumed programmatically via Python (not as an HTTP API), targeting robotics simulation, reinforcement learning, and physics-based AI t
  name: Newton Physics Engine
  slug: newton
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/newton/plans/newton-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newton-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/newton/rate-limits/newton-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newton-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newton/finops/newton-finops.yml
  title: ''
  type: FinOps
  url: finops/newton-finops.yml
- group: company
  title: ''
  type: Website
  url: https://newton-physics.github.io
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/newton-physics/newton/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/newton-physics/newton/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/newton-physics/newton/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/newton-physics/newton/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/newton-physics/newton/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/newton-physics/newton/blob/main/LICENSE
- group: docs
  title: Newton Documentation
  type: Documentation
  url: https://newton-physics.github.io/newton/
- group: build
  title: Newton Source Code
  type: SourceCode
  url: https://github.com/newton-physics/newton
- group: build
  title: Newton GitHub Organization
  type: GitHubOrg
  url: https://github.com/newton-physics
- group: other
  title: Linux Foundation
  type: LinuxFoundation
  url: https://www.linuxfoundation.org/
created: '2026-03-16'
description: Newton is a Linux Foundation open source physics engine, contributed by Disney Research, NVIDIA, and Google DeepMind. Built on NVIDIA Warp and integrating MuJoCo Warp as a backend, Newton targets roboticists and simulation researchers, providing GPU-accelerated, differentiable, OpenUSD-compatible physics simulation for AI training, robotics, gaming, and scientific research.
finops:
- has_sources: false
  method: generated
  name: Newton Finops
  primary_unit: request
  service_category: API
  slug: newton-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newton.png
layout: provider
modified: '2026-09-16'
name: Newton
nav: Providers
network: true
overview: 'Newton is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Linux Foundation, Physics, Simulation, and Robotics.


  Newton''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: Newton Plans Pricing
  plan_count: 3
  slug: newton-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Newton Rate Limits
  slug: newton-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    - against: base
      contribution: 8.65
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 20.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newton/newton-2026-08-07T185136.png
slug: newton
tags:
- Artificial Intelligence
- Linux Foundation
- Physics
- Simulation
- Robotics
- GPU
website: https://newton-physics.github.io
---
