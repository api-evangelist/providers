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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: REST API for text-to-3D, image-to-3D, multi-image-to-3D, mesh refinement, retexturing, animation, and rigging. Async task-based pattern (POST /v2/openapi/task to submit, GET to poll) at https://api.tr
  name: Tripo3D API
  slug: platform
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/tripo3d/security/tripo3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripo3d-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tripoai
- group: company
  title: ''
  type: Website
  url: https://www.tripo3d.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.tripo3d.ai/docs/
- group: commercial
  href: https://artifacts.apis.io/tripo3d/plans/tripo3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tripo3d-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tripo3d/rate-limits/tripo3d-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tripo3d-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tripo3d/finops/tripo3d-finops.yml
  title: ''
  type: FinOps
  url: finops/tripo3d-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tripo3d.ai/blog
created: '2026-05-08'
description: Tripo3D (by VAST) is an AI 3D generation platform with text-to-3D, image-to-3D, mesh refinement, and texturing APIs producing game-ready 3D assets. The Tripo API uses an async task-based REST pattern at https://api.tripo3d.ai/v2/openapi/task. Authenticate with API key.
finops:
- has_sources: true
  method: generated
  name: Tripo3D Finops
  primary_unit: ''
  service_category: AI
  slug: tripo3d-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tripo3d.png
layout: provider
modified: '2026-05-08'
name: Tripo3D
nav: Providers
network: true
overview: 'Tripo3D is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, 3D, Generation, Mesh, and Texturing.


  Tripo3D''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Tripo3D Plans Pricing
  plan_count: 3
  slug: tripo3d-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Tripo3D Rate Limits
  slug: tripo3d-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 8
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tripo3d/tripo3d-2026-06-20T195747.png
security:
- kind: domain-security
  name: Tripo3D Domain Security
  slug: tripo3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tripo3d
tags:
- Artificial Intelligence
- 3D
- Generation
- Mesh
- Texturing
website: https://www.tripo3d.ai/
---
