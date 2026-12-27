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
- description: The Dragoneye API provides programmatic access to custom and prebuilt computer vision models for image and video recognition. Developers can classify images, detect objects, and run custom-trained mod
  name: Dragoneye API
  slug: dragoneye
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/dragoneye/plans/dragoneye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dragoneye-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dragoneye/rate-limits/dragoneye-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dragoneye-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dragoneye/finops/dragoneye-finops.yml
  title: ''
  type: FinOps
  url: finops/dragoneye-finops.yml
- group: auth
  href: https://artifacts.apis.io/dragoneye/security/dragoneye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dragoneye-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dragoneyeai
- group: company
  title: Dragoneye
  type: Website
  url: https://dragoneye.ai
- group: commercial
  title: Pricing
  type: Pricing
  url: https://dragoneye.ai/pricing
- group: company
  title: Blog
  type: Blog
  url: https://dragoneye.ai/blog
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.dragoneye.ai
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/dragoneye-ai
- group: build
  title: ''
  type: Integrations
  url: https://dragoneye.ai/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://dragoneye.ai/llms.txt
created: '2025-03-01T00:00:00.000Z'
description: Dragoneye is a computer vision platform designed to democratize access to advanced image and video recognition technologies. It enables developers to build and deploy custom models tailored to their specific use cases without the need for coding or data labeling. By automating the entire process from model specification to deployment, Dragoneye eliminates the traditional complexities associated with computer vision development.
finops:
- has_sources: false
  method: generated
  name: Dragoneye Finops
  primary_unit: request
  service_category: API
  slug: dragoneye-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dragoneye.png
layout: provider
modified: '2026-04-28'
name: Dragoneye
nav: Providers
network: true
overview: 'Dragoneye is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Computer Vision, Image Recognition, Video Recognition, and Machine Learning.


  Dragoneye''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Dragoneye Plans Pricing
  plan_count: 3
  slug: dragoneye-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: Dragoneye Rate Limits
  slug: dragoneye-rate-limits
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dragoneye/dragoneye-2026-06-20T180216.png
security:
- kind: domain-security
  name: Dragoneye Domain Security
  slug: dragoneye-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dragoneye
tags:
- Artificial Intelligence
- Computer Vision
- Image Recognition
- Video Recognition
- Machine Learning
website: https://dragoneye.ai
---
