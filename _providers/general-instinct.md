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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://general-instinct.com/blog/
- group: company
  title: ''
  type: Website
  url: https://general-instinct.com/
- group: other
  title: ''
  type: X
  url: https://x.com/gen_instinct
- group: auth
  href: https://artifacts.apis.io/general-instinct/security/general-instinct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-instinct-domain-security.yml
created: '2026-07-17'
description: General Instinct is a San Francisco company (Y Combinator Spring 2026) building the deployment layer for physical AI. Founded in 2026 by Bill Jiao and Guanming Wang, it distills, quantizes, and deploys large frontier AI models onto constrained edge hardware so robotics, drone, and physical-AI teams can run low-latency models fully offline on devices like NVIDIA Jetson, mobile NPUs, ARM CPUs, the Apple Neural Engine, and Snapdragon. Its first product, Instinct Edge, takes a model, a target device, and a latency budget and returns an offline runtime that hits the budget on-device with no cloud calls, handling model compression, custom kernel optimization (CUDA, Metal, ARM NEON), and the data-to-serving pipeline. It was surfaced as a Y Combinator portfolio company and added to the API Evangelist network as a stub; enrichment searched the public web and found a marketing landing page but no developer portal, documentation, OpenAPI, SDKs, or public API surface, so no API artifacts
  could be harvested. This profile captures the company identity plus the security posture of its public web surface, and remains an identity-only lead pending a discoverable API.
image: https://general-instinct.com/GI-logo-dark-new.png
layout: provider
modified: '2026-10-06'
name: General Instinct
nav: Providers
network: true
overview: 'General Instinct is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Edge AI, and Edge Computing.


  General Instinct''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.33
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/general-instinct/general-instinct-2026-07-25T215538.png
security:
- kind: domain-security
  name: General Instinct Domain Security
  slug: general-instinct-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: general-instinct
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Edge AI
- Edge Computing
- Physical AI
- Robotics
- Model Deployment
- Inference
- On-Device AI
- Y Combinator
website: https://general-instinct.com/
---
