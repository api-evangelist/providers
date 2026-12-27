---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/efference-ai/security/efference-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/efference-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://efference.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.efference.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EfferenceAI
- group: operate
  title: ''
  type: Support
  url: https://efference.ai/contact/
created: '2026-07-17'
description: Efference AI is a robotics perception and compute company building the hardware-plus-software foundation for data-driven robotics at scale. Founded in 2025 by Gianluca Bencomo and based in San Francisco (Y Combinator Fall 2025), Efference treats machine vision as a software problem, pairing affordable stereo-camera hardware with learned 3D-perception foundation models ("cheap hardware + great algorithms"). Its M1 device targets distributed, robotics-grade data collection at scale, while the H1 stereo system is built for real-time cloud inference with foundation models. The company serves autonomous vehicles, humanoid robots, and drones, and publishes hardware-interfacing documentation and firmware through its GitHub organization. As of this profile Efference exposes no public developer API, OpenAPI, or authenticated service surface.
image: https://raw.githubusercontent.com/EfferenceAI/docs/main/logo/light.png
layout: provider
modified: '2026-07-19'
name: Efference AI
nav: Providers
network: true
overview: 'Efference AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Computer Vision, Perception, and Hardware.


  Efference AI''s developer surface includes documentation, support, and 3 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 8.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.28
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/efference-ai/efference-ai-2026-07-25T212933.png
security:
- kind: domain-security
  name: Efference AI Domain Security
  slug: efference-ai-domain-security
  summary_line: TLSv1.3
slug: efference-ai
tags:
- Company
- Robotics
- Computer Vision
- Perception
- Hardware
- Stereo Cameras
- Edge AI
- Autonomous Systems
- Foundation Models
website: https://efference.ai
---
