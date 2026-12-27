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
- group: auth
  href: https://artifacts.apis.io/rev1/security/rev1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rev1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rev1.so
- group: start
  title: ''
  type: Demo
  url: https://rev1.so/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rev1-inc/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/REV1_Inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@REV1_inc
created: '2026-07-17'
description: Rev1 (REV1, Inc.) is a Y Combinator (Winter 2026) startup building an AI-powered platform that automatically converts 3D CAD models into fully annotated, production-ready 2D manufacturing drawings in minutes instead of hours. The software applies ASME Y14.5-2018 geometric dimensioning and tolerancing (GD&T) standards, captures design intent, and lets mechanical engineers review the design rationale before sharing with manufacturers, reportedly recovering roughly 25% of engineering time at hardware companies across robotics, aerospace, automotive, medical devices, and consumer electronics. As of this enrichment pass the company exposes only a marketing site and a demo-request flow — there is no public API, developer portal, SDK, or documentation surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rev1.png
layout: provider
modified: '2026-07-20'
name: Rev1
nav: Providers
network: true
overview: 'Rev1 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, CAD, Mechanical Engineering, and Artificial Intelligence.


  Rev1''s developer surface includes YouTube channel and 5 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rev1/rev1-2026-09-02T153650.png
security:
- kind: domain-security
  name: Rev1 Domain Security
  slug: rev1-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rev1
tags:
- Company
- Manufacturing
- CAD
- Mechanical Engineering
- Artificial Intelligence
- Engineering Drawings
- GD&T
- Hardware
- Y Combinator
website: https://rev1.so
---
