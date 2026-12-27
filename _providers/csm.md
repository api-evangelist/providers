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
- description: REST API for image-to-3D, text-to-3D, and 3D world generation/simulation. API access is gated by CSM subscription plan tier. Documentation at https://docs.csm.ai/.
  name: CSM 3D Generation API
  slug: platform
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/csm/security/csm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csm-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/common-sense-machines
- group: company
  title: ''
  type: Website
  url: https://www.csm.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.csm.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CommonSenseMachines
- group: commercial
  href: https://artifacts.apis.io/csm/plans/csm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/csm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/csm/rate-limits/csm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/csm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/csm/finops/csm-finops.yml
  title: ''
  type: FinOps
  url: finops/csm-finops.yml
created: '2026-05-08'
description: Common Sense Machines (CSM) builds 3D world models with image-to-3D and 3D world simulation APIs aimed at games, robotics, and synthetic data. The CSM Cube product family released a single-click model pipeline with mesh-parts-based topology in early 2026. API access is bundled with mid-tier and enterprise CSM subscription plans.
finops:
- has_sources: true
  method: generated
  name: Common Sense Machines Finops
  primary_unit: ''
  service_category: AI
  slug: csm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/csm.png
layout: provider
modified: '2026-05-08'
name: Common Sense Machines
nav: Providers
network: true
overview: 'Common Sense Machines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, 3D, World Models, Scene Generation, and Generative.


  Common Sense Machines'' developer surface includes documentation, GitHub presence, and 6 more developer resources.'
plans:
- name: Common Sense Machines Plans Pricing
  plan_count: 3
  slug: csm-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Common Sense Machines Rate Limits
  slug: csm-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Common Sense Machines Domain Security
  slug: csm-domain-security
  summary_line: DMARC
slug: csm
tags:
- Artificial Intelligence
- 3D
- World Models
- Scene Generation
- Generative
- Robotics
website: https://www.csm.ai/
---
